"""Bounded deterministic replay. No model, audio, diagnosis or treatment selection."""
import asyncio
from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / 'data' / name).read_text())


def instant(value):
    t = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if t.tzinfo is None:
        raise ValueError('Timezone required')
    return t


def eligible(event, patient_id, cutoff):
    return event['patient_id'] == patient_id and instant(event['available_at']) <= instant(cutoff)


# Whitelisted utterances are an extraction adapter for scripted replay, not a general PT NLP model.
GRAMMAR = {
    'Continuo a tomar ticagrelor.': ('exposure', 'current', 'doente'),
    'Já não tomo ticagrelor; a última toma foi em 2024.': ('exposure', 'not_current', 'doente'),
    'Não sei se ainda tomo ticagrelor.': ('exposure', 'unknown', 'doente'),
    'Correção: não tomo ticagrelor atualmente.': ('exposure', 'not_current', 'doente'),
    'Estou a considerar claritromicina.': ('proposal', 'proposed', 'médico'),
    'Não proponho claritromicina.': ('proposal', 'withdrawn', 'médico'),
    'Correção: retiro a proposta de claritromicina.': ('proposal', 'withdrawn', 'médico'),
}

# Plain-language wording used by the current fixtures; original phrases remain supported.
GRAMMAR.update({
    'Sim, ainda tomo ticagrelor.': GRAMMAR['Continuo a tomar ticagrelor.'],
    'Já não tomo ticagrelor. A última vez foi em 2024.': GRAMMAR['Já não tomo ticagrelor; a última toma foi em 2024.'],
    'Não tenho a certeza se ainda tomo ticagrelor.': GRAMMAR['Não sei se ainda tomo ticagrelor.'],
    'Enganei-me: já não tomo ticagrelor.': GRAMMAR['Correção: não tomo ticagrelor atualmente.'],
    'Estou a pensar receitar claritromicina.': GRAMMAR['Estou a considerar claritromicina.'],
    'Não vou receitar claritromicina.': GRAMMAR['Não proponho claritromicina.'],
    'Afinal, não vou receitar claritromicina.': GRAMMAR['Correção: retiro a proposta de claritromicina.'],
})


# Authored consultation context and the doctor's final plan are preserved as statements.
CLINICAL_KINDS = {'consultation_reason', 'clinical_assessment', 'care_plan', 'follow_up', 'safety_net', 'patient_acknowledgement'}
GRAMMAR.update({
    'Vim porque tenho tosse e o nariz a pingar há três dias. Não tenho febre, falta de ar nem dor no peito.': ('consultation_reason', 'reported', 'doente'),
    'Depois de o observar, não encontro sinais que justifiquem um antibiótico neste momento. Como tem um problema cardíaco no historial, vamos acompanhar a evolução de perto.': ('clinical_assessment', 'documented', 'médico'),
    'O plano é aliviar os sintomas: descansar e manter a ingestão habitual de líquidos, respeitando alguma restrição que já lhe tenha sido indicada. Hoje não vou receitar um antibiótico.': ('care_plan', 'documented', 'médico'),
    'Vamos voltar a avaliar a situação dentro de 48 horas. Se piorar entretanto, deve procurar avaliação antes dessa altura.': ('follow_up', 'documented', 'médico'),
    'Se tiver falta de ar, dor no peito, confusão ou ficar muito pior, procure ajuda médica urgente. Vou deixar estas indicações no resumo da consulta.': ('safety_net', 'documented', 'médico'),
    'Percebi. Não vou começar a claritromicina e sei quando devo voltar ou procurar ajuda mais cedo.': ('patient_acknowledgement', 'documented', 'doente'),
})


async def consultation_agent(segment):
    await asyncio.sleep(0)  # Two independently scheduled logical tasks; no inference concurrency claim.
    match = GRAMMAR.get(segment['text'])
    if not match or match[2] != segment['speaker']:
        return {'assertions': [], 'unparsed': True}
    kind, value, _ = match
    return {'assertions': [deepcopy(segment) | {'kind': kind, 'value': value,
                            **({'ingredient': 'ticagrelor' if kind == 'exposure' else 'claritromicina'} if kind in ('exposure', 'proposal') else {})}],
            'unparsed': False}


async def history_agent(history, notes, patient_id, cutoff):
    await asyncio.sleep(0)
    events = [deepcopy(e) for e in history if eligible(e, patient_id, cutoff)]
    # A stop dated in the future is also hidden until the assumed stop availability.
    for e in events:
        if e.get('stop') and instant(e['stop']) > instant(cutoff):
            e['stop'] = None
    ids = {e['event_id'] for e in events}
    selected = [deepcopy(n) for n in notes if n['patient_id'] == patient_id
                and instant(n['available_at']) <= instant(cutoff) and set(n['evidence_ids']) <= ids]
    # Bounded structured/lexical retrieval for one ingredient. No vector/LLM RAG claim.
    relevant = [e for e in events if e.get('ingredient') == 'ticagrelor']
    relevant_ids = {e['event_id'] for e in relevant}
    return {'events': relevant, 'notes': [n for n in selected if set(n['evidence_ids']) & relevant_ids],
            'eligible_event_count': len(events)}


def exposure_at(assertions, cutoff):
    reports = [e for e in assertions if e.get('kind') == 'exposure'
               and e.get('ingredient') == 'ticagrelor' and instant(e['effective_at']) <= instant(cutoff)]
    if not reports:
        return {'value': 'unknown', 'evidence_ids': [], 'reason': 'Há um registo de medicamento, mas não sabemos se o doente ainda o toma.'}
    latest_time = max(instant(e['effective_at']) for e in reports)
    latest = [e for e in reports if instant(e['effective_at']) == latest_time]
    values = {e['value'] for e in latest}
    value = next(iter(values)) if len(values) == 1 else 'conflict'
    return {'value': value, 'evidence_ids': [e['event_id'] + '@' + str(e['revision']) for e in latest],
            'reason': 'Esta informação vem do que está escrito ou do que o doente disse; falta revisão clínica.'}


class Replay:
    def __init__(self, scenario='correction', history=None, notes=None):
        scenarios = read('scenarios.json')
        if scenario not in scenarios:
            raise ValueError('Unknown scenario')
        self.name = scenario
        self.case = deepcopy(scenarios[scenario])
        self.history = deepcopy(history if history is not None else read('history.json')['events'])
        self.history += self.case['history_overlay']
        self.notes = deepcopy(notes if notes is not None else read('notes-pt.json'))
        for e in self.case['history_overlay']:
            self.notes.append({'note_id': 'PT-' + e['event_id'], 'patient_id': e['patient_id'],
                               'available_at': e['available_at'], 'evidence_ids': [e['event_id']],
                               'text': e['text'], 'clinical_review': 'pending'})
        self.rules = read('rules.json')
        self.index = 0
        self.assertions = {}
        self.revisions = {}
        self.dialogue = []
        self.audit = []
        self.active_alert = None
        self.transitions = []
        self.state = {'scenario': self.name, 'title': self.case['title'], 'step': 0,
                      'total': len(self.case['segments']), 'status': 'ready', 'dialogue': [],
                      'alerts': [], 'transitions': [], 'evidence': [], 'notes': [],
                      'notice': 'PoC determinística • dados sintéticos • regras e casos por validar clinicamente'}

    async def step(self):
        if self.index >= len(self.case['segments']):
            return deepcopy(self.state)
        s = deepcopy(self.case['segments'][self.index])
        patient, encounter, cutoff = self.case['patient_id'], self.case['encounter_id'], s['available_at']
        if s['patient_id'] != patient or s['encounter_id'] != encounter:
            raise ValueError('Wrong patient or encounter in stream')
        if instant(s['effective_at']) > instant(cutoff):
            raise ValueError('Future clinical assertion not supported by this replay adapter')
        if self.dialogue and instant(cutoff) < instant(self.dialogue[-1]['available_at']):
            raise ValueError('Stream availability must be nondecreasing')
        key = s['event_id']
        prev = self.revisions.get(key)
        if (prev is None and s['revision'] != 1) or (prev and s['revision'] != prev['revision'] + 1):
            raise ValueError('Revision must be consecutive')
        if prev and s['speaker'] != prev['speaker']:
            raise ValueError('A revision cannot change the speaker')
        self.state['status'] = 'updating'
        started = perf_counter()
        self.audit.append({'action': 'retrieval_pending', 'at': cutoff, 'event_id': key})
        # Neither task receives future stream segments, labels or reference answers.
        a, b = await asyncio.gather(consultation_agent(s), history_agent(self.history, self.notes, patient, cutoff))
        self.revisions[key] = s
        self.assertions[key] = a['assertions']  # Replaces even when the revision cannot be parsed.
        self.dialogue.append(s)
        stream_assertions = [x for group in self.assertions.values() for x in group]
        evidence = b['events'] + stream_assertions
        exposure = exposure_at(evidence, cutoff)
        plans = [x for x in stream_assertions if x['kind'] == 'proposal']
        plan = max(plans, key=lambda e: instant(e['available_at']), default=None)
        # Any currently unparsed revision makes this bounded assessment incomplete.
        unsupported = any(GRAMMAR.get(r['text']) is None or GRAMMAR[r['text']][2] != r['speaker']
                          for r in self.revisions.values())
        rule = self.rules[0]
        proposal = plan is not None and plan['value'] == 'proposed'
        label = 'indeterminate'
        if not unsupported and proposal:
            label = 'trigger' if exposure['value'] == 'current' else ('non-trigger' if exposure['value'] == 'not_current' else 'indeterminate')
        elif not unsupported and plan and plan['value'] == 'withdrawn':
            label = 'non-trigger'
        new_alert = None
        if label == 'trigger':
            source = next(e for e in evidence if f"{e['event_id']}@{e['revision']}" in exposure['evidence_ids'])
            message = 'O doente diz que toma ticagrelor e o médico está a pensar receitar claritromicina. É preciso rever esta combinação.'
            if source['origin'] == 'authored_pt_scenario':
                date = instant(source['effective_at']).astimezone(timezone.utc).strftime('%d/%m/%Y')
                message = f'Na nota de {date}, o doente disse que tomava ticagrelor. O médico pondera claritromicina. É preciso rever esta combinação e confirmar a toma de hoje.'
            new_alert = {'alert_id': f'{patient}:{encounter}:R01', 'rule_id': 'R01',
                         'category': rule['category'], 'clinical_review': 'pending',
                         'message': message,
                         'evidence_ids': exposure['evidence_ids'] + [plan['event_id'] + '@' + str(plan['revision'])],
                         'source': rule}
        transition = None
        if new_alert and self.active_alert is None:
            transition = 'activated'
        elif new_alert and new_alert != self.active_alert:
            transition = 'updated'
        elif not new_alert and self.active_alert:
            transition = 'withdrawn'
        if transition:
            self.transitions.append({'action': transition, 'at': cutoff,
                                     'alert_id': (new_alert or self.active_alert)['alert_id'], 'label': label})
        self.active_alert = new_alert
        self.index += 1
        self.audit.append({'action': 'recomputed', 'at': cutoff, 'event_id': key, 'revision': s['revision'],
                           'label': label, 'elapsed_ms': round((perf_counter()-started)*1000, 3),
                           'eligible_event_count': b['eligible_event_count'], 'unparsed': a['unparsed']})
        self.state = self.state | {'step': self.index, 'cutoff': cutoff, 'status': 'incomplete' if label == 'indeterminate' else 'updated',
                                  'label': label, 'exposure': exposure, 'dialogue': deepcopy(self.dialogue),
                                  'alerts': [new_alert] if new_alert else [], 'transitions': deepcopy(self.transitions),
                                  'evidence': evidence, 'notes': b['notes'], 'audit': deepcopy(self.audit),
                                  'unsupported_input': unsupported,
                                  'assessment': 'Avaliação limitada à regra R01; não constitui uma declaração geral de segurança.'}
        return deepcopy(self.state)

    async def run(self):
        states = []
        while self.index < len(self.case['segments']):
            states.append(await self.step())
        return states


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--scenario', default='correction', choices=list(read('scenarios.json')))
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    states = asyncio.run(Replay(args.scenario).run())
    for s in states:
        print(f"{s['cutoff']} | {s['label']:13} | alertas={len(s['alerts'])} | toma={s['exposure']['value']}")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(states, ensure_ascii=False, indent=2) + '\n')

"""Deterministic consultation replay using the module 2 tracking pipeline."""
import asyncio
from copy import deepcopy
import json
from pathlib import Path
from time import perf_counter

from history_graph import build_graph, query_ids
from tracking import evidence_ref, explicit_change, instant, track, tracking_changes

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / 'data' / name).read_text())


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


GRAMMAR.update({
    'Sou alérgico à penicilina.': ('allergy_report', 'reported', 'doente'),
    'Não sei se tenho alergia à penicilina.': ('allergy_report', 'unknown', 'doente'),
    'Correção: a penicilina não me provocou uma alergia.': ('allergy_report', 'refuted', 'doente'),
})

# Authored consultation context and the doctor's final plan are preserved as statements.
CLINICAL_KINDS = {'consultation_reason', 'clinical_assessment', 'care_plan', 'follow_up', 'safety_net', 'patient_acknowledgement'}
GRAMMAR.update({
    'Vim porque tenho tosse e o nariz a pingar há três dias. Não tenho febre, falta de ar nem dor no peito.': ('consultation_reason', 'reported', 'doente'),
    'Depois de o observar, não encontro sinais que justifiquem um antibiótico neste momento. Como tem um problema cardíaco no historial, vamos acompanhar a evolução de perto.': ('clinical_assessment', 'documented', 'médico'),
    'O plano é aliviar os sintomas: descansar e manter a ingestão habitual de líquidos, respeitando alguma restrição que já lhe tenha sido indicada. Hoje não vou receitar um antibiótico.': ('care_plan', 'documented', 'médico'),
    'Vamos voltar a avaliar a situação dentro de 48 horas. Se piorar entretanto, deve procurar avaliação antes dessa altura.': ('follow_up', 'documented', 'médico'),
    'Se tiver falta de ar, dor no peito, confusão ou ficar muito pior, procure ajuda médica urgente. Vou deixar estas indicações no resumo da consulta.': ('safety_net', 'documented', 'médico'),
    'Percebi. Sei quando devo voltar ou procurar ajuda mais cedo.': ('patient_acknowledgement', 'documented', 'doente'),
})


async def consultation_agent(segment):
    await asyncio.sleep(0)  # Two independently scheduled logical tasks; no inference concurrency claim.
    match = GRAMMAR.get(segment['text'])
    if not match or match[2] != segment['speaker']:
        return {'assertions': [], 'unparsed': True}
    kind, value, _ = match
    return {'assertions': [deepcopy(segment) | {'kind': kind, 'value': value,
                            'corrects_prior': explicit_change(segment['text']),
                            **({'ingredient': 'ticagrelor'} if kind == 'exposure' else
                               {'ingredient': 'claritromicina'} if kind == 'proposal' else
                               {'allergen': 'penicilina'} if kind == 'allergy_report' else {})}],
            'unparsed': False}


def available_history(history, notes, patient_id, cutoff):
    events = [deepcopy(e) for e in history if eligible(e, patient_id, cutoff)]
    # A stop dated in the future is also hidden until the assumed stop availability.
    for e in events:
        if e.get('stop') and instant(e['stop']) > instant(cutoff):
            e['stop'] = None
    ids = {e['event_id'] for e in events}
    selected = [deepcopy(n) for n in notes if n['patient_id'] == patient_id
                and instant(n['available_at']) <= instant(cutoff) and set(n['evidence_ids']) <= ids]
    return events, selected


def retrieve_history(history, notes, patient_id, cutoff, graph=None):
    """Return the JSON source records selected by SPARQL for this patient and time."""
    if graph is None:
        graph = build_graph(history, notes)
    ids = query_ids(graph, patient_id, cutoff)
    events, selected = available_history(history, notes, patient_id, cutoff)
    records = [event for event in events if evidence_ref(event) in ids]
    record_ids = {event['event_id'] for event in records}
    return {'events': records, 'notes': [note for note in selected if set(note['evidence_ids']) <= record_ids]}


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
        self.graph = build_graph(self.history, self.notes)
        self.index = 0
        self.assertions = {}
        self.revisions = {}
        self.dialogue = []
        self.audit = []
        self.transitions = []
        self.state = {'scenario': self.name, 'title': self.case['title'], 'step': 0,
                      'total': len(self.case['segments']), 'status': 'ready', 'dialogue': [],
                      'tracking': {'medication': [], 'allergies': []}, 'transitions': [], 'evidence': [], 'notes': [],
                      'notice': 'Guião determinístico · dados sintéticos · acompanhamento com fontes'}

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
        # Both inputs are bounded by the information available at this point in the replay.
        a = await consultation_agent(s)
        b = retrieve_history(self.history, self.notes, patient, cutoff, self.graph)
        self.revisions[key] = s
        self.assertions[key] = a['assertions']  # Replaces even when the revision cannot be parsed.
        self.dialogue.append(s)
        stream_assertions = [x for group in self.assertions.values() for x in group]
        evidence = b['events'] + stream_assertions
        tracking = track(evidence, cutoff, self.case['start_at'])
        before = self.state['tracking']
        if not self.index:
            initial = retrieve_history(self.history, self.notes, patient, self.case['start_at'], self.graph)
            before = track(initial['events'], self.case['start_at'], self.case['start_at'])
        self.transitions.extend(tracking_changes(before, tracking, cutoff))
        unsupported = any(not self.assertions[event_id] for event_id in self.revisions)
        self.index += 1
        self.audit.append({'action': 'recomputed', 'at': cutoff, 'event_id': key, 'revision': s['revision'],
                           'elapsed_ms': round((perf_counter()-started)*1000, 3),
                           'eligible_event_count': len(b['events']), 'unparsed': a['unparsed']})
        self.state |= {'step': self.index, 'cutoff': cutoff, 'status': 'incomplete' if unsupported else 'updated',
                       'tracking': tracking, 'dialogue': deepcopy(self.dialogue),
                       'transitions': deepcopy(self.transitions), 'evidence': evidence, 'notes': b['notes'],
                       'audit': deepcopy(self.audit), 'unsupported_input': unsupported}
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
        changes = [f"{row['name']}: {row['status']}" for row in s['transitions'] if row['at'] == s['cutoff']]
        print(s['cutoff'], '·', '; '.join(changes) or 'Sem alterações ao estado documentado')
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(states, ensure_ascii=False, indent=2) + '\n')

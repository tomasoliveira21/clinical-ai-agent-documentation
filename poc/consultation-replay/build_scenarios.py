"""Explicitly authored PT scenario layer; never rewrites Synthea rows."""
from prepare_data import DATA, PATIENT, save
from datetime import datetime, timedelta, timezone


def event(eid, kind, at, **extra):
    return dict(patient_id=PATIENT, encounter_id='V01-CONSULTA', event_id=eid, revision=1,
                speaker='author', effective_at=at, available_at=at, origin='authored_pt_scenario',
                kind=kind, ingredient='ticagrelor', clinical_review='pending', **extra)


def segment(eid, text, sec, speaker='doente', revision=1):
    at = (datetime(2026, 10, 31, 10, tzinfo=timezone.utc) + timedelta(seconds=sec)).isoformat().replace('+00:00', 'Z')
    return dict(patient_id=PATIENT, encounter_id='V01-CONSULTA', event_id=eid, revision=revision,
                speaker=speaker, text=text, effective_at=at, available_at=at, origin='authored_pt_dialogue')


def main():
    overlays = [event('V01-H1', 'prescription', '2026-09-05T12:00:00Z',
                      text='Há uma receita de ticagrelor neste exemplo. A receita não confirma se o doente o toma hoje.'),
                event('V01-H2', 'exposure', '2026-10-15T12:00:00Z', value='current',
                      text='Em 15 de outubro, o doente disse que ainda tomava ticagrelor. É preciso confirmar se continua a tomá-lo hoje.')]
    current = segment('L1', 'Sim, ainda tomo ticagrelor.', 10)
    proposal = segment('L2', 'Estou a pensar receitar claritromicina.', 25, 'médico')
    definitions = {
        'positive': ('V01: o doente diz o que toma e o médico pensa num novo medicamento', overlays, [current, proposal]),
        'history-driven': ('V01: a informação vem de uma nota anterior', overlays, [proposal]),
        'correction': ('V01: o médico muda de ideia', overlays, [current, proposal,
             segment('L2', 'Afinal, não vou receitar claritromicina.', 40, 'médico', 2)]),
        'medication-correction': ('V01: o doente corrige o que disse', overlays, [current, proposal,
             segment('L1', 'Enganei-me: já não tomo ticagrelor.', 40, 'doente', 2)]),
        'historical': ('V01: o doente só tomou o medicamento no passado', [], [
             segment('L1', 'Já não tomo ticagrelor. A última vez foi em 2024.', 10), proposal]),
        'uncertain': ('V01: o doente não tem a certeza do que toma', [], [
             segment('L1', 'Não tenho a certeza se ainda tomo ticagrelor.', 10), proposal]),
        'negated-plan': ('V01: o médico diz que não vai receitar o medicamento', overlays, [current,
             segment('L2', 'Não vou receitar claritromicina.', 25, 'médico')]),
    }
    definitions['allergy-correction'] = ('V01: relato e correção de uma alergia', overlays, [
        segment('A1', 'Sou alérgico à penicilina.', 10),
        segment('A1', 'Correção: a penicilina não me provocou uma alergia.', 25, revision=2),
    ])
    definitions['complete-consultation'] = ('V01: da queixa ao registo revisto', overlays, [
        segment('C1', 'Vim porque tenho tosse e o nariz a pingar há três dias. Não tenho febre, falta de ar nem dor no peito.', 0),
        current, segment('A1', 'Sou alérgico à penicilina.', 25),
        segment('L1', 'Enganei-me: já não tomo ticagrelor.', 40, revision=2),
        segment('C2', 'Depois de o observar, não encontro sinais que justifiquem um antibiótico neste momento. Como tem um problema cardíaco no historial, vamos acompanhar a evolução de perto.', 50, 'médico'),
        segment('C3', 'O plano é aliviar os sintomas: descansar e manter a ingestão habitual de líquidos, respeitando alguma restrição que já lhe tenha sido indicada. Hoje não vou receitar um antibiótico.', 70, 'médico'),
        segment('C4', 'Vamos voltar a avaliar a situação dentro de 48 horas. Se piorar entretanto, deve procurar avaliação antes dessa altura.', 85, 'médico'),
        segment('C5', 'Se tiver falta de ar, dor no peito, confusão ou ficar muito pior, procure ajuda médica urgente. Vou deixar estas indicações no resumo da consulta.', 100, 'médico'),
        segment('C6', 'Percebi. Sei quando devo voltar ou procurar ajuda mais cedo.', 115, 'doente'),
    ])
    save('scenarios.json', {k: {'title': title, 'scenario_family': 'V01', 'split': 'development_only',
                               'clinical_review': 'pending', 'patient_id': PATIENT,
                               'encounter_id': 'V01-CONSULTA', 'start_at': '2026-10-31T10:00:00Z',
                               'history_overlay': history, 'segments': segments}
                            for k,(title,history,segments) in definitions.items()})

if __name__ == '__main__':
    main()

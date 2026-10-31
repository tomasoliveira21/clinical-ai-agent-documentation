"""Explicitly authored PT scenario layer; never rewrites Synthea rows."""
from prepare_data import DATA, PATIENT, save


def event(eid, kind, at, **extra):
    return dict(patient_id=PATIENT, encounter_id='V01-CONSULTA', event_id=eid, revision=1,
                speaker='author', effective_at=at, available_at=at, origin='authored_pt_scenario',
                kind=kind, ingredient='ticagrelor', clinical_review='pending', **extra)


def segment(eid, text, sec, speaker='doente', revision=1):
    return dict(patient_id=PATIENT, encounter_id='V01-CONSULTA', event_id=eid, revision=revision,
                speaker=speaker, text=text, effective_at=f'2026-10-31T10:00:{sec:02d}Z',
                available_at=f'2026-10-31T10:00:{sec:02d}Z', origin='authored_pt_dialogue')


def main():
    overlays = [event('V01-H1', 'prescription', '2026-09-05T12:00:00Z',
                      text='Prescrição de ticagrelor registada no cenário. A toma não fica confirmada por este registo.'),
                event('V01-H2', 'exposure', '2026-10-15T12:00:00Z', value='current',
                      text='Reconciliação: o doente refere manter ticagrelor. Informação relatada, sujeita a confirmação na consulta.')]
    current = segment('L1', 'Continuo a tomar ticagrelor.', 10)
    proposal = segment('L2', 'Estou a considerar claritromicina.', 25, 'médico')
    definitions = {
        'positive': ('V01: toma relatada e proposta', overlays, [current, proposal]),
        'history-driven': ('V01: recuperar a toma relatada no histórico', overlays, [proposal]),
        'correction': ('V01: retirar a proposta', overlays, [current, proposal,
             segment('L2', 'Correção: retiro a proposta de claritromicina.', 40, 'médico', 2)]),
        'medication-correction': ('V01: corrigir a toma relatada', overlays, [current, proposal,
             segment('L1', 'Correção: não tomo ticagrelor atualmente.', 40, 'doente', 2)]),
        'historical': ('Controlo: sem toma atual explicitamente relatada', [], [
             segment('L1', 'Já não tomo ticagrelor; a última toma foi em 2024.', 10), proposal]),
        'uncertain': ('Controlo: toma por esclarecer', [], [
             segment('L1', 'Não sei se ainda tomo ticagrelor.', 10), proposal]),
        'negated-plan': ('Controlo: plano negado', overlays, [current,
             segment('L2', 'Não proponho claritromicina.', 25, 'médico')]),
    }
    save('scenarios.json', {k: {'title': title, 'scenario_family': 'V01', 'split': 'development_only',
                               'clinical_review': 'pending', 'patient_id': PATIENT,
                               'encounter_id': 'V01-CONSULTA', 'start_at': '2026-10-31T10:00:00Z',
                               'history_overlay': history, 'segments': segments}
                            for k,(title,history,segments) in definitions.items()})

if __name__ == '__main__':
    main()

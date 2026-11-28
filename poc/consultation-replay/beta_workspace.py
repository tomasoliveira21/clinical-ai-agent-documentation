"""Source notes available for the module 2 workspace."""

from dataclasses import dataclass, replace
from functools import cached_property
import gzip
import json

from engine import ROOT, read, retrieve_history
from history_graph import build_graph
from prepare_data import synthetic_note
from tracking import instant, tracked_item


DEFAULT_PATIENT = 'V01'


@dataclass(frozen=True)
class DemoPatient:
    code: str
    case: dict
    history: list
    notes: list

    @cached_property
    def graph(self):
        return build_graph(self.history, self.notes)

    def summary(self):
        return {'code': self.code, 'label': self.case['patient_display']}


def patient_catalog(default):
    catalog = {
        DEFAULT_PATIENT: DemoPatient(
            DEFAULT_PATIENT, {**default.case, 'patient_display': 'Utente Synthea V01'},
            default.history, default.notes,
        ),
    }
    with gzip.open(ROOT / 'data' / 'synthea-cohort.json.gz', 'rt', encoding='utf-8') as source:
        cohort = json.load(source)
    v01 = default.case['patient_id']
    for number, (patient_id, history) in enumerate(
        ((patient_id, records) for patient_id, records in cohort.items() if patient_id != v01), start=1,
    ):
        code = f'S{number:03d}'
        case = {'patient_id': patient_id, 'patient_display': f'Utente Synthea {code}'}
        catalog[code] = DemoPatient(code, case, history, [synthetic_note(event) for event in history])
    for entry in read('demo-patients.json'):
        code = entry['code']
        patient_id = 'demo-pt-' + code
        case = {'patient_id': patient_id, 'patient_display': entry['label'],
                'patient_id_system': 'urn:clinical-poc:demo-patient'}
        history = [{**record, 'patient_id': patient_id, 'encounter_id': code + '-HIST',
                    'revision': 1, 'speaker': 'author', 'origin': 'authored_pt_scenario'}
                   for record in entry['records']]
        notes = [{'note_id': 'PT-' + record['event_id'], 'patient_id': patient_id,
                  'available_at': record['available_at'], 'evidence_ids': [record['event_id']],
                  'text': record['text'], 'clinical_review': 'pending'}
                 for record in history]
        catalog[code] = DemoPatient(code, case, history, notes)
    return catalog


def with_reviewed_history(patient, store, cutoff):
    events, notes = store.history(patient.case['patient_id'], cutoff)
    if not notes:
        return patient
    return replace(patient, history=patient.history + events, notes=patient.notes + notes)


def context_at(consultation, cutoff):
    history = retrieve_history(consultation.history, consultation.notes, consultation.case['patient_id'],
                               cutoff, consultation.graph)
    topics = {}
    for event in history['events']:
        category, _, _ = tracked_item(event)
        if event['kind'] == 'consultation_note':
            topics[event['event_id']] = 'Consulta revista'
        else:
            topics[event['event_id']] = 'Medicação' if category == 'medication' else 'Alergias'
    sources = []
    for note in history['notes']:
        labels = sorted({topics[event_id] for event_id in note['evidence_ids']})
        if labels:
            sources.append({**note, 'topic': ' / '.join(labels)})
    sources.sort(key=lambda note: instant(note['available_at']), reverse=True)
    return {
        'notes': sources,
        'medication': sum(topic == 'Medicação' for topic in topics.values()),
        'allergies': sum(topic == 'Alergias' for topic in topics.values()),
    }

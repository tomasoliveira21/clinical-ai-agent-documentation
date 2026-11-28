"""Persist reviewed beta consultations, indexed by their synthetic patient."""
from datetime import timezone
import json
from pathlib import Path
import sqlite3
from threading import Lock

from tracking import instant


def stamp(value):
    return instant(value).astimezone(timezone.utc).isoformat(timespec='microseconds')


class ConsultationStore:
    def __init__(self, path=':memory:'):
        if path != ':memory:':
            path = Path(path)
            path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            path.touch(mode=0o600, exist_ok=True)
        self.connection = sqlite3.connect(path, check_same_thread=False)
        self.lock = Lock()
        with self.connection:
            self.connection.executescript("""
                CREATE TABLE IF NOT EXISTS reviewed_consultations (
                    sequence INTEGER PRIMARY KEY,
                    approval_id TEXT NOT NULL UNIQUE,
                    patient_id TEXT NOT NULL,
                    encounter_id TEXT NOT NULL,
                    approved_at TEXT NOT NULL,
                    events TEXT NOT NULL,
                    note TEXT NOT NULL,
                    fhir BLOB NOT NULL
                );
                CREATE INDEX IF NOT EXISTS reviewed_by_patient
                ON reviewed_consultations(patient_id, encounter_id, approved_at, sequence);
            """)

    def close(self):
        with self.lock:
            self.connection.close()

    def save(self, consultation, approval):
        patient_id = consultation.case['patient_id']
        encounter_id = consultation.case['encounter_id']
        approval_id = approval['approval_id']
        available_at = approval['approved_at']
        event_id = 'REV-' + approval_id
        origins = {'audio_model_extraction', 'reviewed_extraction'}
        events = []
        for event in consultation.state['evidence']:
            if (event['encounter_id'] == encounter_id and event['origin'] in origins
                    and event['kind'] in ('exposure', 'allergy_report')):
                archived = {key: value for key, value in event.items() if key != 'evidence_ids'}
                events.append({**archived, 'event_id': event_id + '-' + event['event_id'],
                               'available_at': available_at, 'origin': 'reviewed_consultation',
                               'source': {'approval_id': approval_id, 'encounter_id': encounter_id,
                                          'evidence_ids': event['evidence_ids']}})
        # Index the consultation itself so reviews with no medication or allergy remain discoverable.
        events.append({'patient_id': patient_id, 'encounter_id': encounter_id, 'event_id': event_id,
                       'revision': 1, 'speaker': 'source', 'kind': 'consultation_note',
                       'effective_at': consultation.case['start_at'], 'available_at': available_at,
                       'origin': 'reviewed_consultation', 'description': 'Consulta revista'})
        sections = [item['title'] + ' — ' + item['text'] for item in consultation.state['clinical_report']]
        if approval['comment']:
            sections.append('Comentário de revisão — ' + approval['comment'])
        note = {'note_id': 'PT-' + event_id, 'patient_id': patient_id, 'available_at': available_at,
                'evidence_ids': [event['event_id'] for event in events], 'clinical_review': 'simulated',
                'title': 'Consulta revista', 'text': '\n'.join(sections) or 'Consulta revista sem observações registadas.'}
        with self.lock, self.connection:
            self.connection.execute(
                """INSERT INTO reviewed_consultations
                   (approval_id, patient_id, encounter_id, approved_at, events, note, fhir)
                   VALUES (?, ?, ?, ?, ?, ?, ?)
                   ON CONFLICT(approval_id) DO NOTHING""",
                (approval_id, patient_id, encounter_id, stamp(available_at), json.dumps(events, ensure_ascii=False),
                 json.dumps(note, ensure_ascii=False), consultation.review.export(approval_id)),
            )

    def history(self, patient_id, cutoff):
        with self.lock:
            rows = self.connection.execute(
                """SELECT events, note FROM reviewed_consultations
                   WHERE sequence IN (
                       SELECT sequence FROM (
                           SELECT sequence, ROW_NUMBER() OVER (
                               PARTITION BY encounter_id ORDER BY approved_at DESC, sequence DESC
                           ) AS revision_rank
                           FROM reviewed_consultations WHERE patient_id = ? AND approved_at <= ?
                       ) WHERE revision_rank = 1
                   ) ORDER BY approved_at, sequence""", (patient_id, stamp(cutoff)),
            ).fetchall()
        return [event for events, _ in rows for event in json.loads(events)], [json.loads(note) for _, note in rows]

"""Reviewed notes survive a restart and retain their provenance and patient boundary."""
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

from audio_live import AudioConsultation
from beta_workspace import context_at, patient_catalog, with_reviewed_history
from consultation_store import ConsultationStore
from engine import Replay
from test_audio_live import fact, filtered


class StoredConsultationTests(unittest.TestCase):
    def test_approved_written_consultation_is_available_in_the_next_visit(self):
        catalog = patient_catalog(Replay('complete-consultation'))
        patient = catalog['V02']
        visit = AudioConsultation(patient)
        utterance = 'Já não tomo amlodipina.'
        visit.add_written('Médico: Que medicação toma?\nUtente: ' + utterance)
        extracted = dict(fact('A2', utterance), section='medicacao',
                         medication='amlodipina', medication_state='not_current')
        with patch('audio_live.clinical_filter', return_value=filtered([extracted])), \
                patch('hybrid_retrieval.vectors_ready', return_value=False):
            visit.analyze()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'consultas.sqlite3'
            store = ConsultationStore(path)
            try:
                self.assertEqual(store.history(visit.case['patient_id'], visit.case['start_at']), ([], []))
                preview = visit.finish()
                approval = visit.review.approve(preview['review_token'], '', True)
                store.save(visit, approval)
                store.save(visit, approval)  # Repeated persistence is idempotent.
                second = visit.review.approve(preview['review_token'], 'Comentário posterior', True)
                store.save(visit, second)
            finally:
                store.close()

            store = ConsultationStore(path)
            try:
                first = with_reviewed_history(patient, store, approval['approved_at'])
                self.assertIn('PT-REV-' + approval['approval_id'], {n['note_id'] for n in first.notes})
                updated = with_reviewed_history(patient, store, second['approved_at'])
                self.assertEqual(len(updated.notes), len(patient.notes) + 1)
                note = updated.notes[-1]
                self.assertIn('Comentário posterior', note['text'])
                self.assertTrue(set(note['evidence_ids']) <= {e['event_id'] for e in updated.history})
                self.assertIn(note['note_id'], {n['note_id'] for n in context_at(updated, second['approved_at'])['notes']})
                next_visit = AudioConsultation(updated)
                retrieved = next_visit.history_at(second['approved_at'])
                self.assertIn(note['note_id'], {n['note_id'] for n in retrieved['notes']})
                self.assertTrue(any(e.get('ingredient') == 'amlodipina' and e['value'] == 'not_current'
                                    for e in retrieved['events']))
                other = catalog['V03']
                self.assertIs(other, with_reviewed_history(other, store, second['approved_at']))
            finally:
                store.close()

    def test_corrected_allergy_stays_corrected_in_the_next_visit(self):
        patient = patient_catalog(Replay('complete-consultation'))['V02']
        visit = AudioConsultation(patient)
        first, second = 'Sou alérgico à penicilina.', 'Enganei-me, não sou alérgico à penicilina.'
        visit.add_written('Médico: Alergias?\nUtente: ' + first + ' ' + second)
        facts = [dict(fact('A2', text), section='alergias', allergen='penicilina', allergy_state=state)
                 for text, state in ((first, 'reported'), (second, 'refuted'))]
        with patch('audio_live.clinical_filter', return_value=filtered(facts)), \
                patch('hybrid_retrieval.vectors_ready', return_value=False):
            visit.analyze()
        penicillin = next(row for row in visit.state['tracking']['allergies'] if row['name'] == 'penicilina')
        self.assertEqual(penicillin['status'], 'refuted')
        with tempfile.TemporaryDirectory() as folder:
            store = ConsultationStore(Path(folder) / 'consultas.sqlite3')
            try:
                approval = visit.review.approve(visit.finish()['review_token'], '', True)
                store.save(visit, approval)
                reloaded = with_reviewed_history(patient, store, approval['approved_at'])
            finally:
                store.close()
        later = AudioConsultation(reloaded)
        later.add_written('Médico: Confirma?\nUtente: Sim.')
        with patch('audio_live.clinical_filter', return_value=filtered([])), \
                patch('hybrid_retrieval.vectors_ready', return_value=False):
            later.analyze()
        row = next(row for row in later.state['tracking']['allergies'] if row['name'] == 'penicilina')
        self.assertEqual(row['status'], 'refuted')

    def test_physician_evidence_survives_the_patient_correcting_themself(self):
        patient = patient_catalog(Replay('complete-consultation'))['V02']
        visit = AudioConsultation(patient)
        record = 'Consta na ficha que é alérgico à penicilina.'
        first, second = 'Sou alérgico à penicilina.', 'Enganei-me, não sou alérgico à penicilina.'
        visit.add_written('Médico: ' + record + '\nUtente: ' + first + ' ' + second)
        facts = [dict(fact(segment, text), section='alergias', allergen='penicilina', allergy_state=state)
                 for segment, text, state in (('A1', record, 'reported'), ('A2', first, 'reported'),
                                              ('A2', second, 'refuted'))]
        with patch('audio_live.clinical_filter', return_value=filtered(facts)), \
                patch('hybrid_retrieval.vectors_ready', return_value=False):
            visit.analyze()

        def penicillin(state):
            return next(row for row in state['tracking']['allergies'] if row['name'] == 'penicilina')

        def sources(row):
            return {ref.split('-')[0].split('@')[0] for ref in row['evidence_ids']}

        live = penicillin(visit.state)
        self.assertEqual((live['status'], sources(live)), ('conflict', {'A1', 'A2'}))
        self.assertEqual(len(live['evidence_ids']), 2)  # the correction and the physician, not the replaced claim
        with tempfile.TemporaryDirectory() as folder:
            store = ConsultationStore(Path(folder) / 'consultas.sqlite3')
            try:
                approval = visit.review.approve(visit.finish()['review_token'], '', True)
                store.save(visit, approval)
                reloaded = with_reviewed_history(patient, store, approval['approved_at'])
            finally:
                store.close()
        later = AudioConsultation(reloaded)
        later.add_written('Médico: Confirma?\nUtente: Sim.')
        with patch('audio_live.clinical_filter', return_value=filtered([])), \
                patch('hybrid_retrieval.vectors_ready', return_value=False):
            later.analyze()
        row = penicillin(later.state)
        self.assertEqual(row['status'], 'conflict')
        self.assertEqual(len(row['evidence_ids']), 2)

    def test_unstructured_text_does_not_partially_add_segments(self):
        visit = AudioConsultation()
        with self.assertRaisesRegex(ValueError, 'Comece cada fala'):
            visit.add_written('Frase sem indicação\nUtente: Tenho tosse.')
        self.assertEqual(visit.view()['segments'], [])
        segments = visit.add_written('Médica: Como se sente?\n\nUtente: Tenho tosse.\nDesde ontem.')['segments']
        self.assertEqual([(s['speaker'], s['text']) for s in segments],
                         [('médico', 'Como se sente?'), ('doente', 'Tenho tosse. Desde ontem.')])
        self.assertEqual(segments[-1]['source']['kind'], 'written_consultation')
        with self.assertRaisesRegex(ValueError, 'nova consulta'):
            visit.add_written('Utente: Outra consulta.')

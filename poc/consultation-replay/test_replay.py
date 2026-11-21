import asyncio
import unittest

from engine import Replay, read, retrieve_history
from evaluate_tracking import evaluate
from prepare_data import PATIENT
from tracking import evidence_ref


class ReplayChecks(unittest.TestCase):
    def test_reference_cases_and_semantic_comparison(self):
        self.assertTrue(asyncio.run(evaluate()))

    def test_no_future_dialogue_or_plan_in_early_state(self):
        state = asyncio.run(Replay('positive').step())
        self.assertNotIn('L2', {e['event_id'] for e in state['evidence']})
        self.assertEqual([e['event_id'] for e in state['dialogue']], ['L1'])

    def test_plan_revision_keeps_dialogue_and_leaves_taking_unchanged(self):
        states = asyncio.run(Replay('correction').run())
        self.assertEqual([state['tracking'] for state in states], [states[0]['tracking']] * 3)
        self.assertEqual([e['revision'] for e in states[-1]['evidence'] if e['event_id'] == 'L2'], [2])
        self.assertEqual(len(states[-1]['dialogue']), 3)

    def test_unsupported_correction_removes_old_assertion_and_marks_incomplete(self):
        replay = Replay('correction')
        replay.case['segments'][-1]['text'] = 'Uma frase não suportada.'
        state = asyncio.run(replay.run())[-1]
        self.assertTrue(state['unsupported_input'])
        self.assertEqual(state['status'], 'incomplete')
        self.assertFalse([e for e in state['evidence'] if e['event_id'] == 'L2'])

    def test_out_of_order_revision_rejected(self):
        replay = Replay('correction')
        replay.case['segments'][-1]['revision'] = 1
        with self.assertRaises(ValueError):
            asyncio.run(replay.run())

    def test_wrong_patient_stream_rejected(self):
        replay = Replay()
        replay.case['segments'][0]['patient_id'] = 'other'
        with self.assertRaises(ValueError):
            asyncio.run(replay.run())

    def test_wrong_speaker_does_not_create_a_proposal(self):
        replay = Replay('positive')
        replay.case['segments'][1]['speaker'] = 'doente'
        state = asyncio.run(replay.run())[-1]
        self.assertTrue(state['unsupported_input'])
        self.assertFalse([e for e in state['evidence'] if e['kind'] == 'proposal'])

    def test_future_stop_hidden(self):
        event = next(e for e in read('history.json')['events'] if e.get('ingredient') == 'ticagrelor')
        event['stop'] = '2027-01-01T00:00:00Z'
        result = retrieve_history([event], [], PATIENT, '2026-10-31T10:00:00Z')
        self.assertIsNone(result['events'][0]['stop'])

    def test_note_templates_preserve_source_fields_and_links(self):
        history = {e['event_id']: e for e in read('history.json')['events']}
        for note in read('notes-pt.json'):
            self.assertEqual(note['clinical_review'], 'pending')
            for event_id in note['evidence_ids']:
                self.assertIn(history[event_id]['description'], note['text'])
                self.assertIn(history[event_id]['effective_at'], note['text'])

    def test_all_tracking_sources_resolve_at_each_step(self):
        for name in read('scenarios.json'):
            for state in asyncio.run(Replay(name).run()):
                refs = {evidence_ref(e) for e in state['evidence']}
                for rows in state['tracking'].values():
                    for row in rows:
                        self.assertTrue(row['evidence_ids'])
                        self.assertLessEqual(set(row['evidence_ids']), refs)

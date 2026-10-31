import asyncio
from copy import deepcopy
import hashlib
import json
import unittest
from engine import Replay, consultation_agent, history_agent, read, exposure_at
from prepare_data import DATA, PATIENT


class ReplayChecks(unittest.TestCase):
    def run_case(self, name):
        return asyncio.run(Replay(name).run())

    def test_positive_requires_received_proposal(self):
        states = self.run_case('positive')
        self.assertEqual([s['label'] for s in states], ['indeterminate', 'trigger'])
        self.assertNotIn('L2', {e['event_id'] for e in states[0]['evidence']})
        self.assertTrue(states[-1]['alerts'][0]['source']['sha256'])

    def test_history_supplies_exposure_when_consultation_only_proposes(self):
        state = self.run_case('history-driven')[-1]
        self.assertEqual(state['label'], 'trigger')
        self.assertIn('V01-H2@1', state['alerts'][0]['evidence_ids'])

    def test_plan_correction_withdraws_alert(self):
        states = self.run_case('correction')
        self.assertEqual([len(s['alerts']) for s in states], [0,1,0])
        self.assertEqual([t['action'] for t in states[-1]['transitions']], ['activated','withdrawn'])
        self.assertEqual([e['revision'] for e in states[-1]['evidence'] if e['event_id']=='L2'],[2])
        self.assertEqual(len(states[-1]['dialogue']),3)

    def test_medication_correction_replaces_original(self):
        states = self.run_case('medication-correction')
        self.assertEqual(states[-1]['exposure']['value'],'not_current')
        self.assertEqual(states[-1]['label'],'non-trigger')
        self.assertFalse(states[-1]['alerts'])

    def test_remote_mention_is_not_current_exposure(self):
        self.assertEqual(self.run_case('historical')[-1]['label'],'non-trigger')
        replay = Replay('uncertain')
        replay.case['segments'] = [replay.case['segments'][1]]
        self.assertEqual(asyncio.run(replay.run())[-1]['exposure']['value'],'unknown')

    def test_unknown_remains_indeterminate(self):
        state = self.run_case('uncertain')[-1]
        self.assertEqual(state['label'],'indeterminate')
        self.assertFalse(state['alerts'])

    def test_negated_plan_does_not_alert(self):
        self.assertEqual(self.run_case('negated-plan')[-1]['label'],'non-trigger')

    def test_wrong_patient_and_future_record_are_filtered(self):
        replay = Replay('uncertain')
        base = dict(replay.case['history_overlay'][0]) if replay.case['history_overlay'] else {
            'patient_id': PATIENT,'event_id':'injected','kind':'exposure','ingredient':'ticagrelor',
            'value':'current','effective_at':'2026-10-01T10:00:00Z','revision':1}
        replay.history += [base | {'patient_id':'another-patient','available_at':'2026-10-01T10:00:00Z'},
                           base | {'event_id':'future','available_at':'2026-11-01T10:00:00Z'}]
        states = asyncio.run(replay.run())
        for state in states:
            self.assertFalse({'injected','future'} & {e['event_id'] for e in state['evidence']})
            self.assertNotEqual(state['label'],'trigger')

    def test_late_documentation_is_not_retroactively_visible(self):
        r=Replay('positive')
        late=dict(r.case['history_overlay'][1],event_id='late-stop',value='not_current',
                  effective_at='2026-10-20T10:00:00Z',available_at='2026-11-01T00:00:00Z')
        r.history.append(late)
        self.assertEqual(asyncio.run(r.run())[-1]['label'],'trigger')

    def test_conflict_is_preserved(self):
        r=Replay('positive'); first=r.case['segments'][0]
        r.history.append(dict(first, kind='exposure',ingredient='ticagrelor',value='not_current',
                              event_id='conflicting-report'))
        state=asyncio.run(r.run())[-1]
        self.assertEqual(state['exposure']['value'],'conflict')
        self.assertEqual(state['label'],'indeterminate')

    def test_duplicate_proposal_does_not_duplicate_alert(self):
        r=Replay('positive'); repeated=deepcopy(r.case['segments'][-1]); repeated['event_id']='L3'
        repeated['available_at']='2026-10-31T10:00:30Z';r.case['segments'].append(repeated)
        state=asyncio.run(r.run())[-1]
        self.assertEqual(len(state['alerts']),1)
        self.assertEqual(sum(t['action']=='activated' for t in state['transitions']),1)

    def test_unsupported_correction_removes_old_assertion_and_marks_incomplete(self):
        r=Replay('correction');r.case['segments'][-1]['text']='Uma frase não suportada.'
        state=asyncio.run(r.run())[-1]
        self.assertTrue(state['unsupported_input'])
        self.assertEqual(state['label'],'indeterminate')
        self.assertFalse(state['alerts'])
        self.assertFalse([e for e in state['evidence'] if e['event_id']=='L2'])

    def test_out_of_order_revision_rejected(self):
        r=Replay('correction');r.case['segments'][-1]['revision']=1
        with self.assertRaises(ValueError):asyncio.run(r.run())

    def test_wrong_patient_stream_rejected(self):
        r=Replay();r.case['segments'][0]['patient_id']='other'
        with self.assertRaises(ValueError):asyncio.run(r.run())

    def test_wrong_speaker_does_not_create_a_proposal(self):
        r=Replay('positive');r.case['segments'][1]['speaker']='doente'
        self.assertEqual(asyncio.run(r.run())[-1]['label'],'indeterminate')

    def test_future_stop_hidden(self):
        e=dict(read('history.json')['events'][0],stop='2027-01-01T00:00:00Z')
        result=asyncio.run(history_agent([e],[],PATIENT,'2026-10-31T10:00:00Z'))
        # Source item can be irrelevant to retrieval; exercise relevant branch explicitly.
        e['ingredient']='ticagrelor'
        result=asyncio.run(history_agent([e],[],PATIENT,'2026-10-31T10:00:00Z'))
        self.assertIsNone(result['events'][0]['stop'])

    def test_note_templates_preserve_source_fields_and_links(self):
        history={e['event_id']:e for e in read('history.json')['events']}
        for note in read('notes-pt.json'):
            self.assertEqual(note['clinical_review'],'pending')
            for eid in note['evidence_ids']:
                self.assertIn(eid,history)
                self.assertIn(history[eid]['description'],note['text'])
                self.assertIn(history[eid]['effective_at'],note['text'])

    def test_rule_and_mapping_are_bounded(self):
        rule=read('rules.json')[0]
        self.assertEqual(rule['review'],'pending')
        native=[e for e in read('history.json')['events'] if e.get('ingredient')=='ticagrelor']
        self.assertTrue(native)
        self.assertTrue(all(e['code']=='1116635' for e in native))

    def test_all_alert_citations_resolve(self):
        for name in read('scenarios.json'):
            for s in self.run_case(name):
                ids={f"{e['event_id']}@{e['revision']}" for e in s['evidence']}
                for alert in s['alerts']:
                    self.assertTrue(set(alert['evidence_ids']) <= ids)

if __name__=='__main__':
    unittest.main(verbosity=2)

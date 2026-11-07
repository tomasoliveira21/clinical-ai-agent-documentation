import asyncio
from base64 import b64decode
from copy import deepcopy
import json
from pathlib import Path
import unittest
from engine import Replay, read
from fhir_export import Review, check_document


class ExportChecks(unittest.TestCase):
    def ready(self, name='correction'):
        r=Replay(name);asyncio.run(r.run());return r,Review(r)

    def approved(self, name='correction', comment=''):
        r,review=self.ready(name);preview,_=review.preview()
        approval=review.approve(preview['review_token'],comment,True)
        return r,review,approval,json.loads(review.export(approval['approval_id']))

    def test_review_and_approval_require_complete_replay(self):
        review=Review(Replay())
        with self.assertRaises(ValueError):review.preview()
        with self.assertRaises(ValueError):review.approve('x','',True)
        with self.assertRaises(ValueError):review.export('x')

    def test_explicit_confirmation_required(self):
        _,review=self.ready();p,_=review.preview()
        for value in (False,None,'true',1):
            with self.assertRaises(ValueError):review.approve(p['review_token'],'',value)

    def test_stale_preview_rejected(self):
        r,review=self.ready();p,_=review.preview();r.state['title']='Changed'
        with self.assertRaises(ValueError):review.approve(p['review_token'],'',True)

    def test_approval_is_bound_to_session_instance(self):
        r,review=self.ready();p,_=review.preview()
        with self.assertRaises(ValueError):Review(r).approve(p['review_token'],'',True)

    def test_unapproved_download_rejected(self):
        _,review=self.ready()
        with self.assertRaises(ValueError):review.export('invented')

    def test_repeated_download_is_byte_identical(self):
        _,review,a,_=self.approved(comment='Revisão de demonstração.')
        self.assertEqual(review.export(a['approval_id']),review.export(a['approval_id']))
        self.assertEqual(a['comment'],'Revisão de demonstração.')

    def test_reapproval_supersedes_previous_approval(self):
        _,review,a,_=self.approved();p,_=review.preview();new=review.approve(p['review_token'],'Outra nota.',True)
        with self.assertRaises(ValueError):review.export(a['approval_id'])
        self.assertNotEqual(a['document_sha256'],new['document_sha256'])

    def test_modified_state_requires_new_review(self):
        r,review,a,_=self.approved();r.state['label']='indeterminate'
        with self.assertRaises(ValueError):review.export(a['approval_id'])

    def test_all_scenarios_have_closed_reference_graph_and_no_prescriptions(self):
        for name in read('scenarios.json'):
            with self.subTest(name=name):
                _,_,_,doc=self.approved(name)
                self.assertTrue(check_document(doc)['snapshot_integrity'])
                types=[e['resource']['resourceType'] for e in doc['entry']]
                self.assertEqual(types[0],'Composition')
                self.assertNotIn('MedicationRequest',types)
                self.assertNotIn('AllergyIntolerance',types)
                self.assertIn('Provenance',types)

    def test_uncertainty_is_not_exported_as_active_use(self):
        _,_,_,doc=self.approved('uncertain')
        med=next(e['resource'] for e in doc['entry'] if e['resource']['resourceType']=='MedicationStatement')
        self.assertEqual(med['status'],'unknown');self.assertNotIn('dosage',med)

    def test_review_plan_uses_chronological_time_across_offsets(self):
        r=Replay('correction')
        proposal=r.case['segments'][1]
        proposal['available_at']=proposal['effective_at']='2026-10-31T11:00:25+01:00'
        # A distinct later event withdraws the proposal, so both remain evidence.
        r.case['segments'][2].update(event_id='L3',revision=1)
        asyncio.run(r.run())
        self.assertEqual(r.state['label'],'non-trigger')
        actual,_=Review(r).preview()
        _,reference=self.ready('correction')
        expected,_=reference.preview()
        plan=lambda preview: next(s['text'] for s in preview['sections'] if s['title']=='Plano em discussão')
        self.assertEqual(plan(actual),plan(expected))

    def test_medication_status_must_match_approved_snapshot(self):
        _,_,_,doc=self.approved('positive')
        med=next(e['resource'] for e in doc['entry'] if e['resource']['resourceType']=='MedicationStatement')
        self.assertEqual(med['status'],'active')
        med['status']='not-taken'
        with self.assertRaisesRegex(ValueError,'MedicationStatement status'):
            check_document(doc)

    def test_correction_exports_current_state_and_keeps_revision_history(self):
        _,_,_,doc=self.approved('medication-correction')
        med=next(e['resource'] for e in doc['entry'] if e['resource']['resourceType']=='MedicationStatement')
        self.assertEqual(med['status'],'not-taken')
        source=next(e['resource'] for e in doc['entry'] if e['resource']['resourceType']=='Binary')
        snapshot=json.loads(b64decode(source['data']))
        self.assertEqual([s['revision'] for s in snapshot['state']['dialogue'] if s['event_id']=='L1'],[1,2])
        self.assertEqual([s['revision'] for s in snapshot['state']['evidence'] if s['event_id']=='L1'],[2])
        self.assertEqual(snapshot['state']['alerts'],[])

    def test_comment_is_escaped_and_cannot_change_structured_facts(self):
        _,_,a,doc=self.approved('positive','<script>alert(1)</script> & comentário')
        div=doc['entry'][0]['resource']['section'][0]['text']['div']
        self.assertIn('&lt;script&gt;',div);self.assertNotIn('<script>',div)
        med=next(e['resource'] for e in doc['entry'] if e['resource']['resourceType']=='MedicationStatement')
        self.assertEqual(med['status'],'active');self.assertTrue(check_document(doc))

    def test_invalid_comment_rejected(self):
        _,review=self.ready();p,_=review.preview()
        for note in (None,{},'x'*4001,'bad\x00text'):
            with self.assertRaises(ValueError):review.approve(p['review_token'],note,True)

    def test_tampered_reference_or_snapshot_rejected(self):
        _,_,_,doc=self.approved()
        bad=deepcopy(doc);bad['entry'][0]['resource']['subject']['reference']='urn:uuid:missing'
        with self.assertRaises(ValueError):check_document(bad)
        bad=deepcopy(doc);source=next(e['resource'] for e in bad['entry'] if e['resource']['resourceType']=='Binary')
        source['data']='e30='
        with self.assertRaises((ValueError,KeyError)):check_document(bad)

if __name__=='__main__':unittest.main(verbosity=2)


class SourceDateChecks(unittest.TestCase):
    def test_export_preserves_date_of_historical_report(self):
        import asyncio
        from engine import Replay
        from fhir_export import Review
        replay = Replay('history-driven')
        asyncio.run(replay.run())
        review = Review(replay)
        preview, _ = review.preview()
        approved = review.approve(preview['review_token'], '', True)
        bundle = json.loads(review.export(approved['approval_id']))
        medication = next(e['resource'] for e in bundle['entry'] if e['resource']['resourceType'] == 'MedicationStatement')
        self.assertEqual(medication['effectiveDateTime'], '2026-10-15T12:00:00Z')
        self.assertEqual(medication['dateAsserted'], '2026-10-15T12:00:00Z')
        self.assertNotEqual(medication['effectiveDateTime'], replay.state['cutoff'])

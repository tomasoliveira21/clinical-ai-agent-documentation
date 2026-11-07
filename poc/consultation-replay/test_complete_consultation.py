import asyncio
import json
import unittest
from engine import Replay
from fhir_export import Review


class CompleteConsultationChecks(unittest.TestCase):
    def test_prefix_has_no_future_plan_and_alert_is_withdrawn(self):
        states = asyncio.run(Replay('complete-consultation').run())
        self.assertEqual(len(states), 9)
        self.assertFalse(states[0]['unsupported_input'])
        self.assertEqual({e['kind'] for e in states[0]['evidence'] if e['event_id'].startswith('C')}, {'consultation_reason'})
        self.assertNotIn('care_plan', {e['kind'] for e in states[3]['evidence']})
        self.assertEqual([s['label'] for s in states], ['indeterminate','indeterminate','trigger']+['non-trigger']*6)
        self.assertEqual([e['action'] for e in states[-1]['transitions']], ['activated','withdrawn'])
        self.assertEqual(states[-1]['evidence'][-1]['kind'], 'patient_acknowledgement')

    def test_review_and_export_include_doctors_final_plan(self):
        r=Replay('complete-consultation');asyncio.run(r.run());review=Review(r)
        preview,_=review.preview();titles={s['title'] for s in preview['sections']}
        self.assertTrue({'Motivo da consulta','Plano final do médico','Próxima avaliação','Quando procurar ajuda mais cedo','Confirmação do doente'}<=titles)
        approved=review.approve(preview['review_token'],'',True)
        bundle=json.loads(review.export(approved['approval_id']))
        composition=bundle['entry'][0]['resource'];note=composition['section'][0]['text']['div']
        self.assertIn('48 horas',note)
        self.assertIn('não vou receitar um antibiótico',note)
        self.assertNotIn('MedicationRequest',{e['resource']['resourceType'] for e in bundle['entry']})

    def test_cannot_approve_before_closing_conversation(self):
        r=Replay('complete-consultation')
        for _ in range(4):asyncio.run(r.step())
        with self.assertRaises(ValueError):Review(r).preview()

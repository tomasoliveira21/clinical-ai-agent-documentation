"""Contract/security/semantic checks, with model responses mocked only in unit tests."""
from copy import deepcopy
import json
import unittest
from unittest.mock import patch
from audio_live import AudioConsultation
from fhir_export import check_document
from local_models import validate_filter, ModelError, _filter_sentences, bounded_segments
from audio_limits import MAX_SEGMENTS,MAX_CLINICAL_FACTS


def fact(sid,quote,**extra):
    return dict(segment_id=sid,quote=quote,section='sintomas',clinical_text=quote,concept_id=None,
                assertion='present',medication=None,medication_state=None,**extra)


def filtered(clinical,irrelevant=None):
    return dict(clinical=clinical,irrelevant=irrelevant or [],rejected=[],model='unit-test-stub',elapsed_ms=1)


class AudioChecks(unittest.TestCase):
    def session(self,speaker='doente',text='Não tenho falta de ar.'):
        r=AudioConsultation();r.add_text([{'speaker':speaker,'text':text}]);return r

    def analyze(self,r,facts):
        with patch('audio_live.clinical_filter',return_value=filtered(facts)):r.analyze()

    def test_fabricated_quote_is_rejected(self):
        x=validate_filter({'clinical':[fact('A1','Tenho febre.')],'irrelevant':[]},[{'id':'A1','text':'Não tenho febre.','speaker':'doente'}])
        self.assertFalse(x['clinical']);self.assertTrue(x['rejected'])

    def test_unknown_snomed_code_never_becomes_verified(self):
        f=fact('A1','Tenho tosse.');f['concept_id']='99999999'
        x=validate_filter({'clinical':[f],'irrelevant':[]},[{'id':'A1','text':'Tenho tosse.','speaker':'doente'}])
        self.assertIsNone(x['clinical'][0]['concept_id']);self.assertTrue(x['rejected'])

    def test_patient_cannot_issue_a_medical_proposal(self):
        f=fact('A1','Quero claritromicina.');f.update(medication='claritromicina',medication_state='proposed')
        x=validate_filter({'clinical':[f],'irrelevant':[]},[{'id':'A1','text':f['quote'],'speaker':'doente'}])
        self.assertEqual(x['clinical'][0]['medication_state'],'unknown')

    def test_historical_mention_is_not_current_taking(self):
        f=fact('A1','Tomava ticagrelor.');f.update(medication='ticagrelor',medication_state='current',assertion='past')
        x=validate_filter({'clinical':[f],'irrelevant':[]},[{'id':'A1','text':f['quote'],'speaker':'doente'}])
        self.assertEqual(x['clinical'][0]['medication_state'],'unknown')

    def test_unidentified_clinical_speaker_blocks_report(self):
        r=self.session('por identificar');self.analyze(r,[fact('A1',r.segments[0]['text'])])
        with self.assertRaisesRegex(ValueError,'interveniente'):r.finish()

    def test_unparsed_model_output_blocks_finish(self):
        r=self.session();x=filtered([]);x['rejected']=['quote missing']
        with patch('audio_live.clinical_filter',return_value=x):r.analyze()
        with self.assertRaisesRegex(ValueError,'extrações'):r.finish()

    def approved(self,assertion='absent'):
        r=self.session();f=fact('A1',r.segments[0]['text']);f.update(concept_id='267036007',assertion=assertion);self.analyze(r,[f]);p=r.finish()
        a=r.review.approve(p['review_token'],'',True);return r,a,json.loads(r.review.export(a['approval_id']))

    def test_negation_preserved_in_snomed_and_fhir(self):
        r,a,b=self.approved();obs=next(x['resource'] for x in b['entry'] if x['resource']['resourceType']=='Observation')
        self.assertFalse(obs['valueBoolean']);self.assertEqual(obs['code']['coding'][0]['code'],'267036007')
        self.assertIn('Nega Dispneia',b['entry'][0]['resource']['section'][0]['text']['div']);check_document(b)

    def test_uncertainty_not_encoded_as_false(self):
        r,a,b=self.approved('uncertain');obs=next(x['resource'] for x in b['entry'] if x['resource']['resourceType']=='Observation')
        self.assertNotIn('valueBoolean',obs);self.assertIn('dataAbsentReason',obs)

    def test_tampered_negation_rejected(self):
        r,a,b=self.approved();obs=next(x['resource'] for x in b['entry'] if x['resource']['resourceType']=='Observation');obs['valueBoolean']=True
        with self.assertRaisesRegex(ValueError,'negation'):check_document(b)

    def test_tampered_snomed_code_rejected(self):
        r,a,b=self.approved();obs=next(x['resource'] for x in b['entry'] if x['resource']['resourceType']=='Observation');obs['code']['coding'][0]['code']='49727002'
        with self.assertRaisesRegex(ValueError,'SNOMED'):check_document(b)

    def test_revision_keeps_original_and_revokes_approval(self):
        r,a,b=self.approved();r.edit([{'id':'A1','speaker':'doente','text':'Agora tenho falta de ar.'}])
        self.assertEqual(r.segments[0]['original_text'],'Não tenho falta de ar.');self.assertTrue(r.view()['needs_analysis'])
        with self.assertRaises(ValueError):r.review.export(a['approval_id'])

    def test_reassignment_requires_fresh_analysis(self):
        r=self.session('por identificar');self.analyze(r,[fact('A1',r.segments[0]['text'])]);r.edit([{'id':'A1','text':r.segments[0]['text'],'speaker':'doente'}])
        with self.assertRaises(ValueError):r.finish()

    def test_cannot_approve_before_finish(self):
        r=self.session();self.analyze(r,[fact('A1',r.segments[0]['text'])])
        with self.assertRaises(ValueError):r.review.preview()

    def test_manual_correction_changes_snapshot_and_remains_grounded(self):
        r=self.session();f=fact('A1',r.segments[0]['text']);self.analyze(r,[f]);p=r.finish();f['assertion']='absent';f['concept_id']='267036007';r.revise_facts([f]);p2=r.finish()
        self.assertNotEqual(p['source_sha256'],p2['source_sha256']);self.assertIn('Nega Dispneia',p2['default_note'])

    def test_separate_sessions_do_not_share_transcript(self):
        a=self.session();b=AudioConsultation();self.assertFalse(b.segments);self.assertEqual(len(a.segments),1)

    def test_blob_retry_is_idempotent_and_changed_bytes_rejected(self):
        r=AudioConsultation()
        with patch('audio_live.transcribe',return_value={'segments':[{'text':'Tenho tosse.','start':0,'end':1}],'duration_seconds':1,'elapsed_ms':1}):
            r.add_audio(b'fake-wav','doente','chunk1');r.add_audio(b'fake-wav','doente','chunk1')
            self.assertEqual(len(r.segments),1)
            with self.assertRaises(ValueError):r.add_audio(b'different','doente','chunk1')

    def test_withdrawal_in_same_segment_wins_regardless_of_model_list_order(self):
        text='Vou receitar claritromicina. Retiro a proposta de claritromicina.'
        r=self.session('médico',text)
        first=fact('A1','Vou receitar claritromicina.');first.update(section='plano',medication='claritromicina',medication_state='proposed')
        last=fact('A1','Retiro a proposta de claritromicina.');last.update(section='plano',medication='claritromicina',medication_state='withdrawn')
        self.analyze(r,[last,first]);self.assertEqual(r.state['label'],'non-trigger')
        self.assertIn('não vai receitar claritromicina',r.finish()['default_note'])

    def test_unique_same_segment_anaphor_can_withdraw_proposal(self):
        text='Vou receitar claritromicina. Retiro essa proposta.'
        f=fact('A1','Retiro essa proposta.');f.update(section='plano',medication='claritromicina',medication_state='withdrawn')
        result=validate_filter({'clinical':[f],'irrelevant':[]},[{'id':'A1','text':text,'speaker':'médico'}])
        self.assertEqual(result['clinical'][0]['medication_state'],'withdrawn')

    def test_future_proposal_remains_proposal_not_taking(self):
        text='Vou propor claritromicina.';f=fact('A1',text);f.update(section='plano',assertion='future',medication='claritromicina',medication_state='proposed')
        x=validate_filter({'clinical':[f],'irrelevant':[]},[{'id':'A1','text':text,'speaker':'médico'}])
        self.assertEqual(x['clinical'][0]['medication_state'],'proposed')

    def test_split_preserves_original_requires_roles_and_revokes_analysis(self):
        r=self.session('por identificar','Tenho tosse. Há quantos dias?');self.analyze(r,[])
        original=r.segments[0]['text'];r.split('A1',13)
        self.assertEqual([s['id'] for s in r.segments],['A1.1','A1.2'])
        self.assertTrue(all(s['original_text']==original and s['speaker']=='por identificar' for s in r.segments))
        self.assertTrue(r.view()['needs_analysis'])

    def test_generic_anatomical_mentions_do_not_infer_symptoms(self):
        f=fact('A1','Tenho o nariz entupido e consigo respirar normalmente.')
        x=validate_filter({'clinical':[f],'irrelevant':[]},[{'id':'A1','text':f['quote'],'speaker':'doente'}],infer_catalog=True)
        self.assertIsNone(x['clinical'][0]['concept_id'])

    def test_family_guard_overrides_model_present_for_explicit_relative(self):
        f=fact('A1','O meu pai tem tosse.')
        x=validate_filter({'clinical':[f],'irrelevant':[]},[{'id':'A1','text':f['quote'],'speaker':'doente'}],infer_catalog=True)
        self.assertEqual(x['clinical'][0]['assertion'],'family')
        self.assertEqual(x['clinical'][0]['concept_id'],'49727002')

    def test_conditional_guard_prevents_current_symptom(self):
        f=fact('A1','Se sentir dor no peito, procure ajuda.')
        x=validate_filter({'clinical':[f],'irrelevant':[]},[{'id':'A1','text':f['quote'],'speaker':'médico'}],infer_catalog=True)
        self.assertEqual(x['clinical'][0]['assertion'],'future')

    def test_mixed_context_span_requires_human_review(self):
        f=fact('A1','Tenho tosse. Não tenho febre.')
        x=validate_filter({'clinical':[f],'irrelevant':[]},[{'id':'A1','text':f['quote'],'speaker':'doente'}],infer_catalog=True)
        self.assertTrue(x['rejected'])
        self.assertEqual([v['assertion'] for v in x['clinical']],['present','absent'])

    def test_duplicate_model_symptoms_are_not_duplicated_by_catalog_expansion(self):
        f=fact('A1','Não tenho febre nem falta de ar.');f['assertion']='absent'
        x=validate_filter({'clinical':[f,f],'irrelevant':[]},[{'id':'A1','text':f['quote'],'speaker':'doente'}],infer_catalog=True)
        self.assertEqual(len(x['clinical']),2)

    def test_model_uncertainty_not_replaced_by_simple_negation_guard(self):
        f=fact('A1','Acho que não tenho febre.');f['assertion']='uncertain'
        x=validate_filter({'clinical':[f],'irrelevant':[]},[{'id':'A1','text':f['quote'],'speaker':'doente'}],infer_catalog=True)
        self.assertEqual(x['clinical'][0]['assertion'],'uncertain')

    def test_explicit_plan_withdrawal_survives_model_omission(self):
        source={'id':'A1','speaker':'médico','text':'Vou propor claritromicina. Afinal, retiro essa proposta.'}
        with patch('local_models._filter',return_value=filtered([])):
            result=_filter_sentences([source])
        self.assertEqual(result['clinical'][0]['medication_state'],'withdrawn')
        self.assertEqual(result['clinical'][0]['extraction_source'],'explicit_plan_correction_guard')
        self.assertEqual(result['guard_added_count'],1)

    def test_long_consultation_review_does_not_drop_facts_after_eighty(self):
        sentences=[f'Tenho tosse, relato número {i}.' for i in range(95)]
        sources=[{'id':f'A{i}','text':text,'speaker':'doente'} for i,text in enumerate(sentences,1)]
        facts=[fact(s['id'],s['text']) for s in sources]
        r=AudioConsultation()
        for s in sources:r.append_segment(s['text'],s['speaker'],{'kind':'unit-test'})
        self.analyze(r,facts);r.revise_facts(facts)
        self.assertEqual(len(r.result['clinical']),95)
        self.assertEqual(r.result['clinical'][-1]['quote'],sentences[-1])

    def test_long_recording_segment_limit_rejects_before_partial_mutation(self):
        r=AudioConsultation()
        with patch('audio_live.transcribe',return_value={'segments':[{'text':'Tosse.','start':0,'end':1}]*(MAX_SEGMENTS+1),'duration_seconds':600,'elapsed_ms':1}):
            with self.assertRaisesRegex(ValueError,'Demasiados segmentos'):r.add_audio(b'unit-test','doente','too-many')
        self.assertFalse(r.segments);self.assertFalse(r.uploads)

    def test_excessive_manual_review_is_rejected_without_silent_truncation(self):
        s={'id':'A1','text':'Tenho tosse.','speaker':'doente'}
        with self.assertRaisesRegex(ModelError,'Demasiadas extrações'):
            validate_filter({'clinical':[fact('A1',s['text'])]*(MAX_CLINICAL_FACTS+1),'irrelevant':[]},[s])

    def test_asr_tail_timestamps_stay_inside_the_long_audio(self):
        x=bounded_segments([{'text':'Bom dia!','start':599.46,'end':601.46}],600)
        self.assertEqual(x,[{'text':'Bom dia!','start':599.46,'end':600}])

    def test_asr_segments_entirely_beyond_audio_are_not_invented(self):
        self.assertEqual(bounded_segments([{'text':'Ruído','start':602,'end':604}],600),[])

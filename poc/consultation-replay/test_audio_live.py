"""Contract/security/semantic checks, with model responses mocked only in unit tests."""
from copy import deepcopy
import json
import unittest
from unittest.mock import patch
from audio_live import AudioConsultation
from fhir_export import check_document
from local_models import validate_filter, validate_roles, ModelError, bounded_segments
from speaker_diarization import SpeechTurn, VoiceTracker, align_speakers, split_at_pauses
from audio_limits import MAX_SEGMENTS,MAX_CLINICAL_FACTS


def fact(sid,quote,**extra):
    return dict(segment_id=sid,quote=quote,section='sintomas',clinical_text=quote,concept_id=None,
                assertion='present',medication=None,medication_state=None,**extra)


def filtered(clinical,irrelevant=None):
    return dict(clinical=clinical,irrelevant=irrelevant or [],rejected=[],model='unit-test-stub',elapsed_ms=1)


class AudioChecks(unittest.TestCase):
    def setUp(self):
        embeddings = patch('hybrid_retrieval.vectors_ready', return_value=False)
        embeddings.start()
        self.addCleanup(embeddings.stop)

    def session(self,speaker='doente',text='Não tenho falta de ar.'):
        r=AudioConsultation();r.add_text([{'speaker':speaker,'text':text}]);return r

    def analyze(self,r,facts):
        with patch('audio_live.clinical_filter',return_value=filtered(facts)):r.analyze()

    def test_audio_export_uses_the_selected_synthetic_patient(self):
        from beta_workspace import patient_catalog
        from engine import Replay

        patient = patient_catalog(Replay('complete-consultation'))['V02']
        audio = AudioConsultation(patient)
        transcript = 'Tenho tosse.'
        audio.add_text([{'speaker': 'doente', 'text': transcript}])
        self.analyze(audio, [fact('A1', transcript)])
        preview = audio.finish()
        approval = audio.review.approve(preview['review_token'], '', True)
        bundle = json.loads(audio.review.export(approval['approval_id']))
        subject = next(item['resource'] for item in bundle['entry'] if item['resource']['resourceType'] == 'Patient')
        self.assertEqual(subject['name'][0]['text'], 'Utente sintético V02')
        self.assertEqual(subject['identifier'], [{'system': 'urn:clinical-poc:demo-patient', 'value': 'demo-pt-V02'}])
        self.assertEqual({note['note_id'] for note in audio.state['notes']}, {'PT-V02-H1'})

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
            r.add_audio(b'fake-wav','chunk1');r.add_audio(b'fake-wav','chunk1')
            self.assertEqual(len(r.segments),1)
            with self.assertRaises(ValueError):r.add_audio(b'different','chunk1')

    def test_inferred_roles_follow_the_voice_across_microphone_blocks(self):
        audio = AudioConsultation()
        doctor = 'Diga-me o que o trouxe à consulta.'
        patient = 'Já não tomo o omeprazol.'
        first = {'segments': [{'text': doctor, 'start': 0, 'end': 2, 'local_voice': 0},
                              {'text': patient, 'start': 3, 'end': 5, 'local_voice': 1}],
                 'voices': {0: (1, 0), 1: (0, 1)}, 'duration_seconds': 6, 'elapsed_ms': 1}
        second = {'segments': [{'text': 'Também tenho tosse.', 'start': 0, 'end': 2, 'local_voice': 0}],
                  'voices': {0: (0, 1)}, 'duration_seconds': 2, 'elapsed_ms': 1}
        with patch('audio_live.transcribe', side_effect=[first, second]):
            audio.add_audio(b'first', 'chunk1')
            audio.add_audio(b'second', 'chunk2')
        roles = {'V1': {'role': 'médico', 'segment_id': 'A1', 'quote': doctor},
                 'V2': {'role': 'doente', 'segment_id': 'A2', 'quote': patient}}
        with patch('audio_live.speaker_roles', return_value=roles), patch(
                'audio_live.clinical_filter', return_value=filtered([])) as model:
            result = audio.analyze()
        self.assertEqual([s['speaker'] for s in result['segments']], ['médico', 'doente', 'doente'])
        self.assertEqual(result['segments'][-1]['role_evidence']['segment_id'], 'A2')
        self.assertEqual([s['speaker'] for s in model.call_args.args[0]], ['médico', 'doente', 'doente'])
        self.assertEqual(result['segments'][-1]['previous_revisions'][0]['speaker'], 'por identificar')

    def test_pause_boundaries_do_not_inherit_a_merged_speaker_label(self):
        pieces = split_at_pauses([SpeechTurn(0, 10, 0)], [3, 7])
        self.assertEqual([(p.start, p.end) for p in pieces], [(0, 3), (3, 7), (7, 10)])
        self.assertEqual(len({p.speaker for p in pieces}), 3)

    def test_voice_matching_leaves_borderline_and_simultaneous_turns_unresolved(self):
        voices = VoiceTracker()
        self.assertEqual(voices.match({0: (1, 0), 1: (0, 1)}), {0: 'V1', 1: 'V2'})
        self.assertEqual(voices.match({2: (1, 1)}), {})
        utterances = {3: (1, 0), 4: (1, 0), 5: (1, 0)}
        times = {3: (0, 2), 4: (1, 3), 5: (4, 6)}
        self.assertEqual(voices.match(utterances, times), {3: 'V1', 5: 'V1'})

    def test_manual_role_conflict_prevents_automatic_reuse_of_mixed_voice(self):
        audio = AudioConsultation()
        quote = 'Vou observar o joelho.'
        audio.append_segment(quote, 'por identificar', {}, voice_id='V1')
        audio.append_segment('Também tenho uma nota.', 'por identificar', {}, voice_id='V1')
        inferred = {'V1': {'role': 'médico', 'segment_id': 'A1', 'quote': quote}}
        with patch('audio_live.speaker_roles', return_value=inferred):
            audio.segments, audio.voice_roles = audio.identify_speakers()
        self.assertEqual(audio.segments[1]['speaker'], 'médico')
        edits = [{'id': row['id'], 'text': row['text'], 'speaker': 'médico' if n == 0 else 'doente'}
                 for n, row in enumerate(audio.segments)]
        audio.edit(edits)
        with patch('audio_live.speaker_roles') as infer_again:
            audio.segments, audio.voice_roles = audio.identify_speakers()
        infer_again.assert_not_called()
        self.assertEqual([row['speaker'] for row in audio.segments], ['por identificar', 'doente'])
        self.assertEqual(audio.voice_roles, {})

    def test_unverifiable_role_evidence_is_ignored(self):
        samples = {'V1': [{'id': 'A1', 'text': 'Diga-me o que o trouxe à consulta.'}],
                   'V2': [{'id': 'A2', 'text': 'Tenho tosse há três dias.'}]}
        claim = {'voice': 'V2', 'role': 'médico', 'segment_id': 'A1'}
        self.assertEqual(validate_roles({'roles': [claim]}, samples, {}), {})

    def test_word_timestamps_split_speakers_and_leave_overlap_unassigned(self):
        segments = [{'text': 'Olá. Sim. Tenho tosse.', 'start': 0, 'end': 4,
                     'words': [{'word': text, 'start': i, 'end': i + 0.8}
                               for i, text in enumerate(['Olá.', ' Sim.', ' Tenho', ' tosse.'])]}]
        turns = [SpeechTurn(0, 1.8, 0), SpeechTurn(1, 4, 1)]
        result = align_speakers(segments, turns)
        self.assertEqual([(row['text'], row['local_voice']) for row in result],
                         [('Olá.', 0), ('Sim.', None), ('Tenho tosse.', 1)])

    def test_conflicting_dialogue_marks_doubt_until_explicit_correction(self):
        r = self.session(text='Tomo omeprazol.')
        r.append_segment('Não tomo omeprazol.', 'doente', {'kind': 'test'})
        first = dict(fact('A1', 'Tomo omeprazol.'), section='medicacao', medication='omeprazol', medication_state='current')
        second = dict(fact('A2', 'Não tomo omeprazol.'), section='medicacao', medication='omeprazol', medication_state='not_current')
        self.analyze(r, [first, second])
        rows = [row for row in r.state['tracking']['medication'] if row['name'] == 'omeprazol']
        self.assertEqual(rows[0]['status'], 'conflict')
        self.assertEqual(len(rows[0]['evidence_ids']), 2)
        r.append_segment('Correção: não tomo omeprazol.', 'doente', {'kind': 'test'})
        correction = dict(second, segment_id='A3', quote='Correção: não tomo omeprazol.')
        self.analyze(r, [first, second, correction])
        row = next(row for row in r.state['tracking']['medication'] if row['name'] == 'omeprazol')
        self.assertEqual(row['status'], 'not_current')
        self.assertEqual(len(row['evidence_ids']), 1)

    def test_a_retrieved_name_without_dialogue_support_is_not_extracted(self):
        f = dict(fact('A1', 'Retiro essa proposta.'), section='plano',
                 medication='claritromicina', medication_state='withdrawn')
        source = {'id': 'A1', 'speaker': 'médico', 'text': 'Retiro essa proposta.'}
        result = validate_filter({'clinical': [f], 'irrelevant': []}, [source], infer_catalog=True)
        self.assertIsNone(result['clinical'][0]['medication_state'])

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

    def test_history_is_passed_to_the_local_extractor_with_its_source(self):
        r = self.session(text='Ainda tomo ticagrelor.')
        with patch('audio_live.clinical_filter', return_value=filtered([])) as model:
            r.analyze()
        notes = model.call_args.args[1]
        self.assertIn('PT-V01-H2', {n['note_id'] for n in notes})
        self.assertTrue(all(n['evidence_ids'] and n['text'] for n in notes))
        self.assertEqual(r.state['clinical_filter']['retrieved_note_ids'], [n['note_id'] for n in notes])

    def test_named_allergy_uncertainty_keeps_its_quote_and_source(self):
        text = 'Não sei se sou alérgico ao látex.'
        r = self.session(text=text)
        f = dict(fact('A1', text), section='alergias', assertion='uncertain',
                 allergen='látex', allergy_state='unknown')
        self.analyze(r, [f])
        row = next(row for row in r.state['tracking']['allergies'] if row['name'] == 'látex')
        self.assertEqual(row['status'], 'unknown')
        source = next(e for e in r.state['evidence'] if f"{e['event_id']}@{e['revision']}" in row['evidence_ids'])
        self.assertEqual(source['text'], text)
        self.assertEqual(source['evidence_ids'], ['A1@1'])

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
            with self.assertRaisesRegex(ValueError,'Demasiados segmentos'):r.add_audio(b'unit-test','too-many')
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

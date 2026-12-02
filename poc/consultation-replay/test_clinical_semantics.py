import unittest
from unittest.mock import patch

from clinical_identity import atc_levels, cited_start, clinical_identity, identity_aliases
from hybrid_retrieval import mentioned_events
from history_graph import (RECORD, build_graph, infer_record_types, query_substance_class, query_tracking,
                           source_uri, tracking_graph)
from tracking import track

START = '2026-08-20T09:00:00Z'
CUTOFF = '2026-08-20T10:00:00Z'
OLD = '2026-02-02T10:00:00Z'
NEW = '2026-08-20T09:30:00Z'


def event(identifier, kind, at, **fields):
    return {'event_id': identifier, 'kind': kind, 'patient_id': 'P1',
            'revision': 1, 'effective_at': at, 'available_at': at, **fields}


class ClinicalSemantics(unittest.TestCase):
    def test_documented_allergy_is_not_replaced_by_denial(self):
        historical = event('H1', 'allergy_record', OLD, description='Latex (substance)')
        denial = event('L1', 'allergy_report', NEW, allergen='látex', value='refuted', speaker='doente')
        state = track([historical, denial], CUTOFF, START)
        self.assertEqual(len(state['allergies']), 1)
        row = state['allergies'][0]
        self.assertEqual(row['status'], 'conflict')
        self.assertEqual(set(row['evidence_ids']), {'H1@1', 'L1@1'})

        note = {'note_id': 'N1', 'patient_id': 'P1', 'available_at': OLD, 'evidence_ids': ['H1']}
        graph = tracking_graph('P1', 'V1', {'cutoff': CUTOFF, 'tracking': state,
                                            'evidence': [historical, denial], 'notes': [note]})
        rows = query_tracking(graph, 'P1')
        self.assertEqual({(str(r.status), str(r.sourceId)) for r in rows},
                         {('conflict', 'H1@1'), ('conflict', 'L1@1')})
        self.assertEqual(query_tracking(graph, 'P2'), [])
        inferred_note = source_uri('note', 'N1')
        self.assertNotIn((rows[0].state, RECORD.disputeSourceNote, inferred_note), graph)
        explicit = {note for (note,) in graph.query(
            'SELECT ?note WHERE { ?state <urn:clinical-spike:disputedEvidence>/<urn:clinical-spike:sourceNote> ?note }'
        )}
        infer_record_types(graph)
        self.assertEqual(set(graph.objects(rows[0].state, RECORD.disputeSourceNote)), explicit)
        self.assertIn((rows[0].state, RECORD.disputeSourceNote, inferred_note), graph)
        self.assertEqual(len(list(graph.objects(rows[0].state, RECORD.disputeSourceNote))), 1)

    def test_brand_matches_ingredient_without_discarding_previous_taking_report(self):
        old = event('H1', 'exposure', OLD, ingredient='ticagrelor', value='current')
        new = event('L1', 'exposure', NEW, ingredient='Brilique', value='not_current', corrects_prior=True)
        rows = track([old, new], CUTOFF, START)['medication']
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['status'], 'not_current')
        self.assertEqual(rows[0]['code']['code'], 'B01AC24')
        self.assertEqual(rows[0]['evidence_ids'], ['L1@1'])
        self.assertEqual(rows[0]['context_evidence_ids'], ['H1@1'])
        self.assertEqual(mentioned_events('Tomo Brilique.', [old], use_aliases=True), {'H1'})

    def test_record_end_and_later_prescription_hold_distinct_evidence(self):
        ended_at = '2026-03-04T10:00:00Z'
        record = event('H1', 'medication_record', OLD, ingredient='omeprazol', stop=ended_at)
        self.assertEqual(track([record], OLD, OLD)['medication'][0]['status'], 'unknown')
        result = track([record], CUTOFF, START)['medication'][0]
        self.assertEqual((result['status'], result['effective_at']), ('record_ended', ended_at))
        prescription = event('H2', 'prescription', NEW, ingredient='omeprazol')
        self.assertEqual(track([record, prescription], CUTOFF, START)['medication'][0]['status'], 'unknown')

    def test_relative_year_is_preserved_without_inventing_a_date(self):
        self.assertEqual(cited_start('Já não tomo desde 2024.'),
                         {'value': '2024', 'precision': 'year', 'quote': 'desde 2024'})
        self.assertEqual(cited_start('desde 31/01/2024')['value'], '2024-01-31')
        self.assertIsNone(cited_start('desde 31/02/2024'))

    def test_source_descriptions_resolve_to_one_substance(self):
        for text in ('aspirin 325 MG Oral Tablet', 'Aspirina', 'aspirins 81 MG Oral Tablet'):
            self.assertEqual(clinical_identity('medication', text).key, 'aspirina')
        metoprolol = clinical_identity('medication', '24 HR metoprolol succinate 50 MG Extended Release Oral Tablet')
        self.assertEqual((metoprolol.key, metoprolol.code), ('metoprolol', 'C07AB02'))
        self.assertEqual(clinical_identity('medication', 'Naproxen sodium 220 MG Oral Tablet').key, 'naproxeno')
        # Free text around a name is not guessed away; the model returns the bare substance.
        self.assertNotEqual(clinical_identity('allergies', 'Alergia a penicilinas').key, 'penicilina')
        self.assertEqual(clinical_identity('allergies', 'penicilinas').key, 'penicilina')
        self.assertEqual(clinical_identity('medication', 'Ben-u-ron').key, 'paracetamol')
        self.assertIn('brufen', identity_aliases('medication', 'ibuprofeno'))

    def test_unknown_names_are_not_merged(self):
        self.assertNotEqual(clinical_identity('medication', 'vitamina D').key,
                            clinical_identity('medication', 'vitamina C').key)
        self.assertIsNone(clinical_identity('medication', 'aspirina').code)
        self.assertEqual(clinical_identity('allergies', 'Allergic disposition (finding)').code, None)

    def test_atc_hierarchy_requires_inference_for_class_queries(self):
        self.assertEqual(atc_levels('J01CA04'), ['J', 'J01', 'J01C', 'J01CA', 'J01CA04'])
        record = event('H1', 'medication_record', OLD, description='amoxicillin 500 MG Oral Capsule')
        allergy = event('A1', 'allergy_record', OLD, description='penicillin (substance)')
        other = event('X1', 'medication_record', OLD, description='amoxicillin 500 MG Oral Capsule')
        other['patient_id'] = 'P2'
        graph = build_graph([record, allergy, other], [])
        self.assertEqual(query_substance_class(graph, 'P1', CUTOFF, 'J01C'), {'A1@1'})
        infer_record_types(graph)
        self.assertEqual(query_substance_class(graph, 'P1', CUTOFF, 'J01C'), {'A1@1', 'H1@1'})
        self.assertEqual(query_substance_class(graph, 'P1', '2026-01-01T00:00:00Z', 'J01C'), set())


class ExtractionGuards(unittest.TestCase):
    def test_removed_transcriber_explains_how_to_restore_the_default(self):
        from local_models import status

        with patch('local_models.WHISPER_MODEL', 'whisper-small'):
            model_status = status()

        self.assertFalse(model_status['transcriber_ready'])
        self.assertFalse(model_status['ready'])
        self.assertIn('unset POC_WHISPER_MODEL', model_status['detail'])
        self.assertIn('whisper-large-v3-turbo', model_status['detail'])

    def test_clauses_with_their_own_statement_are_split(self):
        from local_models import split_clauses

        self.assertEqual(split_clauses('Tomo metformina e já não tomo atorvastatina.'),
                         ['Tomo metformina', 'já não tomo atorvastatina.'])
        self.assertEqual(len(split_clauses('Sou alérgico à amoxicilina, mas não sei se sou alérgico à penicilina.')), 2)
        # A list of substances is one statement.
        self.assertEqual(split_clauses('Tomo omeprazol e paracetamol.'), ['Tomo omeprazol e paracetamol.'])

    def test_past_tense_stop_stays_a_suspension(self):
        from local_models import validate_filter

        segment = {'id': 'A1', 'text': 'Deixei de tomar metformina no mês passado.', 'speaker': 'doente'}

        def fact(quote, assertion='past'):
            return {'segment_id': 'A1', 'quote': quote, 'section': 'medicacao', 'clinical_text': quote,
                    'assertion': assertion, 'medication': 'metformina', 'medication_state': 'not_current'}

        result = validate_filter({'clinical': [fact(segment['text'])], 'irrelevant': []}, [segment])
        self.assertEqual(result['clinical'][0]['medication_state'], 'not_current')
        mention = {**segment, 'text': 'Tomei metformina há muitos anos.'}
        result = validate_filter({'clinical': [fact(mention['text'])], 'irrelevant': []}, [mention])
        self.assertEqual(result['clinical'][0]['medication_state'], 'unknown')

    def test_transcription_prompt_lists_tracked_substances(self):
        from local_models import vocabulary_prompt

        prompt = vocabulary_prompt()
        for name in ('ticagrelor', 'brilique', 'látex', 'penicilina'):
            self.assertIn(name, prompt)

    def test_quote_in_a_single_other_segment_is_reassigned(self):
        from local_models import validate_filter

        segments = [{'id': 'A1', 'text': 'E a diabetes?', 'speaker': 'médico'},
                    {'id': 'A2', 'text': 'Deixei de tomar metformina no mês passado.', 'speaker': 'doente'}]
        fact = {'segment_id': 'A1', 'quote': segments[1]['text'], 'section': 'medicacao',
                'clinical_text': segments[1]['text'], 'assertion': 'past', 'medication': 'metformina',
                'medication_state': 'not_current'}
        result = validate_filter({'clinical': [fact], 'irrelevant': []}, segments)
        self.assertEqual((result['clinical'][0]['segment_id'], result['clinical'][0]['speaker']), ('A2', 'doente'))
        self.assertEqual(result['rejected'], [])
        invented = {**fact, 'quote': 'Tomo varfarina.'}
        self.assertEqual(validate_filter({'clinical': [invented], 'irrelevant': []}, segments)['clinical'], [])

    def test_unrecognized_spoken_name_is_flagged_but_sources_are_not(self):
        spoken = event('L1', 'exposure', NEW, ingredient='brilhique', value='current', speaker='doente')
        known = event('L2', 'exposure', NEW, ingredient='Brilique', value='current', speaker='doente')
        record = event('H1', 'medication_record', OLD, description='Some Unlisted Drug 5 MG Oral Tablet', speaker='source')
        rows = {row['name']: row for row in track([spoken, known, record], CUTOFF, START)['medication']}
        self.assertTrue(rows['brilhique']['name_unrecognized'])
        self.assertNotIn('name_unrecognized', rows['ticagrelor'])
        self.assertNotIn('name_unrecognized', rows['Some Unlisted Drug 5 MG Oral Tablet'])

    def test_model_may_name_a_listed_synonym_of_the_quoted_substance(self):
        from local_models import validate_filter

        segment = {'id': 'A1', 'text': 'Já não tomo Brilique.', 'speaker': 'doente'}
        fact = {'segment_id': 'A1', 'quote': segment['text'], 'section': 'medicacao', 'clinical_text': segment['text'],
                'assertion': 'present', 'medication': 'ticagrelor', 'medication_state': 'not_current'}
        kept = validate_filter({'clinical': [fact], 'irrelevant': []}, [segment])['clinical'][0]
        self.assertEqual((kept['medication'], kept['medication_state']), ('ticagrelor', 'not_current'))
        # A name that is neither in the quote nor a listed synonym is still discarded.
        other = validate_filter({'clinical': [{**fact, 'medication': 'varfarina'}], 'irrelevant': []}, [segment])
        self.assertIsNone(other['clinical'][0]['medication'])
        latex = {'id': 'A2', 'text': 'Sou alérgico a latex.', 'speaker': 'doente'}
        allergy = {'segment_id': 'A2', 'quote': latex['text'], 'section': 'alergias', 'clinical_text': latex['text'],
                   'assertion': 'present', 'allergen': 'Latex (substance)', 'allergy_state': 'reported'}
        self.assertEqual(validate_filter({'clinical': [allergy], 'irrelevant': []}, [latex])['clinical'][0]['allergy_state'],
                         'reported')

    def test_literal_name_in_the_quote_is_always_accepted(self):
        from local_models import cited_substance

        self.assertTrue(cited_substance('medication', 'Ben-u-ron', 'Já não tomo Ben-u-ron.'))
        self.assertTrue(cited_substance('allergies', 'penicilinas', 'Sou alérgica às penicilinas.'))
        self.assertFalse(cited_substance('medication', 'varfarina', 'Já não tomo Ben-u-ron.'))

    def test_combination_product_is_not_merged_with_its_component(self):
        for name in ('amoxicilina com ácido clavulânico', 'amoxicillin and clavulanate 875 MG Oral Tablet'):
            self.assertNotEqual(clinical_identity('medication', name).key, 'amoxicilina')
            self.assertIsNone(clinical_identity('medication', name).code)
        self.assertEqual(clinical_identity('medication', 'amoxicillin 500 MG Oral Capsule').key, 'amoxicilina')
        both = [event('L1', 'exposure', NEW, ingredient='amoxicilina', value='current'),
                event('L2', 'exposure', NEW, ingredient='amoxicilina com ácido clavulânico', value='not_current')]
        rows = track(both, CUTOFF, START)['medication']
        self.assertEqual({row['name']: row['status'] for row in rows},
                         {'amoxicilina': 'current', 'amoxicilina com ácido clavulânico': 'not_current'})

    def test_saved_allergy_correction_is_not_a_contradiction_in_the_next_consultation(self):
        # As stored after review: same encounter, a correction flag, and no evidence_ids field.
        first = event('R1', 'allergy_report', '2026-08-10T09:10:00Z', allergen='penicilina', value='reported',
                      speaker='doente', encounter_id='E1')
        fix = event('R2', 'allergy_report', '2026-08-10T09:12:00Z', allergen='penicilina', value='refuted',
                    speaker='doente', encounter_id='E1', corrects_prior=True)
        row = track([first, fix], CUTOFF, START)['allergies'][0]
        self.assertEqual((row['status'], row['evidence_ids']), ('refuted', ['R2@1']))
        # A later, separate denial against an earlier report is still a contradiction.
        later = event('R3', 'allergy_report', '2026-08-20T09:30:00Z', allergen='penicilina', value='refuted',
                      speaker='doente', encounter_id='E2')
        self.assertEqual(track([first, later], CUTOFF, START)['allergies'][0]['status'], 'conflict')

    def test_parenthetical_words_are_kept_but_semantic_tags_are_not(self):
        plain = clinical_identity('medication', 'amoxicilina')
        combo = clinical_identity('medication', 'amoxicilina (com ácido clavulânico)')
        self.assertNotEqual(combo.key, plain.key)
        self.assertEqual(clinical_identity('allergies', 'Latex (substance)').key, 'latex')
        rows = track([event('L1', 'exposure', NEW, ingredient='amoxicilina', value='current'),
                      event('L2', 'exposure', NEW, ingredient='amoxicilina (com ácido clavulânico)',
                            value='not_current')], CUTOFF, START)['medication']
        self.assertEqual({row['name']: row['status'] for row in rows},
                         {'amoxicilina': 'current', 'amoxicilina (com ácido clavulânico)': 'not_current'})

    def test_corrected_statement_stays_replaced_when_the_patient_denies_again_later(self):
        first = event('R1', 'allergy_report', '2026-08-10T09:10:00Z', allergen='penicilina', value='reported',
                      speaker='doente', encounter_id='E1', source_offset=0)
        fix = event('R2', 'allergy_report', '2026-08-10T09:10:00Z', allergen='penicilina', value='refuted',
                    speaker='doente', encounter_id='E1', corrects_prior=True, source_offset=27)
        again = event('R3', 'allergy_report', '2026-08-20T09:30:00Z', allergen='penicilina', value='refuted',
                      speaker='doente', encounter_id='E2')
        row = track([first, fix, again], CUTOFF, START)['allergies'][0]
        self.assertEqual((row['status'], row['evidence_ids']), ('refuted', ['R3@1']))
        # Without the correction, the same two visits still contradict each other.
        self.assertEqual(track([first, again], CUTOFF, START)['allergies'][0]['status'], 'conflict')

    def test_correction_replaces_only_the_speakers_own_statement(self):
        def report(identifier, at, value, speaker, segment, **extra):
            return event(identifier, 'allergy_report', at, allergen='penicilina', value=value, speaker=speaker,
                         encounter_id='E1', evidence_ids=[segment], source_offset=0, **extra)

        physician = report('D1', '2026-08-10T09:10:00Z', 'reported', 'médico', 'A1@1')
        claim = report('P1', '2026-08-10T09:11:00Z', 'reported', 'doente', 'A2@1')
        fix = report('P2', '2026-08-10T09:12:00Z', 'refuted', 'doente', 'A3@1', corrects_prior=True)
        row = track([physician, claim, fix], CUTOFF, '2026-08-10T09:00:00Z')['allergies'][0]
        self.assertEqual((row['status'], set(row['evidence_ids'])), ('conflict', {'P2@1', 'D1@1'}))
        # Without the physician, the correction alone settles the state.
        alone = track([claim, fix], CUTOFF, '2026-08-10T09:00:00Z')['allergies'][0]
        self.assertEqual((alone['status'], alone['evidence_ids']), ('refuted', ['P2@1']))

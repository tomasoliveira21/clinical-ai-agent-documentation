"""Audio consultation state, independent of replay scripts and model reference answers."""

from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import json
import re
import threading
from engine import Replay, retrieve_history
from tracking import explicit_change, instant, track, tracking_changes
from fhir_export import Review
from clinical_identity import cited_start
from local_models import clinical_filter, transcribe, validate_filter, provenance, speaker_roles
from hybrid_retrieval import rank_notes
from speaker_diarization import VoiceTracker
from terminology import checked_finding, display_finding
from audio_limits import MAX_SEGMENTS, MAX_TRANSCRIPT_CHARS


def now():
    return datetime.now(timezone.utc).isoformat(timespec='microseconds').replace('+00:00', 'Z')


class AudioConsultation:
    def __init__(self, patient=None):
        base = patient if patient is not None else Replay('complete-consultation')
        self.case = {**base.case, 'segments': [], 'start_at': now(), 'encounter_id': 'AUDIO-' + now()}
        self.case['title'] = 'Consulta — ' + self.case.get('patient_display', 'Utente sintético V01')
        self.history = base.history
        self.notes = base.notes
        self.graph = base.graph
        self.voices = VoiceTracker()
        self.voice_roles = {}
        self.segments = []
        self.uploads = {}
        self.version = 0
        self.analyzed_version = -1
        self.result = None
        self.index = 0
        self.review = Review(self)
        self.lock = threading.Lock()
        self.state = {
            'scenario': 'audio',
            'title': self.case['title'],
            'step': 0,
            'total': 0,
            'status': 'updating',
            'mode': 'audio',
            'dialogue': [],
            'evidence': [],
            'notes': [],
            'transitions': [],
            'audit': [],
            'tracking': {'medication': [], 'allergies': []},
            'audio_finished': False,
        }

    def invalidate(self):
        self.version += 1
        self.review.approved = None
        self.state['audio_finished'] = False
        self.state['status'] = 'updating'
        self.state['clinical_report'] = []
        self.result = None

    def add_audio(self, blob, chunk_id):
        if not isinstance(chunk_id, str) or not 1 <= len(chunk_id) <= 100:
            raise ValueError('Identificador do bloco inválido.')
        digest = sha256(blob).hexdigest()
        if chunk_id in self.uploads:
            if self.uploads[chunk_id]['sha256'] != digest:
                raise ValueError('Bloco repetido com conteúdo diferente.')
            return self.view()
        if len(self.segments) >= MAX_SEGMENTS:
            raise ValueError('Limite de segmentos desta demonstração atingido.')
        result = transcribe(blob)
        if len(self.segments) + len(result['segments']) > MAX_SEGMENTS:
            raise ValueError('Demasiados segmentos; divida a gravação em consultas separadas.')
        voices = self.voices.match(result.get('voices', {}), result.get('voice_intervals'))
        for segment in result['segments']:
            voice = voices.get(segment.get('local_voice'))
            self.append_segment(
                segment['text'],
                'por identificar',
                {
                    'sha256': digest,
                    'chunk_id': chunk_id,
                    'start': segment['start'],
                    'end': segment['end'],
                },
                voice_id=voice,
            )
        self.uploads[chunk_id] = {
            'sha256': digest,
            'duration_seconds': result['duration_seconds'],
            'elapsed_ms': result['elapsed_ms'],
        }
        return self.view()

    def append_segment(self, text, speaker, source, *, voice_id=None):
        self.segments.append(
            {
                'id': 'A' + str(len(self.segments) + 1),
                'text': text,
                'original_text': text,
                'speaker': speaker,
                'revision': 1,
                'available_at': now(),
                'source': source,
                'voice_id': voice_id,
                'speaker_source': 'pending' if speaker == 'por identificar' else 'authored',
            }
        )
        self.invalidate()

    def add_text(self, segments):
        if self.segments:
            raise ValueError('Comece uma nova consulta antes de carregar um exemplo.')
        if not isinstance(segments, list) or not 1 <= len(segments) <= 40:
            raise ValueError('Número de segmentos inválido.')
        for s in segments:
            if (
                not isinstance(s, dict)
                or s.get('speaker') not in ('médico', 'doente', 'por identificar')
                or not isinstance(s.get('text'), str)
                or not 0 < len(s['text']) <= 3000
            ):
                raise ValueError('Segmento inválido.')
        for s in segments:
            self.append_segment(s['text'], s['speaker'], {'kind': 'authored_text_test'})
        return self.view()

    def add_written(self, text):
        if self.segments:
            raise ValueError('Inicie uma nova consulta para escrever outra conversa.')
        if not isinstance(text, str) or not 0 < len(text.strip()) <= MAX_TRANSCRIPT_CHARS:
            raise ValueError(f'Escreva até {MAX_TRANSCRIPT_CHARS} caracteres.')
        segments = []
        for line in (line.strip() for line in text.splitlines() if line.strip()):
            turn = re.fullmatch(r'(médic[oa]|medic[oa]|utente|doente|paciente)\s*:\s*(.*)', line, re.IGNORECASE)
            if turn:
                role = 'médico' if turn[1].casefold().startswith(('médic', 'medic')) else 'doente'
                segments.append({'speaker': role, 'text': turn[2]})
            elif segments:
                segments[-1]['text'] = (segments[-1]['text'] + ' ' + line).strip()
            else:
                raise ValueError('Comece cada fala com «Médico:» ou «Utente:».')
        if not 1 <= len(segments) <= MAX_SEGMENTS or any(not 0 < len(s['text']) <= 3000 for s in segments):
            raise ValueError('Verifique se todas as falas têm texto e até 3 000 caracteres.')
        for segment in segments:
            self.append_segment(segment['text'], segment['speaker'], {'kind': 'written_consultation'})
        return self.view()

    def edit(self, segments):
        if not isinstance(segments, list) or len(segments) != len(self.segments):
            raise ValueError('Mantenha os segmentos da transcrição.')
        for old, new in zip(self.segments, segments):
            if (
                new.get('id') != old['id']
                or new.get('speaker') not in ('médico', 'doente', 'por identificar')
                or not isinstance(new.get('text'), str)
                or not 0 < len(new['text'].strip()) <= 3000
            ):
                raise ValueError('Revisão de segmento inválida.')
        changed = False
        for old, new in zip(self.segments, segments):
            if (old['text'], old['speaker']) != (new['text'].strip(), new['speaker']):
                role_changed = old['speaker'] != new['speaker']
                self.remember_revision(old)
                old.update(text=new['text'].strip(), speaker=new['speaker'], revision=old['revision'] + 1)
                if role_changed:
                    old.update(speaker_source='manual_review', role_evidence=None)
                changed = True
        if changed:
            self.invalidate()
        return self.view()

    @staticmethod
    def remember_revision(segment):
        segment.setdefault('previous_revisions', []).append(
            {key: segment.get(key) for key in ('text', 'speaker', 'speaker_source', 'role_evidence', 'revision')}
        )

    def identify_speakers(self):
        by_id = {segment['id']: segment for segment in self.segments}
        manual_roles = {}
        blocked = set()
        for segment in self.segments:
            voice = segment.get('voice_id')
            if not voice or segment['speaker_source'] != 'manual_review':
                continue
            role = segment['speaker']
            manual_roles.setdefault(voice, set()).add(role)
            if role == 'por identificar' or any(
                item.get('speaker_source') == 'inferred' and item['speaker'] != role
                for item in segment.get('previous_revisions', [])
            ):
                # A correction can indicate a mixed acoustic group. Do not spread a role to its other turns.
                blocked.add(voice)
        blocked.update(voice for voice, roles in manual_roles.items() if len(roles) > 1)
        known = {}
        for voice, evidence in self.voice_roles.items():
            source = by_id.get(evidence['segment_id'])
            if (
                voice not in blocked
                and source
                and source.get('voice_id') == voice
                and evidence['quote'] in source['text']
                and (voice not in manual_roles or evidence['role'] in manual_roles[voice])
            ):
                known[voice] = evidence
        eligible = [
            segment for segment in self.segments if segment.get('voice_id') and segment['voice_id'] not in blocked
        ]
        if any(segment['voice_id'] not in known for segment in eligible):
            inferred = speaker_roles(eligible, {voice: evidence['role'] for voice, evidence in known.items()})
            known.update(
                (voice, evidence)
                for voice, evidence in inferred.items()
                if voice not in manual_roles or evidence['role'] in manual_roles[voice]
            )
        segments = deepcopy(self.segments)
        for segment in segments:
            if segment['speaker_source'] in ('authored', 'manual_review'):
                continue
            cue = known.get(segment.get('voice_id'))
            role = cue['role'] if cue else 'por identificar'
            if segment['speaker'] != role or segment.get('role_evidence') != cue:
                self.remember_revision(segment)
                segment.update(
                    speaker=role,
                    role_evidence=cue,
                    speaker_source='inferred' if cue else 'pending',
                    revision=segment['revision'] + 1,
                )
        return segments, known

    def analyze(self):
        if not self.segments:
            raise ValueError('Grave, carregue áudio ou escreva uma consulta primeiro.')
        if sum(len(s['text']) for s in self.segments) > MAX_TRANSCRIPT_CHARS:
            raise ValueError('A transcrição é demasiado longa para este modelo da PoC; teste uma consulta mais curta.')
        segments, roles = self.identify_speakers()
        cutoff = now()
        history = self.history_at(cutoff)
        dialogue = ' '.join(s['text'] for s in segments)
        recent = ' '.join(s['text'] for s in segments[-4:])
        notes, retrieval = rank_notes(dialogue, recent, history)
        context = [
            {
                'note_id': n['note_id'],
                'available_at': n['available_at'],
                'evidence_ids': n['evidence_ids'],
                'text': n['text'][:500],
            }
            for n in notes
        ]
        result = clinical_filter(
            [{'id': s['id'], 'text': s['text'], 'speaker': s['speaker']} for s in segments], context
        )
        self.segments, self.voice_roles = segments, roles
        result['retrieved_note_ids'] = [n['note_id'] for n in context]
        result['retrieval'] = retrieval
        self.result = result
        self.analyzed_version = self.version
        self._build_state(history, cutoff)
        return self.view()

    def history_at(self, cutoff):
        return retrieve_history(self.history, self.notes, self.case['patient_id'], cutoff, self.graph)

    def split(self, segment_id, position):
        if len(self.segments) >= MAX_SEGMENTS:
            raise ValueError('Limite de segmentos atingido.')
        index = next((i for i, s in enumerate(self.segments) if s['id'] == segment_id), None)
        if index is None:
            raise ValueError('Segmento não encontrado.')
        old = self.segments[index]
        if type(position) is not int or not 0 < position < len(old['text']):
            raise ValueError('Coloque o cursor entre as duas falas, dentro do texto.')
        parts = [old['text'][:position].strip(), old['text'][position:].strip()]
        if not all(parts):
            raise ValueError('A separação deve produzir duas falas com texto.')
        children = []
        for n, text in enumerate(parts, 1):
            child = deepcopy(old)
            child.update(
                id=old['id'] + '.' + str(n),
                text=text,
                speaker='por identificar',
                revision=1,
                voice_id=None,
                speaker_source='pending',
                role_evidence=None,
                previous_revisions=old.get('previous_revisions', []) + [deepcopy(old)],
            )
            child['source'] = {
                **old['source'],
                'parent_segment_id': old['id'],
                'manual_split_at': position,
                'character_offset': old['source'].get('character_offset', 0) + (position if n == 2 else 0),
            }
            children.append(child)
        self.segments[index : index + 1] = children
        self.invalidate()
        return self.view()

    def revise_facts(self, facts):
        if self.analyzed_version != self.version or not self.result:
            raise ValueError('Analise primeiro a transcrição atual.')
        revised = validate_filter({'clinical': facts, 'irrelevant': self.result['irrelevant']}, self.segments)
        if revised['rejected']:
            raise ValueError('Correção sem suporte verificável: ' + revised['rejected'][0])
        previous = deepcopy(self.result)
        self.result = {
            **revised,
            'model': previous['model'],
            'elapsed_ms': previous['elapsed_ms'],
            'manual_review_simulated': True,
            'previous_extraction': previous.get('clinical', []),
            'retrieved_note_ids': previous.get('retrieved_note_ids', []),
            'retrieval': previous.get('retrieval', {}),
        }
        self.version += 1
        self.analyzed_version = self.version
        self._build_state()
        return self.view()

    def _build_state(self, history=None, cutoff=None):
        result = self.result
        by_id = {s['id']: s for s in self.segments}
        cutoff = cutoff or now()
        if history is None:
            history = self.history_at(cutoff)
        transcript = [
            {
                'patient_id': self.case['patient_id'],
                'encounter_id': self.case['encounter_id'],
                'event_id': s['id'],
                'revision': s['revision'],
                'speaker': s['speaker'],
                'effective_at': s['available_at'],
                'available_at': s['available_at'],
                'text': s['text'],
                'original_text': s['original_text'],
                'kind': 'transcript',
                'origin': (
                    'written_consultation' if s['source'].get('kind') == 'written_consultation' else 'audio_transcript'
                ),
                'source': s['source'],
                'previous_revisions': s.get('previous_revisions', []),
                'voice_id': s.get('voice_id'),
                'speaker_source': s['speaker_source'],
                'role_evidence': s.get('role_evidence'),
            }
            for s in self.segments
        ]
        medical = []
        findings = []
        report = {}
        pending_roles = set()
        for fact in result['clinical']:
            source = by_id[fact['segment_id']]
            ref = source['id'] + '@' + str(source['revision'])
            if source['speaker'] == 'por identificar':
                pending_roles.add(source['id'])
            fact = {**fact, 'evidence_ids': [ref], 'available_at': source['available_at'], 'speaker': source['speaker']}
            report.setdefault(fact['section'], []).append(
                {
                    'text': display_finding(fact),
                    'quote': fact['quote'],
                    'segment_id': source['id'],
                    'speaker': source['speaker'],
                }
            )
            if fact.get('concept_id'):
                findings.append(checked_finding(fact))
            if source['speaker'] == 'por identificar':
                continue
            if fact.get('allergen'):
                fields = {'kind': 'allergy_report', 'allergen': fact['allergen'], 'value': fact['allergy_state']}
            elif fact.get('medication'):
                value = fact['medication_state']
                kind = 'exposure' if value in ('current', 'not_current', 'unknown') else 'proposal'
                fields = {'kind': kind, 'ingredient': fact['medication'], 'value': value}
            else:
                continue
            offset = source['source'].get('character_offset', 0) + source['text'].rfind(fact['quote'])
            identity = sha256(json.dumps(fields | {'value': None}, sort_keys=True).encode()).hexdigest()[:12]
            reported_since = cited_start(fact['quote'])
            medical.append(
                {
                    **fields,
                    **({'reported_since': reported_since} if reported_since else {}),
                    'patient_id': self.case['patient_id'],
                    'encounter_id': self.case['encounter_id'],
                    'event_id': f"{source['id']}-{offset}-{identity}",
                    'revision': source['revision'],
                    'speaker': source['speaker'],
                    'effective_at': source['available_at'],
                    'available_at': source['available_at'],
                    'origin': 'reviewed_extraction'
                    if result.get('manual_review_simulated')
                    else 'audio_model_extraction',
                    'text': fact['quote'],
                    'evidence_ids': [ref],
                    'source_offset': offset,
                    'corrects_prior': explicit_change(fact['quote']),
                }
            )
        evidence = history['events'] + transcript + medical
        tracking = track(history['events'] + medical, cutoff, self.case['start_at'])
        prior = self.state['tracking']
        if not self.state.get('cutoff'):
            start = self.case['start_at']
            prior = track(self.history_at(start)['events'], start, start)
        changes = tracking_changes(prior, tracking, cutoff)
        titles = {
            'motivo': 'Motivo da consulta',
            'sintomas': 'Sintomas e achados',
            'antecedentes': 'Antecedentes',
            'medicacao': 'Medicação referida',
            'alergias': 'Informação sobre alergias',
            'avaliacao': 'Avaliação dita pelo médico',
            'plano': 'Plano dito pelo médico',
            'seguimento': 'Acompanhamento',
            'outro_clinico': 'Outra informação clínica',
        }
        sections = [
            {'title': titles[k], 'text': '\n'.join(dict.fromkeys(f['text'] for f in v)), 'sources': v}
            for k, v in report.items()
        ]
        self.index = len(self.segments)
        self.case['segments'] = deepcopy(self.segments)
        self.state.update(
            step=self.index,
            total=self.index,
            status='updated',
            cutoff=cutoff,
            tracking=tracking,
            transitions=self.state['transitions'] + changes,
            evidence=evidence,
            notes=history['notes'],
            dialogue=transcript,
            clinical_findings=findings,
            clinical_report=sections,
            clinical_filter=deepcopy(result),
            pending_roles=sorted(pending_roles),
            mode='audio',
            audio_finished=False,
            model_metadata={'filter': result['model'], 'inference_ms': result['elapsed_ms'], 'models': provenance()},
            audio_uploads=deepcopy(self.uploads),
            audit=[
                {
                    'action': 'local_model_analysis',
                    'version': self.version,
                    'at': cutoff,
                    'rejected': result['rejected'],
                }
            ],
        )
        self.review.approved = None

    def finish(self):
        if self.analyzed_version != self.version or not self.result:
            raise ValueError('Analise a versão atual antes de preparar o relatório.')
        if self.state.get('pending_roles'):
            raise ValueError('Identifique o interveniente dos segmentos clínicos antes de rever o relatório.')
        if self.result['rejected']:
            raise ValueError('Há extrações não verificadas. Reveja a transcrição e volte a analisar.')
        self.state['audio_finished'] = True
        return self.review.preview()[0]

    def view(self):
        return {
            'version': self.version,
            'analyzed_version': self.analyzed_version,
            'segments': deepcopy(self.segments),
            'uploads': deepcopy(self.uploads),
            'analysis': deepcopy(self.state) if self.analyzed_version == self.version else None,
            'needs_analysis': self.analyzed_version != self.version,
        }

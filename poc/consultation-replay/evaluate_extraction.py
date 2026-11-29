"""Measure the real transcription and extraction path on authored synthetic cases."""
from argparse import ArgumentParser
from collections import Counter
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

from audio_live import AudioConsultation
from clinical_identity import clinical_identity
from engine import read
from evaluate_speakers import BLOCK_SECONDS, decode, wav_bytes
from speaker_diarization import SAMPLE_RATE
from tracking import tracked_item


def synthesized_wave(turns):
    voices = {'Médico': 'Joana', 'Utente': 'Luciana'}
    waveforms = []
    with TemporaryDirectory(prefix='clinical-extraction-') as path:
        for index, turn in enumerate(turns):
            role, text = turn.split(': ', 1)
            file = Path(path) / f'turn-{index}.aiff'
            subprocess.run(['/usr/bin/say', '-v', voices[role], '-r', '155', '-o', str(file), text],
                           check=True, capture_output=True)
            waveforms.extend((decode(file), np.zeros(SAMPLE_RATE // 2, dtype='<i2')))
    return np.concatenate(waveforms)


def predicted_facts(visit):
    facts = set()
    for event in visit.state['evidence']:
        if event['encounter_id'] != visit.case['encounter_id'] or event['kind'] not in ('exposure', 'allergy_report'):
            continue
        category, name, status = tracked_item(event)
        facts.add((category, clinical_identity(category, name).key, status))
    return facts


def metrics(counts):
    tp, fp, fn = counts['tp'], counts['fp'], counts['fn']
    return {'tp': tp, 'fp': fp, 'fn': fn, 'precision': tp / (tp + fp) if tp + fp else None,
            'recall': tp / (tp + fn) if tp + fn else None}


def evaluate(mode, cases):
    totals = {group: Counter() for group in ('medication', 'allergies')}
    by_tag = {}
    for case in cases:
        visit = AudioConsultation()
        if mode == 'text':
            visit.add_written('\n'.join(case['turns']))
        else:
            wave = synthesized_wave(case['turns'])
            step = SAMPLE_RATE * BLOCK_SECONDS
            for offset in range(0, len(wave), step):
                visit.add_audio(wav_bytes(wave[offset:offset + step]), str(offset))
        if visit.segments:
            visit.analyze()
        observed = predicted_facts(visit)
        expected = set(map(tuple, case['expected']))
        exact = by_tag.setdefault(case.get('tag', 'outros'), Counter())
        exact['cases'] += 1
        exact['exact'] += observed == expected
        for group, counter in totals.items():
            counter['tp'] += sum(f[0] == group for f in observed & expected)
            counter['fp'] += sum(f[0] == group for f in observed - expected)
            counter['fn'] += sum(f[0] == group for f in expected - observed)
        print(json.dumps({'mode': mode, 'case': case['id'], 'expected': sorted(expected),
                           'observed': sorted(observed),
                          'transcript': [{'role': s['speaker'], 'text': s['text']} for s in visit.segments],
                          'unresolved_speakers': visit.state.get('pending_roles', []),
                          'rejected_extractions': visit.state.get('clinical_filter', {}).get('rejected', [])},
                         ensure_ascii=False), flush=True)
    print(json.dumps({'mode': mode, 'metrics': {g: metrics(c) for g, c in totals.items()},
                      'exact_cases': {tag: f"{c['exact']}/{c['cases']}" for tag, c in sorted(by_tag.items())},
                      'exact_total': f"{sum(c['exact'] for c in by_tag.values())}/{sum(c['cases'] for c in by_tag.values())}"},
                     ensure_ascii=False), flush=True)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=('text', 'audio', 'both'), default='both')
    parser.add_argument('--case', action='append', help='Only run these fixture IDs')
    args = parser.parse_args()
    cases = [case for case in read('extraction-reference.json') if not args.case or case['id'] in args.case]
    if not cases:
        parser.error('Nenhum caso corresponde à seleção.')
    for mode in ('text', 'audio') if args.mode == 'both' else (args.mode,):
        evaluate(mode, cases)

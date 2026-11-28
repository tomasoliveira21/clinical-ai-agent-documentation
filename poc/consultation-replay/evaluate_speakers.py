"""Measure voice and role attribution on annotated synthetic consultations."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
import itertools
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from time import perf_counter
import wave

import imageio_ffmpeg
import numpy as np

from audio_live import AudioConsultation
from speaker_diarization import SAMPLE_RATE

BLOCK_SECONDS = 12
UNCONFIRMED = 'por identificar'
CLINICAL_ROLES = ('médico', 'doente')
EXAMPLES = {
    'alternancia': [
        ('médico', 'Bom dia. Como se tem sentido esta semana?', .5),
        ('doente', 'Bom dia. Desde ontem sinto uma dor no joelho quando subo escadas.', .5),
        ('médico', 'Tem febre ou sentiu falta de ar? Já teve estes sintomas antes?', .4),
        ('doente', 'Não tenho febre. Esta dor começou quando fui às compras na quarta-feira.', .4),
        ('médico', 'Vou observar o joelho e rever a lista de medicação consigo.', .5),
        ('doente', 'Sim.', .3),
        ('médico', 'Que medicamentos está a tomar? Trouxe a lista que lhe deram?', .35),
        ('doente', 'Trouxe. Já não tomo o medicamento para a tensão arterial.', .39),
        ('médico', 'Vou registar a alteração e depois combinamos a próxima consulta.', .37),
        ('doente', 'Também tenho uma nota sobre as minhas alergias na mochila.', .4),
        ('médico', 'Posso ver essa nota? É importante confirmar a data antes de a guardar.', .4),
    ],
    'interrupcoes': [
        ('doente', 'Desde segunda-feira que sinto um desconforto no peito quando respiro fundo.', .1),
        ('médico', 'Pode dizer-me quando começou e se tem sentido falta de ar?', .3),
        ('acompanhante', 'Sou o familiar. Trouxe os papéis que pediu na semana passada.', -.8),
        ('doente', 'Não. Ainda tomo a medicação que ficou na lista da alta.', .45),
        ('médico', 'Antes de continuarmos, quero ouvir a sua versão e rever a medicação da consulta anterior.', .2),
        ('doente', 'Esqueci-me de dizer que a alergia já estava anotada no hospital.', -1.2),
        ('acompanhante', 'Eu tenho aqui o papel que encontrámos em casa.', .25),
        ('médico', 'Vou verificar o registo de alergias. O que aconteceu da última vez que tomou o medicamento?', .45),
        ('doente', 'Fiquei com a pele muito vermelha e contei isso na última consulta.', .4),
        ('médico', 'Obrigado. Vou guardar o que me contou e indicar a origem da informação.', .45),
        ('acompanhante', 'Posso ficar com uma cópia para ajudar a arrumar os documentos?', -.7),
        ('doente', 'Sim, já tenho a minha nota e vou revê-la antes de sair.', .3),
    ],
}


def decode(path):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    data = subprocess.check_output([ffmpeg, '-v', 'error', '-i', str(path), '-ac', '1',
                                    '-ar', str(SAMPLE_RATE), '-f', 's16le', 'pipe:1'])
    return np.frombuffer(data, dtype='<i2')


def say_clips(example, directory):
    voices = {'médico': 'Joana', 'doente': 'Luciana', 'acompanhante': 'Grandpa (Portuguese (Brazil))'}
    if example == 'interrupcoes':
        voices['médico'], voices['doente'] = voices['doente'], voices['médico']
    clips = []
    end = 0
    for index, (role, text, gap) in enumerate(EXAMPLES[example]):
        path = directory / f'{example}-{index}.aiff'
        subprocess.run(['/usr/bin/say', '-v', voices[role], '-r', '155', '-o', str(path), text],
                       check=True, capture_output=True)
        signal = decode(path).astype(np.float32)
        # Remove leading and trailing synthesis silence before laying out the turns.
        active = np.flatnonzero(np.abs(signal) > 250)
        signal = signal[active[0]:active[-1] + 1]
        signal *= 6000.0 / np.max(np.abs(signal))
        start = max(0, end + round(gap * SAMPLE_RATE))
        stop = start + len(signal)
        end = max(end, stop)
        clips.append((role, start, stop, signal))
    pcm = np.zeros(end, dtype=np.float32)
    for _, start, stop, signal in clips:
        pcm[start:stop] += signal
    if example == 'interrupcoes':
        pcm += np.random.default_rng(21).normal(0, 125, size=end)
    reference = [(role, start / SAMPLE_RATE, stop / SAMPLE_RATE) for role, start, stop, _ in clips]
    return pcm.astype('<i2'), reference


def wav_bytes(samples):
    buffer = BytesIO()
    with wave.open(buffer, 'wb') as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        wav.writeframes(samples.tobytes())
    return buffer.getvalue()


def replay_audio(samples, *, live):
    consultation = AudioConsultation()
    offsets = {}
    live_segments = []
    block = SAMPLE_RATE * BLOCK_SECONDS
    for start in range(0, len(samples), block):
        chunk_id = f'block-{start // block}'
        offsets[chunk_id] = start / SAMPLE_RATE
        consultation.add_audio(wav_bytes(samples[start:start + block]), chunk_id)
        if live:
            consultation.segments, consultation.voice_roles = consultation.identify_speakers()
            live_segments.extend(s for s in consultation.segments if s['source']['chunk_id'] == chunk_id)
    final, _ = consultation.identify_speakers()

    def timeline(segments):
        return [
            (s['speaker'], offsets[s['source']['chunk_id']] + s['source']['start'],
             offsets[s['source']['chunk_id']] + s['source']['end'], s.get('voice_id'))
            for s in segments
        ]

    return timeline(final), timeline(live_segments)


def role_scores(reference, predicted, duration):
    # Use 20 ms frames and a tolerance only at non-overlapping reference boundaries.
    stride = .02
    time = np.arange(stride / 2, duration, stride)
    roles = tuple(dict.fromkeys(role for role, _, _ in reference))
    ref_full = np.zeros((len(roles), len(time)), dtype=bool)
    ref_core = ref_full.copy()
    for role, start, stop in reference:
        row = roles.index(role)
        # Trim the reference only for single-speaker scoring. Overlap is counted on the full reference.
        collar = min(.15, (stop - start) / 4)
        ref_full[row] |= (time >= start) & (time < stop)
        ref_core[row] |= (time >= start + collar) & (time < stop - collar)
    solo = ref_full.sum(axis=0) == 1
    overlap = ref_full.sum(axis=0) > 1
    assigned = np.full(len(time), '', dtype='<U16')
    voices = np.full(len(time), '', dtype='<U16')
    for role, start, stop, voice in predicted:
        indexes = (time >= start) & (time < stop)
        if role != UNCONFIRMED:
            assigned[indexes] = role
        if voice:
            voices[indexes] = voice
    gold = np.array(roles)[ref_core.argmax(axis=0)]
    target = solo & ref_core.any(axis=0) & np.isin(gold, CLINICAL_ROLES)
    guest = solo & ref_core.any(axis=0) & ~np.isin(gold, CLINICAL_ROLES)
    correct = int((target & (assigned == gold)).sum())
    errors = int((target & (assigned != '') & (assigned != gold)).sum())
    total = int(target.sum())

    # Acoustic diagnostic after optimal one-to-one mapping. It ignores role inference.
    found = sorted(set(voices[target]) - {''})
    best_matching = 0
    if found:
        for mapping in itertools.permutations(found + ['', ''], len(CLINICAL_ROLES)):
            matches = sum(int((target & (gold == role) & (voices == voice)).sum())
                          for role, voice in zip(CLINICAL_ROLES, mapping) if voice)
            best_matching = max(best_matching, matches)

    return {
        'policy_precision_pct': round(100 * correct / (correct + errors), 1) if correct + errors else None,
        'attributed_pct': round(100 * (correct + errors) / total, 1),
        'correctly_labelled_seconds': round(correct * stride, 2),
        'incorrectly_labelled_seconds': round(errors * stride, 2),
        'unlabelled_seconds': round((total - correct - errors) * stride, 2),
        'reference_seconds': round(total * stride, 2),
        'acoustic_correct_pct': round(100 * best_matching / total, 1),
        'overlap_seconds': round(int(overlap.sum()) * stride, 2),
        'overlap_labelled_seconds': round(int((overlap & (assigned != '')).sum()) * stride, 2),
        'guest_labelled_seconds': round(int((guest & (assigned != '')).sum()) * stride, 2),
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--fixture-dir', type=Path,
                        default=Path(__file__).resolve().parent / 'data' / 'audio-tests')
    parser.add_argument('--case', choices=[*EXAMPLES, 'consulta-10-min'], action='append')
    parser.add_argument('--live', action='store_true', help='Also measure labels available when each block arrives')
    args = parser.parse_args()

    with TemporaryDirectory(prefix='clinical-synthetic-diarization-') as folder:
        for name in args.case or [*EXAMPLES, 'consulta-10-min']:
            if name == 'consulta-10-min':
                source = args.fixture_dir / 'consulta-v01-10min'
                samples = decode(source / 'consulta-v01-10min-pt-pt.mp3')
                timeline = json.loads((source / 'timeline.json').read_text())['turns']
                reference = [(s['speaker'], s['start_seconds'], s['end_seconds']) for s in timeline]
            else:
                samples, reference = say_clips(name, Path(folder))
            start = perf_counter()
            predicted, incremental = replay_audio(samples, live=args.live)
            duration = len(samples) / SAMPLE_RATE
            result = {'case': name, 'audio_sha256': sha256(samples.tobytes()).hexdigest(), 'processing_seconds': round(perf_counter() - start, 1),
                      'final': role_scores(reference, predicted, duration)}
            if args.live:
                result['live'] = role_scores(reference, incremental, duration)
            print(json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()

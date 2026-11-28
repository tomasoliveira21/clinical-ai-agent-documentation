"""Local diarization and consultation-scoped voice matching."""
from dataclasses import dataclass
from functools import lru_cache
from math import sqrt

SEGMENTATION = 'speaker-segmentation.onnx'
EMBEDDING = 'speaker-embedding.onnx'
CAMPLUS = 'speaker-embedding-campplus.onnx'
SAMPLE_RATE = 16000
MIN_VOICE_SECONDS = 1.0
MATCH_THRESHOLD = 0.72
NEW_VOICE_THRESHOLD = 0.64
MATCH_MARGIN = 0.10
MAX_VOICES = 8


@dataclass(frozen=True)
class SpeechTurn:
    start: float
    end: float
    speaker: int


def embedding_path(folder):
    candidate = folder / CAMPLUS
    return candidate if candidate.is_file() else folder / EMBEDDING


@lru_cache(maxsize=1)
def models(folder):
    import sherpa_onnx as sherpa

    config = sherpa.OfflineSpeakerDiarizationConfig(
        segmentation=sherpa.OfflineSpeakerSegmentationModelConfig(
            pyannote=sherpa.OfflineSpeakerSegmentationPyannoteModelConfig(
                model=str(folder / SEGMENTATION),
            ),
            num_threads=2,
        ),
        embedding=sherpa.SpeakerEmbeddingExtractorConfig(
            model=str(embedding_path(folder)), num_threads=2,
        ),
        clustering=sherpa.FastClusteringConfig(num_clusters=-1, threshold=0.5),
        min_duration_on=0.25,
        min_duration_off=0.3,
    )
    if not config.validate():
        raise ValueError('Configuração dos modelos de separação de vozes inválida.')
    return (sherpa.OfflineSpeakerDiarization(config),
            sherpa.SpeakerEmbeddingExtractor(config.embedding))


def pause_boundaries(audio):
    """Find sustained quiet between words, using the recording's noise floor."""
    import numpy as np

    width = SAMPLE_RATE // 50
    frame_count = len(audio) // width
    if frame_count < 12:
        return []
    frames = audio[:width * frame_count].reshape(frame_count, width)
    rms = np.sqrt(np.mean(frames ** 2, axis=1))
    noise, speech = np.percentile(rms, [12, 85])
    threshold = max(.0015, min(float(noise) * 2.4, float(speech) * .28))
    quiet = np.flatnonzero(rms < threshold)
    runs = np.split(quiet, np.flatnonzero(np.diff(quiet) > 1) + 1)
    return [float(np.mean(run[[0, -1]] + .5) / 50) for run in runs if len(run) >= 11]


def split_at_pauses(turns, pauses):
    """Encode isolated utterances even when block-level clustering merges their voices."""
    pieces = []
    for t in turns:
        start, end = t.start, t.end
        cuts = [pause for pause in pauses if start + .18 < pause < end - .18]
        points = [start, *cuts, end]
        pieces.extend((a, b) for a, b in zip(points, points[1:]))
    return [SpeechTurn(a, b, speaker) for speaker, (a, b) in enumerate(sorted(pieces))]


def diarize(audio, folder):
    import numpy as np

    diarizer, extractor = models(folder)
    clusters = [SpeechTurn(t.start, t.end, t.speaker) for t in diarizer.process(audio).sort_by_start_time()]
    turns = split_at_pauses(clusters, pause_boundaries(audio))
    embeddings = {}
    # Extract an embedding from exclusive speech only. Simultaneous speech does not establish a voice.
    boundaries = sorted({point for turn in turns for point in (turn.start, turn.end)})
    samples = {turn.speaker: [] for turn in turns}
    for start, end in zip(boundaries, boundaries[1:]):
        speakers = {turn.speaker for turn in turns if turn.start <= start and turn.end >= end}
        if len(speakers) == 1:
            samples[speakers.pop()].append(audio[round(start * SAMPLE_RATE):round(end * SAMPLE_RATE)])
    for speaker, chunks in samples.items():
        if sum(len(chunk) for chunk in chunks) < MIN_VOICE_SECONDS * SAMPLE_RATE:
            continue
        stream = extractor.create_stream()
        stream.accept_waveform(SAMPLE_RATE, np.concatenate(chunks))
        stream.input_finished()
        if extractor.is_ready(stream):
            embeddings[speaker] = tuple(float(value) for value in extractor.compute(stream))
    return turns, embeddings


def which_voice(turns, start, end):
    """Return a speaker only when there is enough non-overlapping evidence."""
    overlaps = {}
    for turn in turns:
        overlap = min(turn.end, end) - max(turn.start, start)
        if overlap > 0:
            overlaps[turn.speaker] = overlaps.get(turn.speaker, 0) + overlap
    if not overlaps or end <= start:
        # Timestamps at a turn boundary can miss a brief initial word.
        nearby = {turn.speaker for turn in turns if turn.start < end + .14 and turn.end > start - .14}
        return next(iter(nearby)) if len(nearby) == 1 and end - start <= .25 else None
    midpoint = (start + end) / 2
    if len({turn.speaker for turn in turns if turn.start <= midpoint < turn.end}) > 1:
        return None
    speaker = max(overlaps, key=overlaps.get)
    other = max((score for key, score in overlaps.items() if key != speaker), default=0.0)
    if overlaps[speaker] >= 0.5 * (end - start) and other < 0.35 * overlaps[speaker]:
        return speaker
    return None


def align_speakers(segments, turns):
    """Split a Whisper segment at speaker boundaries using its word timestamps."""
    result = []
    for segment in segments:
        words = segment.get('words', [])
        if not words:
            result.append({**segment, 'local_voice': which_voice(turns, segment['start'], segment['end'])})
            continue
        groups = []
        for word in words:
            start, end = word['start'], word['end']
            voice = which_voice(turns, start, end)
            if groups and groups[-1]['local_voice'] == voice:
                groups[-1]['text'] += word['word']
                groups[-1]['end'] = end
            else:
                groups.append({'text': word['word'], 'start': start, 'end': end, 'local_voice': voice})
        for group in groups:
            group['text'] = group['text'].strip()
            if group['text']:
                result.append(group)
    return result


def unit_vector(values):
    norm = sqrt(sum(value * value for value in values))
    return tuple(value / norm for value in values) if norm > 0 else ()


class VoiceTracker:
    """Relate speaker labels across microphone blocks within this consultation."""

    def __init__(self):
        self.profiles = {}

    def match(self, embeddings, intervals=None):
        matches = {}
        occupied = {}
        intervals = intervals or {}
        for local_voice, embedding in embeddings.items():
            vector = unit_vector(embedding)
            if not vector:
                continue
            scores = sorted((
                (sum(x * y for x, y in zip(vector, previous)), voice)
                for voice, previous in self.profiles.items() if len(vector) == len(previous)
            ), reverse=True)
            best, voice = scores[0] if scores else (0.0, None)
            runner_up = scores[1][0] if len(scores) > 1 else 0.0
            interval = intervals.get(local_voice)
            if voice and best >= MATCH_THRESHOLD:
                if best - runner_up < MATCH_MARGIN:
                    continue
                previous_intervals = occupied.get(voice, [])
                if any(interval is None or previous is None
                       or min(interval[1], previous[1]) - max(interval[0], previous[0]) > .10
                       for previous in previous_intervals):
                    continue
                previous = self.profiles[voice]
                self.profiles[voice] = unit_vector(tuple(.15 * x + .85 * y for x, y in zip(vector, previous)))
            elif best < NEW_VOICE_THRESHOLD and len(self.profiles) < MAX_VOICES:
                voice = 'V' + str(len(self.profiles) + 1)
                self.profiles[voice] = vector
            else:
                continue
            matches[local_voice] = voice
            occupied.setdefault(voice, []).append(interval)
        return matches

"""Rank notes already eligible for this patient and cutoff."""
from collections import OrderedDict
import re
from threading import Lock
from time import perf_counter

from audio_limits import FILTER_TIMEOUT_SECONDS
from clinical_identity import identity_aliases, normalized
from local_models import EXECUTOR, cited_name, clinical_model, status
from tracking import instant, tracked_item

STOP_WORDS = set('a o e um uma de da do das dos no na em para por com que me lhe ja se tem esta'.split())
PASSAGES = OrderedDict()
EMBED_LOCK = Lock()


def vectors_ready():
    return status()['filter_ready']


def encode(texts):
    """Pool the installed Qwen model's hidden states into unit vectors."""
    import mlx.core as mx

    model, tokenizer = clinical_model()
    sequences = [tokenizer.encode(text)[:192] for text in texts]
    length = max(map(len, sequences))
    ids = mx.array([sequence + [0] * (length - len(sequence)) for sequence in sequences])
    lengths = mx.array([len(sequence) for sequence in sequences])
    hidden = model.model(ids)
    mask = (mx.arange(length)[None, :] < lengths[:, None])[..., None]
    pooled = (hidden.astype(mx.float32) * mask).sum(axis=1) / lengths[:, None]
    vectors = pooled / mx.maximum(mx.linalg.norm(pooled, axis=1, keepdims=True), 1e-12)
    mx.eval(vectors)
    return vectors.tolist()


def semantic_ranking(query, notes):
    import numpy as np

    with EMBED_LOCK:
        passages = list(dict.fromkeys(note['text'][:1700] for note in notes))
        missing = [text for text in passages if text not in PASSAGES]
        for start in range(0, len(missing), 8):
            batch = missing[start:start + 8]
            vectors = EXECUTOR.submit(encode, batch).result(timeout=FILTER_TIMEOUT_SECONDS)
            for text, vector in zip(batch, vectors):
                PASSAGES[text] = np.array(vector, dtype='float32')
        query_vector = np.array(EXECUTOR.submit(encode, [query]).result(timeout=FILTER_TIMEOUT_SECONDS)[0],
                                dtype='float32')
        for text in passages:
            PASSAGES.move_to_end(text)
        matrix = np.array([PASSAGES[note['text'][:1700]] for note in notes])
        centre = matrix.mean(axis=0)
        centered = matrix - centre
        scores = (centered @ (query_vector - centre)) / np.maximum(np.linalg.norm(centered, axis=1), 1e-12)
        while len(PASSAGES) > 4096:
            PASSAGES.popitem(last=False)
    return [notes[i] for i in sorted(range(len(notes)), key=lambda i: scores[i], reverse=True)]


def mentioned_events(dialogue, events, *, use_aliases=False):
    matches = set()
    for event in events:
        category, name, _ = tracked_item(event)
        if not category:
            name = event.get('description')
        if name and any(cited_name(alias, dialogue)
                        for alias in (identity_aliases(category, name) if use_aliases else (name,))):
            matches.add(event['event_id'])
    return matches


def baseline_rank(dialogue, history):
    mentioned = mentioned_events(dialogue, history['events'])
    return sorted(history['notes'],
                  key=lambda note: (bool(mentioned.intersection(note['evidence_ids'])),
                                    instant(note['available_at'])), reverse=True)


def tokens(text):
    return set(re.findall(r'\w+', normalized(text))) - STOP_WORDS


def rank_notes(dialogue, recent, history, limit=6):
    started = perf_counter()
    baseline = baseline_rank(dialogue, history)
    ranking, strategy = baseline, 'mentions'
    if baseline and recent.strip() and vectors_ready():
        terms = tokens(recent)
        mentioned = mentioned_events(dialogue, history['events'], use_aliases=True)
        scores = {note['note_id']: len(terms.intersection(tokens(note['text'])))
                  + 5 * bool(mentioned.intersection(note['evidence_ids'])) for note in baseline}
        lexical = [note for note in sorted(baseline, key=lambda n: scores[n['note_id']], reverse=True)
                   if scores[note['note_id']] > 0]
        semantic = semantic_ranking(recent[-1600:], baseline)
        fused = {note['note_id']: 0.0 for note in baseline}
        for ranked in (lexical, semantic):
            for position, note in enumerate(ranked, start=1):
                fused[note['note_id']] += 1 / (10 + position)
        ranking = sorted(baseline, key=lambda note: fused[note['note_id']], reverse=True)
        strategy = 'hybrid'
    return ranking[:limit], {
        'strategy': strategy, 'candidate_count': len(baseline),
        'elapsed_ms': round((perf_counter() - started) * 1000, 1),
    }

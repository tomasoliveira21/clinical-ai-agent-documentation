"""Compare the original ranking and hybrid retrieval on labeled development examples."""
from time import perf_counter

from engine import read, retrieve_history
from hybrid_retrieval import baseline_rank, rank_notes, vectors_ready


def evaluate():
    if not vectors_ready():
        raise SystemExit('Prepare o modelo local com setup-local.sh.')
    fixture = read('retrieval-reference.json')
    patient_id = fixture['patient_id']
    events, notes = [], []
    for item in fixture['notes']:
        subject = item.get('patient_id', patient_id)
        date = item['date'] + 'T10:00:00Z'
        common = {'patient_id': subject, 'available_at': date}
        entity = {'allergen': item['allergen']} if 'allergen' in item else {'ingredient': item['ingredient']}
        kind = 'allergy_record' if 'allergen' in entity else 'medication_record'
        events.append({**common, **entity, 'event_id': item['id'], 'effective_at': date,
                       'revision': 1, 'kind': kind})
        notes.append({**common, 'note_id': item['id'], 'text': item['text'], 'evidence_ids': [item['id']]})
    eligible = retrieve_history(events, notes, patient_id, fixture['cutoff'])
    actual = {note['note_id'] for note in eligible['notes']}
    if {'FUTURE', 'OTHER'} & actual:
        raise ValueError('A consulta incluiu fontes de fora do recorte temporal ou do utente.')

    limits = (3, 6)
    results = {name: {k: [] for k in limits} for name in ('menções', 'híbrido')}
    times = {name: [] for name in results}
    for case in fixture['queries']:
        expected = set(case['relevant'])
        if not expected or not expected <= actual:
            raise ValueError('Uma referência não pertence ao histórico elegível.')
        query = case['text']
        start = perf_counter()
        baseline = baseline_rank(query, eligible)
        times['menções'].append((perf_counter() - start) * 1000)
        hybrid, details = rank_notes(query, query, eligible)
        times['híbrido'].append(details['elapsed_ms'])
        for name, ranked in (('menções', baseline), ('híbrido', hybrid)):
            ids = [note['note_id'] for note in ranked]
            for k in limits:
                results[name][k].append(len(set(ids[:k]) & expected) / len(expected))
        print(f"{query} | referência {', '.join(case['relevant'])} | "
              f"menções {[n['note_id'] for n in baseline[:3]]} | híbrido {[n['note_id'] for n in hybrid[:3]]}")
    for name in results:
        for k in limits:
            scores = results[name][k]
            print(f'{name} | recall@{k} {sum(scores) / len(scores):.1%}')
        print(f'{name} | ms primeira consulta {times[name][0]:.1f} | '
              f'ms média restantes {sum(times[name][1:]) / len(times[name][1:]):.1f}')


if __name__ == '__main__':
    evaluate()

"""Compare synthetic reference answers with the module 2 replay and retrieval."""
import asyncio

from engine import Replay, read, retrieve_history
from history_graph import (EVENT_TYPES, build_graph, infer_record_types, query_ids, query_substance_class,
                           query_tracking, tracking_graph)
from tracking import evidence_ref, instant, track


def evaluate_static(case):
    """Check states built from authored records, then compare the RDF state with the Python state."""
    state = track(case['events'], case['cutoff'], case['start_at'])
    passed = True
    for target in case['expected']:
        row = next((row for row in state[target['group']] if row['name'] == target['name']), {})
        passed &= (row.get('status') == target['status'] and row.get('historical') is target['historical']
                   and set(row.get('evidence_ids', [])) == set(target['sources'])
                   and set(row.get('context_evidence_ids', [])) == set(target.get('context', [])))
    passed &= sum(len(rows) for rows in state.values()) == len(case['expected'])
    graph = tracking_graph(case['patient'], 'EVAL', {'cutoff': case['cutoff'], 'tracking': state,
                                                     'evidence': case['events'], 'notes': []})
    from_graph = {(str(r.category), str(r.item), str(r.status), str(r.sourceId)) for r in query_tracking(graph, case['patient'])}
    from_python = {(group, row['name'], row['status'], ref)
                   for group, rows in state.items() for row in rows for ref in row['evidence_ids']}
    passed &= from_graph == from_python
    print(f"{case['id']} · estado e consulta SPARQL do estado · {'OK' if passed else 'FALHOU'}")
    return passed


def evaluate_hierarchy(spec):
    """Retrieve records by ATC class, with and without OWL RL inference."""
    graph = build_graph(spec['events'], [])
    without = {q['class']: query_substance_class(graph, spec['patient'], spec['cutoff'], q['class']) for q in spec['queries']}
    infer_record_types(graph)
    passed = True
    for query in spec['queries']:
        found = query_substance_class(graph, spec['patient'], spec['cutoff'], query['class'])
        ok = found == set(query['expected']) and without[query['class']] == set(query['without_inference'])
        passed &= ok
        print(f"Classe ATC {query['class']} · sem inferência {sorted(without[query['class']]) or '0 fontes'}"
              f" · com OWL RL {sorted(found) or '0 fontes'} · {'OK' if ok else 'FALHOU'}")
    return passed


async def evaluate():
    reference = read('tracking-reference.json')
    replays = {}
    matches = []
    for target in reference['replay']:
        scenario = target['scenario']
        if scenario not in replays:
            replays[scenario] = await Replay(scenario).run()
        state = replays[scenario][target['step'] - 1]
        row = next((row for row in state['tracking'][target['group']] if row['name'] == target['name']), {})
        sources = {evidence_ref(e) for e in state['evidence']}
        passed = (
            row.get('status') == target['status']
            and row.get('historical') is target['historical']
            and row.get('evidence_ids') == target['sources']
            and set(target['sources']) <= sources
        )
        matches.append(passed)
        print(f"{scenario} · {target['step']} · {target['name']} · {'OK' if passed else 'FALHOU'}")

    spec = reference['temporal']
    events, notes = spec['events'], spec['notes']
    patient, cutoff = spec['patient'], spec['cutoff']
    python_ids = {evidence_ref(e) for e in events if e['patient_id'] == patient
                  and e['kind'] in EVENT_TYPES
                  and max(instant(e['effective_at']), instant(e['available_at'])) <= instant(cutoff)}
    graph = build_graph(events, notes)
    explicit = query_ids(graph, patient, cutoff)
    without_owl = query_ids(graph, patient, cutoff, generic=True)
    infer_record_types(graph)
    with_owl = query_ids(graph, patient, cutoff, generic=True)
    for label, ids in [('Python', python_ids), ('SPARQL com tipos explícitos', explicit),
                       ('SPARQL com classe genérica, antes de OWL RL', without_owl),
                       ('SPARQL com classe genérica, após OWL RL', with_owl)]:
        print(f"{label} · {', '.join(sorted(ids)) or '0 fontes'}")
    selected = retrieve_history(events, notes, patient, cutoff)
    tracked = track(selected['events'], cutoff, spec['start_at'])
    status = {group: {row['name']: row['status'] for row in rows} for group, rows in tracked.items()}
    expected = set(spec['expected_ids'])
    temporal = (python_ids == explicit == with_owl == expected and not without_owl
                and [n['note_id'] for n in selected['notes']] == spec['expected_notes']
                and status == spec['expected_status']
                and tracked['medication'][0]['evidence_ids'] == ['E1@1', 'E2@1']
                and tracked['allergies'][0]['evidence_ids'] == ['E5@1'])
    print(f"Recorte temporal, isolamento, notas, contradição e dúvida · {'OK' if temporal else 'FALHOU'}")
    static = [evaluate_static(case) for case in reference['static']]
    hierarchy = evaluate_hierarchy(reference['hierarchy'])
    return all(matches) and temporal and all(static) and hierarchy


if __name__ == '__main__':
    raise SystemExit(0 if asyncio.run(evaluate()) else 1)

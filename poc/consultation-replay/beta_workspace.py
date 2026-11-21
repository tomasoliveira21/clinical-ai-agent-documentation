"""Source notes available for the module 2 workspace."""

from engine import retrieve_history
from tracking import instant, tracked_item


def context_at(consultation, cutoff):
    history = retrieve_history(consultation.history, consultation.notes, consultation.case['patient_id'],
                               cutoff, consultation.graph)
    topics = {}
    for event in history['events']:
        category, _, _ = tracked_item(event)
        topics[event['event_id']] = 'Medicação' if category == 'medication' else 'Alergias'
    sources = []
    for note in history['notes']:
        labels = sorted({topics[event_id] for event_id in note['evidence_ids']})
        if labels:
            sources.append({**note, 'topic': ' / '.join(labels)})
    sources.sort(key=lambda note: instant(note['available_at']), reverse=True)
    return {
        'notes': sources,
        'medication': sum(topic == 'Medicação' for topic in topics.values()),
        'allergies': sum(topic == 'Alergias' for topic in topics.values()),
    }

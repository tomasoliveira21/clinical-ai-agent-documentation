"""Reconstruct documented medication and allergy state from cited JSON observations."""
from datetime import datetime
import re


def instant(value):
    date = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if date.tzinfo is None:
        raise ValueError('Timezone required')
    return date


def evidence_ref(event):
    return f"{event['event_id']}@{event['revision']}"


STATUS_LABELS = {
    'current': 'Toma referida',
    'not_current': 'Toma suspensa ou terminada, segundo o registo',
    'documented': 'Alergia registada, por confirmar',
    'reported': 'Alergia referida',
    'refuted': 'Alergia negada para esta substância',
    'unknown': 'Por esclarecer',
    'conflict': 'Informações contraditórias',
}


def tracked_item(event):
    kind = event['kind']
    if kind in ('allergy_report', 'allergy_record'):
        return 'allergies', event.get('allergen') or event.get('description'), event.get('value', 'documented')
    if kind in ('exposure', 'prescription', 'medication_record'):
        # A medication record or prescription is evidence that a record exists.
        value = event['value'] if kind == 'exposure' else None
        return 'medication', event.get('ingredient') or event.get('description'), value
    return None, None, None


def explicit_change(text):
    return bool(re.search(
        r'^(?:correção|enganei-me|afinal|na verdade)\b|\b(?:já não tomo|deixei de tomar|suspendi)\b',
        text, re.I,
    ))


def competing_claims(assertions, latest, start):
    """Keep independently sourced, contradictory claims from the same consultation."""
    newest, _, value = latest[-1]
    opposites = {'current': 'not_current', 'not_current': 'current',
                 'reported': 'refuted', 'refuted': 'reported'}
    opposite = opposites.get(value)
    if opposite is None or newest.get('corrects_prior') or instant(newest['effective_at']) < start:
        return latest
    candidates = sorted(assertions, key=lambda row: (instant(row[0]['effective_at']),
                                                      row[0].get('source_offset', 0)), reverse=True)
    competing = []
    for row in candidates:
        event, _, status = row
        date = instant(event['effective_at'])
        if date < start:
            break
        if date < instant(newest['effective_at']) and status == opposite:
            competing.append(row)
        if event.get('corrects_prior') or status == 'unknown':
            break
    return latest + competing


def track(events, cutoff, consultation_start):
    groups = {}
    cutoff_time, start = instant(cutoff), instant(consultation_start)
    result = {'medication': [], 'allergies': []}
    for event in events:
        if max(instant(event['available_at']), instant(event['effective_at'])) > cutoff_time:
            continue
        category, name, value = tracked_item(event)
        if not name:
            continue
        key = category, name.casefold()
        observations = groups.setdefault(key, [])
        observations.append((event, name, value))
    for (category, _), observations in groups.items():
        assertions = [row for row in observations if row[2] is not None]
        candidates = assertions or observations
        date = max(instant(row[0]['effective_at']) for row in candidates)
        latest = [row for row in candidates if instant(row[0]['effective_at']) == date]
        # Ordered phrases in one transcript distinguish a later correction from simultaneous independent records.
        corrections = [row for row in latest if row[0].get('corrects_prior') and row[0].get('evidence_ids')]
        if corrections:
            correction = max(corrections, key=lambda row: row[0]['source_offset'])
            latest = [row for row in latest if (
                row[0].get('evidence_ids') != correction[0]['evidence_ids']
                or row[0].get('source_offset', 0) >= correction[0]['source_offset']
            )]
        if len({row[2] for row in latest}) == 1:
            latest = competing_claims(assertions, latest, start)
        values = {row[2] for row in latest}
        status = (next(iter(values)) or 'unknown') if len(values) == 1 else 'conflict'
        event, name, _ = latest[0]
        result[category].append({
            'name': name, 'status': status, 'effective_at': event['effective_at'],
            'historical': date < start,
            'evidence_ids': [evidence_ref(row[0]) for row in latest],
        })
    return result


def tracking_changes(before, after, cutoff):
    changes = []
    for category in ('medication', 'allergies'):
        prior = {row['name'].casefold(): row for row in before.get(category, [])}
        current = {row['name'].casefold(): row for row in after[category]}
        for key, row in current.items():
            old = prior.get(key)
            if old is None or (row['status'], row['historical']) != (old['status'], old['historical']):
                changes.append({'category': category, 'name': row['name'], 'status': row['status'],
                                'at': cutoff, 'evidence_ids': row['evidence_ids']})
        for key, row in prior.items():
            if key not in current:
                changes.append({'category': category, 'name': row['name'], 'status': 'removed',
                                'at': cutoff, 'evidence_ids': []})
    return changes

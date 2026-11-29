"""Reconstruct documented medication and allergy state from cited JSON observations."""
from datetime import datetime
import re

from clinical_identity import clinical_identity, is_recognized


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
    'record_ended': 'Registo de medicação terminado, toma por confirmar',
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
    """Keep independently sourced, contradictory claims from the same consultation.

    A speaker's correction replaces that speaker's earlier statements, but not what another
    speaker, such as the physician reading an earlier record, contributed.
    """
    newest, _, value = latest[-1]
    opposites = {'current': 'not_current', 'not_current': 'current',
                 'reported': 'refuted', 'refuted': 'reported'}
    opposite = opposites.get(value)
    if opposite is None or instant(newest['effective_at']) < start:
        return latest
    replaced = superseded(assertions)
    candidates = sorted(assertions, key=lambda row: (instant(row[0]['effective_at']),
                                                      row[0].get('source_offset', 0)), reverse=True)
    competing = []
    for row in candidates:
        event, _, status = row
        date = instant(event['effective_at'])
        if date < start:
            break
        if id(row) in replaced:
            continue
        if date < instant(newest['effective_at']) and status == opposite:
            competing.append(row)
        if status == 'unknown':
            break
    return latest + competing


def superseded(assertions):
    """Statements a later correction replaced: same consultation and same speaker, whichever visit reads them."""
    def order(row):
        return instant(row[0]['effective_at']), row[0].get('source_offset', 0)

    replaced = set()
    for fix in assertions:
        encounter = fix[0].get('encounter_id')
        if fix[0].get('corrects_prior') and encounter:
            replaced.update(id(row) for row in assertions
                            if row is not fix and row[0].get('encounter_id') == encounter
                            and row[0].get('speaker') == fix[0].get('speaker')
                            and row[2] != fix[2] and order(row) < order(fix))
    return replaced


def prior_allergy_evidence(assertions, latest, start):
    """A prior allergy entry remains relevant when a later report denies it."""
    positive = {'documented', 'reported'}
    values = {row[2] for row in latest}
    opposite = positive if values == {'refuted'} else {'refuted'} if values <= positive else set()
    if not opposite:
        return latest
    replaced = superseded(assertions)
    previous = [row for row in assertions if row[2] in opposite
                and (instant(row[0]['effective_at']) < start or row[0]['kind'] == 'allergy_record')
                and row not in latest and id(row) not in replaced]
    return latest + previous


def record_end(candidates, cutoff):
    """An ended source interval documents record closure, not non-adherence."""
    records = [row for row in candidates if row[0]['kind'] == 'medication_record']
    if not records or any(not row[0].get('stop') or instant(row[0]['stop']) > cutoff for row in records):
        return None
    ended = max(records, key=lambda row: instant(row[0]['stop']))
    stop = instant(ended[0]['stop'])
    if any(row[0]['kind'] == 'prescription' and instant(row[0]['effective_at']) >= stop for row in candidates):
        return None
    return ended


def spoken_refs(event):
    """The transcript segments behind an event. A saved review keeps them under `source`."""
    return event.get('evidence_ids') or (event.get('source') or {}).get('evidence_ids')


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
        identity = clinical_identity(category, name)
        key = category, identity.key
        name = identity.label
        observations = groups.setdefault(key, [])
        observations.append((event, name, value))
    for (category, key), observations in groups.items():
        assertions = [row for row in observations if row[2] is not None]
        candidates = assertions or observations
        date = max(instant(row[0]['effective_at']) for row in candidates)
        latest = [row for row in candidates if instant(row[0]['effective_at']) == date]
        # Ordered phrases in one transcript distinguish a later correction from simultaneous independent records.
        corrections = [row for row in latest if row[0].get('corrects_prior') and spoken_refs(row[0])]
        if corrections:
            correction = max(corrections, key=lambda row: row[0]['source_offset'])
            latest = [row for row in latest if (
                spoken_refs(row[0]) != spoken_refs(correction[0])
                or row[0].get('source_offset', 0) >= correction[0]['source_offset']
            )]
        if len({row[2] for row in latest}) == 1:
            latest = competing_claims(assertions, latest, start)
        if category == 'allergies':
            latest = prior_allergy_evidence(assertions, latest, start)
        values = {row[2] for row in latest}
        if category == 'allergies' and values <= {'documented', 'reported'}:
            status = 'reported' if 'reported' in values else 'documented'
        else:
            status = (next(iter(values)) or 'unknown') if len(values) == 1 else 'conflict'
        event, name, _ = latest[0]
        effective_at = event['effective_at']
        if category == 'medication' and status == 'unknown' and not assertions:
            ended = record_end(candidates, cutoff_time)
            if ended:
                latest = [ended]
                effective_at = ended[0]['stop']
                status = 'record_ended'
        row = {'name': name, 'identity': key, 'status': status, 'effective_at': effective_at,
               'historical': instant(effective_at) < start,
               'evidence_ids': [evidence_ref(item[0]) for item in latest]}
        # A spoken name outside the table may be a transcription error; the physician should check it.
        spoken = [item for item in observations if item[0].get('speaker') in ('doente', 'médico')]
        if spoken and not is_recognized(category, name):
            row['name_unrecognized'] = True
        code = clinical_identity(category, name).code
        if code:
            row['code'] = {'system': 'http://www.whocc.no/atc', 'code': code}
        if category == 'medication' and status in ('current', 'not_current', 'unknown'):
            previous = [item for item in assertions if item not in latest and item[2] != status
                        and item[2] in ('current', 'not_current')]
            if previous:
                old = max(previous, key=lambda item: instant(item[0]['effective_at']))
                row['context_evidence_ids'] = [evidence_ref(old[0])]
        if category == 'allergies' and status == 'unknown':
            prior = [item for item in assertions if item[2] in ('documented', 'reported')]
            if prior:
                old = max(prior, key=lambda item: instant(item[0]['effective_at']))
                row['context_evidence_ids'] = [evidence_ref(old[0])]
        result[category].append(row)
    return result


def tracking_changes(before, after, cutoff):
    changes = []
    for category in ('medication', 'allergies'):
        prior = {row.get('identity', row['name'].casefold()): row for row in before.get(category, [])}
        current = {row.get('identity', row['name'].casefold()): row for row in after[category]}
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

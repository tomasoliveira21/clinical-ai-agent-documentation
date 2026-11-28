"""Build a traceable development fixture from downloaded synthetic sources (stdlib)."""
import csv
import gzip
from datetime import datetime
import hashlib
import io
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / 'source-cache'
DATA = ROOT / 'data'
PATIENT = '3428c73d-cb8d-c081-e31c-bfee397eb4bb'
SOURCES = {
    'synthea.zip': ('https://synthetichealth.github.io/synthea-sample-data/downloads/latest/synthea_sample_data_csv_latest.zip', '990d52064037bbf83d10f13163da428964b56ae673b7f39bf549d78c1e7eda16'),
    'nhs-notes.csv': ('https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes/resolve/d7d81d80e9fbac31d0b12cf376c19107eeab4fa4/silver/synthetic_clinical_notes.csv', '2b33c63308c3dcdb6542d23b926acc570c235215eacc6975ac8b5879fca43299'),
}

def digest(b):
    return hashlib.sha256(b).hexdigest()


def save(name, value):
    (DATA / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def readable_note(event):
    """Authored explanation only: source descriptions and timestamps remain in text."""
    date = datetime.fromisoformat(event['effective_at'].replace('Z', '+00:00')).strftime('%d/%m/%Y')
    if event['kind'] == 'medication_record':
        name = 'ticagrelor' if event.get('ingredient') == 'ticagrelor' else 'um medicamento'
        return f"Há um registo de {name} de {date}. Este registo não confirma se o doente o toma hoje."
    if event['kind'] == 'allergy_record':
        return f"Há um registo de alergia de {date}. O ficheiro não indica se foi confirmada."
    return f"Há um registo de atendimento de {date}. A descrição original está nos detalhes."


def read_tables(archive):
    with zipfile.ZipFile(archive) as source:
        return {
            table: list(csv.DictReader(io.StringIO(source.read(table + '.csv').decode('utf-8-sig'))))
            for table in ('patients', 'encounters', 'medications', 'allergies')
        }


def source_event(table, line, row):
    """Preserve the source row identity and use its start as simulated availability."""
    start = row['START'] if 'T' in row['START'] else row['START'] + 'T00:00:00Z'
    stop = row.get('STOP', '')
    if stop and 'T' not in stop:
        stop += 'T00:00:00Z'
    provenance = {'dataset': 'Synthea', 'table': table + '.csv', 'csv_line': line,
                  'row_sha256': digest(json.dumps(row, sort_keys=True).encode()),
                  'snapshot_sha256': SOURCES['synthea.zip'][1], 'original_row': None}
    event = dict(patient_id=row['PATIENT'], encounter_id=row.get('ENCOUNTER', row.get('Id')),
                 event_id=f'SYN-{table}-{line}', revision=1, speaker='source',
                 effective_at=start, available_at=start, origin='synthea',
                 availability_basis='authored assumption: available at source start',
                 source=provenance, code=row['CODE'], description=row['DESCRIPTION'], stop=stop)
    if table == 'medications':
        return event | {'kind': 'medication_record', 'ingredient': 'ticagrelor' if row['CODE'] == '1116635' else None}
    if table == 'allergies':
        return event | {'kind': 'allergy_record', 'verification': 'not_supplied'}
    return event | {'kind': 'encounter'}


def synthetic_note(event):
    if event['kind'] == 'medication_record':
        text = f"Registo de medicação: {event['description']}. Início registado: {event['effective_at']}. A toma efetiva não foi confirmada."
    elif event['kind'] == 'allergy_record':
        text = f"Registo de alergia: {event['description']}. Data: {event['effective_at']}. O export não fornece estado de verificação."
    else:
        text = f"Episódio: {event['description']}. Data: {event['effective_at']}."
    return {'note_id': 'PT-' + event['event_id'], 'patient_id': event['patient_id'],
            'available_at': event['available_at'], 'evidence_ids': [event['event_id']],
            'text': text, 'plain_language': readable_note(event),
            'authoring': 'deterministic PT template',
            'clinical_review': 'pending', 'language_review': 'pending',
            'structured_fields_preserved': ['description', 'effective_at']}


def save_cohort():
    archive = CACHE / 'synthea.zip'
    if not archive.is_file():
        raise SystemExit('Coloque a amostra Synthea indicada no manifesto em source-cache/synthea.zip.')
    data = archive.read_bytes()
    if digest(data) != SOURCES['synthea.zip'][1]:
        raise ValueError('A amostra Synthea não corresponde ao manifesto.')
    tables = read_tables(io.BytesIO(data))
    patients = {patient['Id']: [] for patient in tables['patients']}
    if len(patients) != len(tables['patients']) or PATIENT not in patients:
        raise ValueError('A lista de utentes do Synthea é inválida.')
    encounters = {encounter['Id']: encounter['PATIENT'] for encounter in tables['encounters']}
    for table in ('medications', 'allergies'):
        for line, row in enumerate(tables[table], 2):
            patient_id = row['PATIENT']
            if patient_id not in patients or encounters.get(row['ENCOUNTER']) != patient_id:
                raise ValueError(f'Associação de utente inválida em {table}.csv, linha {line}.')
            patients[patient_id].append(source_event(table, line, row))
    payload = json.dumps(patients, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    (DATA / 'synthea-cohort.json.gz').write_bytes(gzip.compress(payload, mtime=0))
    print(f'Exportados {len(patients)} utentes e {sum(map(len, patients.values()))} registos de medicação/alergias.')



def main():
    import argparse
    import urllib.request
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--download', action='store_true', help='Fetch missing sources; require recorded hashes')
    parser.add_argument('--cohort', action='store_true', help='Build the beta roster from the pinned Synthea sample')
    args = parser.parse_args()
    if args.cohort:
        save_cohort()
        return
    CACHE.mkdir(exist_ok=True)
    DATA.mkdir(exist_ok=True)
    manifest = []
    for name, (url, sha) in SOURCES.items():
        path = CACHE / name
        if not path.exists() and args.download:
            with urllib.request.urlopen(url, timeout=60) as response:
                body = response.read()
            if digest(body) != sha:
                raise ValueError(f'Snapshot changed: {name}; refusing replacement')
            path.write_bytes(body)
        if not path.exists():
            raise SystemExit(f'Missing {path}. See README for acquisition.')
        if digest(path.read_bytes()) != sha:
            raise ValueError(f'Snapshot changed: {name}')
        manifest.append({'file': name, 'url': url, 'sha256': sha, 'retrieved_date': '2026-10-31'})
    tables = read_tables(CACHE / 'synthea.zip')
    p = next(p for p in tables['patients'] if p['Id'] == PATIENT)
    encounters = {e['Id'] for e in tables['encounters'] if e['PATIENT'] == PATIENT}
    history = []
    # No source facts are overwritten. Availability timestamps below are authored assumptions.
    for table in ('encounters', 'medications', 'allergies'):
        for line, row in enumerate(tables[table], 2):
            if row['PATIENT'] != PATIENT:
                continue
            if table != 'encounters' and row['ENCOUNTER'] not in encounters:
                raise ValueError('Invalid source encounter join')
            event = source_event(table, line, row)
            provenance = event['source'] | {'original_row': row}
            (CACHE / (event['event_id'] + '.json')).write_text(json.dumps(provenance, indent=2))
            history.append(event)
    # One newly authored PT note per selected source fact. No NHS patient facts are imported.
    notes = [synthetic_note(event) for event in history]
    nhs = list(csv.DictReader((CACHE / 'nhs-notes.csv').open(encoding='utf-8-sig')))
    style_ids = ['17bf845b-88f8-4604-8983-6e74453aada5', 'e5d9c0a4-299a-425e-abbc-27fabe9cb742']
    style = {'snapshot_sha256': SOURCES['nhs-notes.csv'][1], 'revision': 'd7d81d80e9fbac31d0b12cf376c19107eeab4fa4',
             'inspected_notes': [{'clinical_note_id': r['clinical_note_id'], 'note_subject': r['note_subject'],
                                  'text_sha256': digest(r['clean_note_text'].encode())}
                                 for r in nhs if r['clinical_note_id'] in style_ids],
             'adopted_organisation': ['date and time', 'documented history', 'current report', 'plan under discussion'],
             'adaptation': 'Original PT wording; organisation only, no text translation or clinical facts copied.'}
    save('source-manifest.json', {'sources': manifest, 'counts': {k: len(v) for k,v in tables.items()},
                                 'patient_selection': 'First source-order living adult with ticagrelor code 1116635',
                                 'patient_id': PATIENT, 'synthea_origin': 'US synthetic sample; PT adaptation is authored',
                                 'nhs_style': style})
    save('history.json', {'patient': {'id': PATIENT, 'birth_date': p['BIRTHDATE'], 'display': 'Doente sintético V01'}, 'events': history})
    save('notes-pt.json', notes)
    print(f'Prepared {len(history)} source events and {len(notes)} PT notes for one development patient.')

if __name__ == '__main__':
    main()

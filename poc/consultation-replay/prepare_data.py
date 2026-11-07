"""Build a traceable development fixture from downloaded synthetic sources (stdlib)."""
import csv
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
    'brilique.pdf': ('https://www.ema.europa.eu/pt/documents/product-information/brilique-epar-product-information_pt.pdf', '866e73f59dcb4a4f8fede6c24b7a22b00d9f1b1df52c7131740df71062d1ec33'),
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


def main():
    import argparse
    import urllib.request
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--download', action='store_true', help='Fetch missing sources; require recorded hashes')
    args = parser.parse_args()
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
    z = zipfile.ZipFile(CACHE / 'synthea.zip')
    tables = {n: list(csv.DictReader(io.StringIO(z.read(n + '.csv').decode('utf-8-sig'))))
              for n in ('patients', 'encounters', 'medications', 'allergies')}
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
            source_id = f'SYN-{table}-{line}'
            provenance = {'dataset': 'Synthea', 'table': table + '.csv', 'csv_line': line,
                          'row_sha256': digest(json.dumps(row, sort_keys=True).encode()),
                          'snapshot_sha256': SOURCES['synthea.zip'][1], 'original_row': row}
            (CACHE / (source_id + '.json')).write_text(json.dumps(provenance, indent=2))
            start = row['START'] if 'T' in row['START'] else row['START'] + 'T00:00:00Z'
            stop = row.get('STOP', '')
            if stop and 'T' not in stop:
                stop += 'T00:00:00Z'
            common = dict(patient_id=PATIENT, encounter_id=row.get('ENCOUNTER', row.get('Id')),
                          event_id=source_id, revision=1, speaker='source',
                          effective_at=start, available_at=start, origin='synthea',
                          availability_basis='authored assumption: available at source start',
                          source=provenance | {'original_row': None}, code=row['CODE'],
                          description=row['DESCRIPTION'], stop=stop)
            if table == 'medications':
                ingredient = 'ticagrelor' if row['CODE'] == '1116635' else None
                history.append(common | {'kind': 'medication_record', 'ingredient': ingredient})
            elif table == 'allergies':
                history.append(common | {'kind': 'allergy_record', 'verification': 'not_supplied'})
            else:
                history.append(common | {'kind': 'encounter'})
    # One newly authored PT note per selected source fact. No NHS patient facts are imported.
    notes = []
    for e in history:
        if e['kind'] == 'medication_record':
            text = f"Registo de medicação: {e['description']}. Início registado: {e['effective_at']}. A toma efetiva não foi confirmada."
        elif e['kind'] == 'allergy_record':
            text = f"Registo de alergia: {e['description']}. Data: {e['effective_at']}. O export não fornece estado de verificação."
        else:
            text = f"Episódio: {e['description']}. Data: {e['effective_at']}."
        notes.append({'note_id': 'PT-' + e['event_id'], 'patient_id': PATIENT,
                      'available_at': e['available_at'], 'evidence_ids': [e['event_id']],
                      'text': text, 'plain_language': readable_note(e),
                      'authoring': 'deterministic PT template',
                      'clinical_review': 'pending', 'language_review': 'pending',
                      'structured_fields_preserved': ['description', 'effective_at']})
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
    # Store metadata and a short original paraphrase, not the source publication.
    save('rules.json', [{'rule_id': 'R01', 'exposure': 'ticagrelor', 'proposed': 'claritromicina',
                         'category': 'contraindication', 'review': 'pending',
                         'source_id': 'PT07', 'title': 'Brilique — informação do medicamento em português',
                         'url': 'https://www.ema.europa.eu/pt/documents/product-information/brilique-epar-product-information_pt.pdf',
                         'sections': ['4.3', '4.5'], 'pages': [3, 6],
                         'sha256': SOURCES['brilique.pdf'][1],
                         'checked_date': '2026-10-31',
                         'summary_pt': 'A associação de ticagrelor com claritromicina é contraindicada no RCM.'}])
    print(f'Prepared {len(history)} source events and {len(notes)} PT notes for one development patient.')

if __name__ == '__main__':
    main()

"""Structural inspection of the supplied educational JSONL; no clinical adjudication."""
from collections import Counter
from hashlib import sha256
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
EXPECTED_SHA256 = 'd243a07f5de40439499f99dbb2c11497d873b58b4c77a59395dad801e6c457b4'
TYPES = {'id': str, 'modelo': str, 'especialidade': str, 'tema': str, 'resumo': str,
         'pistas': list, 'opcoes': dict, 'armadilha': str, 'conceitos': list,
         'confianca': str, 'nota_docente': str, 'custo_usd': (int, float)}


def inspect(path):
    raw = path.read_bytes()
    digest = sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError('Source hash differs from the received attachment; review as a new version')
    rows = []
    for line_number, line in enumerate(raw.decode('utf-8-sig').splitlines(), 1):
        if not line.strip():
            continue
        row = json.loads(line)
        if not isinstance(row, dict) or set(row) != set(TYPES):
            raise ValueError(f'Unexpected fields at line {line_number}')
        for field, expected in TYPES.items():
            if not isinstance(row[field], expected):
                raise ValueError(f'Unexpected {field} type at line {line_number}')
        if not math.isfinite(row['custo_usd']) or row['custo_usd'] < 0:
            raise ValueError(f'Invalid cost metadata at line {line_number}')
        if set(row['opcoes']) != set('ABCDE'):
            raise ValueError(f'Unexpected option keys at line {line_number}')
        for option in row['opcoes'].values():
            if not isinstance(option, dict) or set(option) != {'explicacao', 'seria_certa_se'}:
                raise ValueError(f'Unexpected option structure at line {line_number}')
            if not all(isinstance(x, str) for x in option.values()):
                raise ValueError(f'Non-text option at line {line_number}')
        rows.append(row)
    ids = Counter(row['id'] for row in rows)
    if any(count != 1 for count in ids.values()):
        raise ValueError('Duplicate source IDs')
    years = Counter()
    for row in rows:
        match = re.fullmatch(r'PNA(\d{4})-([AB])-(\d{3})', row['id'])
        if not match:
            raise ValueError('Unexpected source ID format: ' + row['id'])
        years[match.group(1)] += 1
    return {
        'source_file': path.name, 'source_sha256': digest, 'source_bytes': len(raw),
        'records': len(rows), 'unique_ids': len(ids), 'duplicate_ids': 0, 'json_errors': 0,
        'schema_errors': 0, 'fields': list(TYPES), 'specialties': dict(sorted(Counter(r['especialidade'] for r in rows).items())),
        'specialty_count': len(set(r['especialidade'] for r in rows)),
        'id_years': dict(sorted(years.items())),
        'model_metadata': dict(Counter(r['modelo'] for r in rows)),
        'confidence_metadata': dict(Counter(r['confianca'] for r in rows)),
        'nonempty_teacher_note_fields': sum(bool(r['nota_docente'].strip()) for r in rows),
        'option_entries': sum(len(r['opcoes']) for r in rows),
        'list_element_types': {field: dict(Counter(type(x).__name__ for r in rows for x in r[field])) for field in ('pistas', 'conceitos')},
        'explicit_original_question_field': False, 'explicit_official_answer_field': False,
        'clinical_content_validated_by_this_script': False,
        'raw_data_modified_by_this_script': False,
    }


if __name__ == '__main__':
    report = inspect(ROOT / 'explicacoes.jsonl')
    (ROOT / 'dataset-profile.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(f"{report['records']} records; {report['unique_ids']} unique IDs; {report['specialty_count']} specialties; structural checks passed")

"""Optional offline QA: official FHIR R4 JSON Schema plus local integrity checks.
Install requirements-validation.txt in an isolated environment; the PoC itself uses stdlib.
"""
import argparse
import json
from pathlib import Path
import zipfile
from fhir_export import check_document


def main():
    from jsonschema import Draft6Validator
    root=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schema-zip',type=Path,default=root/'source-cache/fhir-r4-schema.zip')
    parser.add_argument('files',nargs='*',type=Path)
    args=parser.parse_args()
    with zipfile.ZipFile(args.schema_zip) as z:schema=json.loads(z.read('fhir.schema.json'))
    validator=Draft6Validator(schema)
    paths=args.files or sorted((root/'results/fhir-r4').glob('*.json'))
    if not paths:raise SystemExit('No exports selected')
    failures=0
    for path in paths:
        bundle=json.loads(path.read_text());errors=list(validator.iter_errors(bundle))
        for error in errors:print(path.name,list(error.path),error.message)
        check_document(bundle)
        failures+=len(errors)
        print(f'{path.name}: {len(errors)} schema errors; local integrity checks passed')
    if failures:raise SystemExit(1)

if __name__=='__main__':main()

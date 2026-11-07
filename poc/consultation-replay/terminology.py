"""Small, source-checked SNOMED CT subset. PT labels are authored, not a national language refset."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SYSTEM='http://snomed.info/sct'
CATALOG=json.loads((ROOT/'data/snomed-subset.json').read_text())
BY_ID={x['code']:x for x in CATALOG['concepts']}


def display_finding(fact):
    concept=BY_ID.get(fact.get('concept_id'))
    if not concept:return fact.get('clinical_text') or fact['quote']
    prefix={'present':'','absent':'Nega ','uncertain':'Por esclarecer: ', 'past':'História de ',
            'future':'Hipótese futura: ','family':'Antecedente familiar de '}[fact['assertion']]
    return prefix+concept['label_pt']+' [SNOMED CT '+concept['code']+'] · Fonte: «'+fact['quote']+'»'


def checked_finding(fact):
    concept=BY_ID[fact['concept_id']]
    return {**fact,'coding':{'system':SYSTEM,'code':concept['code'],'display':concept['display_en']},
            'label_pt':concept['label_pt'],'terminology_source':CATALOG['source_url'],
            'terminology_scope':CATALOG['scope']}

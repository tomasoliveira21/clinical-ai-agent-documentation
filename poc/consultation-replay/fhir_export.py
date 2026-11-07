"""FHIR R4 document export bound to an explicitly approved, immutable PoC snapshot."""
from base64 import b64encode, b64decode
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
from html import escape
import json
from secrets import token_urlsafe
from uuid import uuid4, uuid5, NAMESPACE_URL
from xml.etree import ElementTree
from engine import instant

DISCLAIMER = 'Demonstração com dados sintéticos. Aprovação simulada; não é validação clínica, prescrição ou assinatura profissional.'
EXPOSURE = {'current': 'O doente disse que toma ticagrelor', 'not_current': 'O doente disse que já não toma ticagrelor',
            'unknown': 'Não sabemos se ainda toma ticagrelor', 'conflict': 'Existem informações contraditórias sobre o que o doente toma'}
MEDICATION_STATUS = {'current': 'active', 'not_current': 'not-taken'}


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')


def narrative(text):
    return {'status': 'generated', 'div': '<div xmlns="http://www.w3.org/1999/xhtml"><p>' + escape(text).replace('\n', '<br/>') + '</p></div>'}


def display_time(value):
    return instant(value).astimezone(timezone.utc).strftime('%d/%m/%Y às %H:%M:%S (UTC)')


def exposure_summary(state):
    refs = set(state['exposure']['evidence_ids'])
    source = next((e for e in state['evidence'] if f"{e['event_id']}@{e['revision']}" in refs), None)
    if source and source['origin'] == 'authored_pt_scenario' and state['exposure']['value'] == 'current':
        date = instant(source['effective_at']).astimezone(timezone.utc).strftime('%d/%m/%Y')
        return f"Na nota de {date}, o doente disse que tomava ticagrelor; a toma de hoje não foi novamente confirmada"
    return EXPOSURE[state['exposure']['value']]


def review_content(replay):
    state = deepcopy(replay.state)
    if state.get('mode')=='audio' and not state.get('audio_finished'):
        raise ValueError('Prepare o relatório da consulta por áudio antes de rever e aprovar.')
    if replay.index != len(replay.case['segments']) or not state.get('cutoff') or state.get('status') == 'updating':
        raise ValueError('Termine todas as frases antes de rever e aprovar a consulta.')
    plans = [e for e in state['evidence'] if e.get('kind') == 'proposal']
    plan = max(plans, key=lambda e: (instant(e['available_at']),e.get('source_offset',0),e['value']=='withdrawn'), default=None)
    plan_text = ('O médico está a pensar receitar claritromicina. Ainda não passou uma receita.' if plan and plan['value'] == 'proposed'
                 else 'O médico não vai receitar claritromicina neste guião. Não foi escolhido outro medicamento.' if plan
                 else 'O médico ainda não falou em receitar um novo medicamento.')
    assessment = ('A combinação ticagrelor + claritromicina precisa de ser revista pelo médico (regra R01).' if state['label'] == 'trigger'
                  else 'Falta esclarecer informação para avaliar esta combinação (regra R01).' if state['label'] == 'indeterminate'
                  else 'Não há alerta desta combinação com a informação recebida. Isso não confirma que o tratamento seja seguro em geral.')
    sections = [
        {'title': 'Contexto', 'text': f"{state['title']}. Última frase recebida em {display_time(state['cutoff'])}."},
        {'title': 'Medicação relatada', 'text': exposure_summary(state) + '. Não comprova a toma; não foram confirmadas as quantidades nem os horários.'},
        {'title': 'Plano em discussão', 'text': plan_text},
        {'title': 'Avaliação delimitada', 'text': assessment + ' Regra e casos por validar clinicamente.'},
        {'title': 'Alergias', 'text': 'Este exemplo não verifica alergias. Não se pode concluir que o doente não tem alergias.'},
    ]
    if state.get('mode')=='audio':
        sections.extend({k:v for k,v in item.items() if k in ('title','text')} for item in state.get('clinical_report',[]))
        sections.append({'title':'Terminologia e limites','text':'Subconjunto SNOMED CT verificado de cinco conceitos; rótulos PT de autoria. Texto clínico gerado para revisão, sem validação clínica automática.'})
    else:
        clinical_titles = {'consultation_reason': 'Motivo da consulta', 'clinical_assessment': 'Avaliação registada pelo médico',
                           'care_plan': 'Plano final do médico', 'follow_up': 'Próxima avaliação',
                           'safety_net': 'Quando procurar ajuda mais cedo', 'patient_acknowledgement': 'Confirmação do doente'}
        for event in state['evidence']:
            if event.get('kind') in clinical_titles:
                sections.append({'title': clinical_titles[event['kind']], 'text': event['text']})
    default_note = '\n'.join(s['title'] + ': ' + s['text'] for s in sections if s['title'] not in ('Contexto', 'Alergias'))
    snapshot = {'patient_id': replay.case['patient_id'], 'encounter_id': replay.case['encounter_id'],
                'start_at': replay.case['start_at'], 'state': state, 'rules': deepcopy(replay.rules)}
    return snapshot, sections, default_note


def build_document(snapshot, note, approval_id, recorded, source_sha):
    state = snapshot['state']
    entries = []
    def add(name, resource):
        rid = str(uuid5(NAMESPACE_URL, approval_id + ':' + name))
        resource = {'resourceType': resource['resourceType'], 'id': rid, **resource}
        resource['meta'] = {'tag': [{'system': 'urn:clinical-poc:tags', 'code': 'synthetic', 'display': 'Synthetic research data'}]}
        # Binary has Resource base; meta is valid, narrative is not.
        url = 'urn:uuid:' + rid
        entries.append({'fullUrl': url, 'resource': resource})
        return {'reference': url}
    composition = {'resourceType': 'Composition', 'status': 'final',
                   'type': {'text': 'Relatório de consulta sintética com revisão simulada'},
                   'date': recorded, 'title': 'Consulta sintética — versão revista e aprovada em simulação',
                   'text': narrative(DISCLAIMER + '\n' + note)}
    comp_ref = add('composition', composition)
    # add() copies the object; keep the actual resource when wiring subsequent references.
    composition = entries[0]['resource']
    patient = add('patient', {'resourceType': 'Patient',
                             'identifier': [{'system': 'urn:clinical-poc:synthea-patient', 'value': snapshot['patient_id']}],
                             'name': [{'use': 'anonymous', 'text': 'Doente sintético V01'}],
                             'text': narrative('Doente inteiramente sintético V01; identificador de origem Synthea.')})
    reviewer = add('reviewer', {'resourceType': 'Practitioner',
                               'name': [{'text': 'Revisor fictício da demonstração'}],
                               'text': narrative('Identidade fictícia para aprovação simulada, sem autenticação ou credenciais profissionais.')})
    encounter = add('encounter', {'resourceType': 'Encounter', 'status': 'finished',
                                 'class': {'system': 'http://terminology.hl7.org/CodeSystem/v3-ActCode', 'code': 'AMB'},
                                 'identifier': [{'system': 'urn:clinical-poc:encounter', 'value': snapshot['encounter_id']}],
                                 'subject': patient, 'period': {'start': snapshot['start_at'], 'end': state['cutoff']},
                                 'text': narrative('Consulta sintética por áudio/texto; captura local e revisão simulada.' if state.get('mode')=='audio' else 'Consulta textual simulada; tempos clínicos do guião, não tempos de desempenho.')})
    exposure = state['exposure']['value']
    medication = {'resourceType': 'MedicationStatement',
                  'status': MEDICATION_STATUS.get(exposure, 'unknown'),
                  'medicationCodeableConcept': {'text': 'ticagrelor'}, 'subject': patient, 'context': encounter,
                  
                  'note': [{'text': exposure_summary(state) + '. Informação documentada, sem comprovar a toma. Fontes: ' + ', '.join(state['exposure']['evidence_ids'])}],
                  'text': narrative(exposure_summary(state) + '. Não foram confirmadas as quantidades nem os horários. Não foi emitida uma receita.')}
    reports = [e for e in state['evidence'] if f"{e['event_id']}@{e['revision']}" in state['exposure']['evidence_ids']]
    if reports:
        medication['effectiveDateTime'] = max(reports, key=lambda e: instant(e['effective_at']))['effective_at']
        medication['dateAsserted'] = max(reports, key=lambda e: instant(e['available_at']))['available_at']
    if any(e.startswith('L') for e in state['exposure']['evidence_ids']):
        medication['informationSource'] = patient
    med_ref = add('medication', medication)
    from terminology import BY_ID
    finding_refs=[]
    for n,finding in enumerate(state.get('clinical_findings',[])):
        # Negation is represented as an explicit result, never as a positive diagnosis.
        if finding['assertion'] not in ('present','absent','uncertain'):continue
        code=finding.get('coding',{}).get('code')
        if code not in BY_ID:raise ValueError('Conceito SNOMED não verificado.')
        observation={'resourceType':'Observation','status':'final','subject':patient,'encounter':encounter,
                     'code':{'coding':[finding['coding']],'text':finding['label_pt']},
                     'effectiveDateTime':finding['available_at'],
                     'note':[{'text':'Fonte: '+', '.join(finding['evidence_ids'])+'. '+finding['quote']+' | '+finding['speaker']}]}
        if finding['assertion']=='uncertain':observation['dataAbsentReason']={'text':'Incerteza explicitamente documentada'}
        else:observation['valueBoolean']=finding['assertion']=='present'
        finding_refs.append(add('finding-'+str(n),observation))
    payload = canonical(snapshot | {'review_note': note, 'approval': {'id': approval_id, 'recorded': recorded,
                          'simulated': True, 'source_sha256': source_sha}})
    source = add('snapshot', {'resourceType': 'Binary', 'contentType': 'application/json', 'data': b64encode(payload).decode()})
    _, sections, _ = _sections_from_snapshot(snapshot)
    composition.update({'subject': patient, 'encounter': encounter, 'author': [reviewer],
                        'identifier': {'system': 'urn:clinical-poc:approved-composition', 'value': approval_id},
                        'attester': [{'mode': 'personal', 'time': recorded, 'party': reviewer}],
                        'section': [{'title': 'Nota final revista em simulação', 'text': narrative(note)},
                                    *[{'title': s['title'], 'text': narrative(s['text']),
                                       **({'entry': [med_ref]} if s['title'] == 'Medicação relatada' else {})} for s in sections],
                                    *([{'title':'Conceitos clínicos SNOMED CT','text':narrative('Conceitos com contexto explícito e fontes no snapshot aprovado; não são diagnósticos inferidos.'),'entry':finding_refs}] if finding_refs else []),
                                    {'title': 'Snapshot aprovado e proveniência', 'text': narrative(DISCLAIMER + '\nSHA-256 do estado revisto: ' + source_sha), 'entry': [source]}]})
    add('provenance', {'resourceType': 'Provenance', 'target': [comp_ref, med_ref, encounter], 'recorded': recorded,
                       'activity': {'text': 'Revisão e aprovação simuladas de um snapshot de investigação'},
                       'agent': [{'who': reviewer}], 'entity': [{'role': 'source', 'what': source}],
                       'text': narrative(DISCLAIMER + '\nA origem de cada evento, as revisões e as fontes estão no snapshot incluído.')})
    return {'resourceType': 'Bundle', 'id': approval_id, 'type': 'document',
            'identifier': {'system': 'urn:clinical-poc:fhir-document', 'value': approval_id},
            'timestamp': recorded, 'entry': entries}


def _sections_from_snapshot(snapshot):
    # Reuse the same review text builder without reading mutable files or replay state.
    class View:
        pass
    view = View()
    view.state = deepcopy(snapshot['state'])
    view.case = {k: snapshot[k] for k in ('patient_id', 'encounter_id', 'start_at')}
    view.case['segments'] = [None] * view.state['total']
    view.index = view.state['total']
    view.rules = deepcopy(snapshot['rules'])
    return review_content(view)


def check_document(bundle):
    """Bounded runtime checks; not full FHIR/terminology/profile validation."""
    if bundle.get('resourceType') != 'Bundle' or bundle.get('type') != 'document':
        raise ValueError('Expected a FHIR document Bundle')
    entries = bundle.get('entry', [])
    if not entries or entries[0]['resource'].get('resourceType') != 'Composition':
        raise ValueError('Composition must be the first entry')
    urls = [e['fullUrl'] for e in entries]
    if len(set(urls)) != len(urls):
        raise ValueError('Duplicate fullUrl')
    def walk(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key == 'reference' and item not in urls:
                    raise ValueError('Unresolved document reference: ' + item)
                if key == 'div':
                    root = ElementTree.fromstring(item)
                    if root.tag != '{http://www.w3.org/1999/xhtml}div':
                        raise ValueError('Narrative must use XHTML')
                walk(item)
        elif isinstance(value, list):
            for item in value: walk(item)
    walk(bundle)
    resources = [e['resource'] for e in entries]
    if any(r['resourceType'] in ('MedicationRequest', 'AllergyIntolerance') for r in resources):
        raise ValueError('This PoC cannot emit prescriptions or allergy assertions')
    sources = [r for r in resources if r['resourceType'] == 'Binary']
    if len(sources) != 1:
        raise ValueError('One approved snapshot is required')
    approved = json.loads(b64decode(sources[0]['data'], validate=True))
    expected_sha = approved['approval']['source_sha256']
    snapshot = {k: v for k,v in approved.items() if k not in ('approval', 'review_note')}
    if sha256(canonical(snapshot)).hexdigest() != expected_sha:
        raise ValueError('Snapshot integrity mismatch')
    if entries[0]['resource']['section'][0]['text'] != narrative(approved['review_note']):
        raise ValueError('Approved note mismatch')
    medications = [r for r in resources if r['resourceType'] == 'MedicationStatement']
    if len(medications) != 1:
        raise ValueError('One MedicationStatement is required')
    expected_status = MEDICATION_STATUS.get(snapshot['state']['exposure']['value'], 'unknown')
    if medications[0].get('status') != expected_status:
        raise ValueError('MedicationStatement status does not match approved snapshot')
    from terminology import BY_ID, SYSTEM
    findings=[f for f in snapshot['state'].get('clinical_findings',[]) if f['assertion'] in ('present','absent','uncertain')]
    observations=[r for r in resources if r['resourceType']=='Observation']
    if len(findings)!=len(observations):raise ValueError('Clinical finding count does not match approved snapshot')
    for finding,observation in zip(findings,observations):
        code=finding['concept_id'];coding=observation.get('code',{}).get('coding',[])
        if code not in BY_ID or coding!=[{'system':SYSTEM,'code':code,'display':BY_ID[code]['display_en']}]:
            raise ValueError('SNOMED coding does not match approved snapshot')
        if finding['assertion']=='uncertain':
            if 'valueBoolean' in observation or 'dataAbsentReason' not in observation:raise ValueError('Uncertain finding must not become present or absent')
        elif observation.get('valueBoolean') is not (finding['assertion']=='present') or 'dataAbsentReason' in observation:
            raise ValueError('Clinical finding negation does not match approved snapshot')
    return {'reference_integrity': True, 'snapshot_integrity': True, 'approved_note_match': True,
            'validation_scope': 'bounded local checks; official schema validation is a separate QA step'}


class Review:
    def __init__(self, replay):
        self.replay = replay
        self.nonce = token_urlsafe(24)
        self.approved = None

    def preview(self):
        snapshot, sections, note = review_content(self.replay)
        source_sha = sha256(canonical(snapshot)).hexdigest()
        token = sha256((self.nonce + source_sha).encode()).hexdigest()
        return {'review_token': token, 'source_sha256': source_sha, 'sections': sections,
                'default_note': note, 'simulated': True, 'notice': DISCLAIMER}, snapshot

    def approve(self, token, note, confirmed):
        preview, snapshot = self.preview()
        if token != preview['review_token']:
            raise ValueError('A versão mudou. Abra a revisão novamente.')
        if confirmed is not True:
            raise ValueError('Confirme a revisão simulada antes de aprovar.')
        if not isinstance(note, str) or len(note) > 4000:
            raise ValueError('O comentário deve ter até 4000 caracteres.')
        if any(ord(c) < 32 and c not in '\t\r\n' for c in note):
            raise ValueError('A nota contém caracteres de controlo inválidos.')
        approval_id, recorded = str(uuid4()), now()
        comment = note.strip()
        note = preview['default_note'] + ('\nComentário complementar do revisor: ' + comment if comment else '')
        bundle = build_document(snapshot, note, approval_id, recorded, preview['source_sha256'])
        checks = check_document(bundle)
        content = json.dumps(bundle, ensure_ascii=False, indent=2).encode() + b'\n'
        self.approved = {'approval_id': approval_id, 'approved_at': recorded,
                         'source_token': token, 'note': note, 'comment': comment, 'content': content,
                         'document_sha256': sha256(content).hexdigest(), 'checks': checks}
        return {k:v for k,v in self.approved.items() if k not in ('content', 'source_token')}

    def export(self, approval_id):
        if self.approved is None or self.approved['approval_id'] != approval_id:
            raise ValueError('É necessária uma aprovação válida desta versão antes de exportar.')
        preview, _ = self.preview()
        if preview['review_token'] != self.approved['source_token']:
            raise ValueError('A consulta mudou. Reveja e aprove a nova versão.')
        return self.approved['content']

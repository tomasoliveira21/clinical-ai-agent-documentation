"""Audio consultation state, independent of replay scripts and model reference answers."""
import asyncio
from copy import deepcopy
from datetime import datetime,timezone
from hashlib import sha256
import json
import threading
from engine import Replay,history_agent,exposure_at,instant
from fhir_export import Review
from local_models import clinical_filter,transcribe,validate_filter,provenance
from terminology import checked_finding,display_finding
from audio_limits import MAX_SEGMENTS,MAX_TRANSCRIPT_CHARS


def now():return datetime.now(timezone.utc).isoformat(timespec='microseconds').replace('+00:00','Z')


class AudioConsultation:
    def __init__(self):
        base=Replay('complete-consultation')
        self.case={**base.case,'segments':[],'start_at':now(),'encounter_id':'AUDIO-'+now()}
        self.case['title']='Consulta por áudio — doente sintético V01'
        self.history=base.history;self.notes=base.notes;self.rules=base.rules
        self.segments=[];self.uploads={};self.version=0;self.analyzed_version=-1;self.result=None
        self.index=0;self.review=Review(self);self.lock=threading.Lock()
        self.state={'scenario':'audio','title':self.case['title'],'step':0,'total':0,'status':'updating','mode':'audio',
                    'dialogue':[],'evidence':[],'notes':[],'alerts':[],'transitions':[],'audit':[],
                    'exposure':{'value':'unknown','evidence_ids':[]},'label':'indeterminate','audio_finished':False}

    def invalidate(self):
        self.version+=1;self.review.approved=None;self.state['audio_finished']=False
        self.state['status']='updating';self.state['clinical_report']=[];self.result=None

    def add_audio(self,blob,speaker,chunk_id):
        if speaker not in ('médico','doente','por identificar'):raise ValueError('Interveniente inválido.')
        if not isinstance(chunk_id,str) or not 1<=len(chunk_id)<=100:raise ValueError('Identificador do bloco inválido.')
        digest=sha256(blob).hexdigest()
        if chunk_id in self.uploads:
            if self.uploads[chunk_id]['sha256']!=digest:raise ValueError('Bloco repetido com conteúdo diferente.')
            return self.view()
        if len(self.segments)>=MAX_SEGMENTS:raise ValueError('Limite de segmentos desta demonstração atingido.')
        result=transcribe(blob)
        if len(self.segments)+len(result['segments'])>MAX_SEGMENTS:raise ValueError('Demasiados segmentos; divida a gravação em consultas separadas.')
        for s in result['segments']:
            self.append_segment(s['text'],speaker,{'sha256':digest,'chunk_id':chunk_id,'start':s['start'],'end':s['end']})
        self.uploads[chunk_id]={'sha256':digest,'duration_seconds':result['duration_seconds'],'elapsed_ms':result['elapsed_ms']}
        return self.view()

    def append_segment(self,text,speaker,source):
        self.segments.append({'id':'A'+str(len(self.segments)+1),'text':text,'original_text':text,'speaker':speaker,
                              'revision':1,'available_at':now(),'source':source})
        self.invalidate()

    def add_text(self,segments):
        if self.segments:raise ValueError('Comece uma nova consulta antes de carregar um exemplo.')
        if not isinstance(segments,list) or not 1<=len(segments)<=40:raise ValueError('Número de segmentos inválido.')
        for s in segments:
            if not isinstance(s,dict) or s.get('speaker') not in ('médico','doente','por identificar') or not isinstance(s.get('text'),str) or not 0<len(s['text'])<=3000:raise ValueError('Segmento inválido.')
        for s in segments:self.append_segment(s['text'],s['speaker'],{'kind':'authored_text_test'})
        return self.view()

    def edit(self,segments):
        if not isinstance(segments,list) or len(segments)!=len(self.segments):raise ValueError('Mantenha os segmentos da transcrição.')
        for old,new in zip(self.segments,segments):
            if new.get('id')!=old['id'] or new.get('speaker') not in ('médico','doente','por identificar') or not isinstance(new.get('text'),str) or not 0<len(new['text'].strip())<=3000:raise ValueError('Revisão de segmento inválida.')
        changed=False
        for old,new in zip(self.segments,segments):
            if (old['text'],old['speaker'])!=(new['text'].strip(),new['speaker']):
                old.setdefault('previous_revisions',[]).append({'text':old['text'],'speaker':old['speaker'],'revision':old['revision']})
                old.update(text=new['text'].strip(),speaker=new['speaker'],revision=old['revision']+1);changed=True
        if changed:self.invalidate()
        return self.view()

    def analyze(self):
        if not self.segments:raise ValueError('Grave, carregue áudio ou use o exemplo de teste primeiro.')
        if sum(len(s['text']) for s in self.segments)>MAX_TRANSCRIPT_CHARS:raise ValueError('A transcrição é demasiado longa para este modelo da PoC; teste uma consulta mais curta.')
        result=clinical_filter([{'id':s['id'],'text':s['text'],'speaker':s['speaker']} for s in self.segments])
        self.result=result;self.analyzed_version=self.version
        self._build_state();return self.view()

    def split(self,segment_id,position):
        if len(self.segments)>=MAX_SEGMENTS:raise ValueError('Limite de segmentos atingido.')
        index=next((i for i,s in enumerate(self.segments) if s['id']==segment_id),None)
        if index is None:raise ValueError('Segmento não encontrado.')
        old=self.segments[index]
        if type(position) is not int or not 0<position<len(old['text']):raise ValueError('Coloque o cursor entre as duas falas, dentro do texto.')
        parts=[old['text'][:position].strip(),old['text'][position:].strip()]
        if not all(parts):raise ValueError('A separação deve produzir duas falas com texto.')
        children=[]
        for n,text in enumerate(parts,1):
            child=deepcopy(old)
            child.update(id=old['id']+'.'+str(n),text=text,speaker='por identificar',revision=1,
                         previous_revisions=old.get('previous_revisions',[])+[deepcopy(old)])
            child['source']={**old['source'],'parent_segment_id':old['id'],'manual_split_at':position,
                             'character_offset':old['source'].get('character_offset',0)+(position if n==2 else 0)}
            children.append(child)
        self.segments[index:index+1]=children;self.invalidate();return self.view()

    def revise_facts(self,facts):
        if self.analyzed_version!=self.version or not self.result:raise ValueError('Analise primeiro a transcrição atual.')
        revised=validate_filter({'clinical':facts,'irrelevant':self.result['irrelevant']},self.segments)
        if revised['rejected']:raise ValueError('Correção sem suporte verificável: '+revised['rejected'][0])
        previous=deepcopy(self.result)
        self.result={**revised,'model':previous['model'],'elapsed_ms':previous['elapsed_ms'],'manual_review_simulated':True,
                     'previous_extraction':previous.get('clinical',[])}
        self.version+=1;self.analyzed_version=self.version;self._build_state();return self.view()

    def _build_state(self):
        result=self.result;by_id={s['id']:s for s in self.segments};cutoff=now()
        history=asyncio.run(history_agent(self.history,self.notes,self.case['patient_id'],cutoff))
        transcript=[{'patient_id':self.case['patient_id'],'encounter_id':self.case['encounter_id'],'event_id':s['id'],
                     'revision':s['revision'],'speaker':s['speaker'],'effective_at':s['available_at'],'available_at':s['available_at'],
                     'text':s['text'],'original_text':s['original_text'],'kind':'transcript','origin':'audio_transcript','source':s['source']}
                    for s in self.segments]
        medical=[];findings=[];report={};pending_roles=set()
        for n,fact in enumerate(result['clinical'],1):
            source=by_id[fact['segment_id']];ref=source['id']+'@'+str(source['revision'])
            if source['speaker']=='por identificar':pending_roles.add(source['id'])
            fact={**fact,'evidence_ids':[ref],'available_at':source['available_at'],'speaker':source['speaker']}
            report.setdefault(fact['section'],[]).append({'text':display_finding(fact),'quote':fact['quote'],'segment_id':source['id'],'speaker':source['speaker']})
            if fact.get('concept_id'):findings.append(checked_finding(fact))
            if fact.get('medication') and source['speaker']!='por identificar':
                value=fact['medication_state']
                if fact['medication']=='ticagrelor' and value in ('current','not_current','unknown'):kind='exposure'
                elif fact['medication']=='claritromicina' and value in ('proposed','withdrawn') and source['speaker']=='médico':kind='proposal'
                else:continue
                medical.append({'patient_id':self.case['patient_id'],'encounter_id':self.case['encounter_id'],'event_id':'M'+str(n),
                     'revision':1,'speaker':source['speaker'],'effective_at':source['available_at'],'available_at':source['available_at'],
                     'origin':'audio_model_extraction','kind':kind,'value':value,'ingredient':fact['medication'],'text':fact['quote'],
                     'evidence_ids':[ref],'source_offset':source['source'].get('character_offset',0)+source['text'].rfind(fact['quote'])})
        evidence=history['events']+transcript+medical
        # Incomplete extraction or unidentified speakers cannot confirm exposure or a proposal.
        exposure=exposure_at(history['events']+medical,cutoff)
        plans=[e for e in medical if e['kind']=='proposal']
        plan=max(plans,key=lambda e:(instant(e['available_at']),e['source_offset'],e['value']=='withdrawn'),default=None)
        label='indeterminate';alerts=[]
        if not pending_roles and not result['rejected'] and plan:
            if plan['value']=='withdrawn':label='non-trigger'
            elif exposure['value']=='current':label='trigger'
            elif exposure['value']=='not_current':label='non-trigger'
        if label=='trigger':
            alerts=[{'rule_id':'R01','message':'A informação disponível relaciona ticagrelor com uma proposta de claritromicina. Rever a combinação e a toma atual.',
                     'evidence_ids':exposure['evidence_ids']+[plan['event_id']+'@1'],'source':self.rules[0],'clinical_review':'pending'}]
        titles={'motivo':'Motivo da consulta','sintomas':'Sintomas e achados','antecedentes':'Antecedentes','medicacao':'Medicação referida',
                'alergias':'Informação sobre alergias','avaliacao':'Avaliação dita pelo médico','plano':'Plano dito pelo médico',
                'seguimento':'Acompanhamento','outro_clinico':'Outra informação clínica'}
        sections=[{'title':titles[k],'text':'\n'.join(dict.fromkeys(f['text'] for f in v)),'sources':v} for k,v in report.items()]
        self.index=len(self.segments);self.case['segments']=deepcopy(self.segments)
        self.state.update(step=self.index,total=self.index,status='updated',cutoff=cutoff,label=label,exposure=exposure,
                          evidence=evidence,notes=history['notes'],dialogue=transcript,alerts=alerts,clinical_findings=findings,
                          clinical_report=sections,clinical_filter=deepcopy(result),pending_roles=sorted(pending_roles),
                          mode='audio',audio_finished=False,model_metadata={'filter':result['model'],'inference_ms':result['elapsed_ms'],'models':provenance()},
                          audio_uploads=deepcopy(self.uploads),audit=[{'action':'local_model_analysis','version':self.version,'at':cutoff,'rejected':result['rejected']}])
        self.review.approved=None

    def finish(self):
        if self.analyzed_version!=self.version or not self.result:raise ValueError('Analise a versão atual antes de preparar o relatório.')
        if self.state.get('pending_roles'):raise ValueError('Identifique o interveniente dos segmentos clínicos antes de rever o relatório.')
        if self.result['rejected']:raise ValueError('Há extrações não verificadas. Reveja a transcrição e volte a analisar.')
        self.state['audio_finished']=True
        return self.review.preview()[0]

    def view(self):
        return {'version':self.version,'analyzed_version':self.analyzed_version,'segments':deepcopy(self.segments),
                'uploads':deepcopy(self.uploads),'analysis':deepcopy(self.state) if self.analyzed_version==self.version else None,
                'needs_analysis':self.analyzed_version!=self.version}

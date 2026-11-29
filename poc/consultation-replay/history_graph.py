"""As-of retrieval over a small RDF graph, with an optional OWL RL comparison."""
from pathlib import Path
from urllib.parse import quote

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, RDFS, XSD

from clinical_identity import atc_levels, clinical_identity
from tracking import evidence_ref, tracked_item

RECORD = Namespace('urn:clinical-spike:')
EVENT_TYPES = {
    'exposure': RECORD.TakingReport,
    'prescription': RECORD.Prescription,
    'medication_record': RECORD.MedicationRecord,
    'allergy_record': RECORD.AllergyRecord,
    'allergy_report': RECORD.AllergyReport,
    'consultation_note': RECORD.ConsultationNote,
}
QUERY = """
PREFIX reg: <urn:clinical-spike:>
SELECT ?id WHERE {
    ?record a ?type ;
        reg:patient ?patient ;
        reg:effectiveAt ?effective ;
        reg:availableAt ?available ;
        reg:sourceId ?id .
    VALUES ?type { __TYPES__ }
    FILTER (?effective <= ?cutoff && ?available <= ?cutoff)
}
"""


def source_uri(category, identifier):
    return URIRef(f'{RECORD}{category}/{quote(identifier, safe="")}')


def add_substance(graph, subject, identity):
    """Link a record to its substance and to the ATC classes that contain it."""
    substance = source_uri('substance', identity.key)
    classes = [source_uri('atc', code) for code in atc_levels(identity.code)]
    graph.add((subject, RECORD.substance, substance))
    graph.add((substance, RDF.type, classes[-1]))
    for parent, child in zip(classes, classes[1:]):
        graph.add((child, RDFS.subClassOf, parent))


def build_graph(events, notes):
    graph = Graph()
    notes_by_event = {}
    for note in notes:
        resource = source_uri('note', note['note_id'])
        graph.add((resource, RDF.type, RECORD.SourceNote))
        graph.add((resource, RECORD.patient, Literal(note['patient_id'])))
        graph.add((resource, RECORD.availableAt, Literal(note['available_at'], datatype=XSD.dateTime)))
        graph.add((resource, RECORD.sourceId, Literal(note['note_id'])))
        for event_id in note['evidence_ids']:
            notes_by_event.setdefault((note['patient_id'], event_id), []).append(resource)
    for event in events:
        record_type = EVENT_TYPES.get(event['kind'])
        if not record_type:
            continue
        record = source_uri('event', evidence_ref(event))
        graph.add((record, RDF.type, record_type))
        graph.add((record, RECORD.patient, Literal(event['patient_id'])))
        graph.add((record, RECORD.effectiveAt, Literal(event['effective_at'], datatype=XSD.dateTime)))
        graph.add((record, RECORD.availableAt, Literal(event['available_at'], datatype=XSD.dateTime)))
        graph.add((record, RECORD.sourceId, Literal(evidence_ref(event))))
        category, name, status = tracked_item(event)
        if status:
            graph.add((record, RECORD.documentedStatus, Literal(status)))
        if name:
            identity = clinical_identity(category, name)
            graph.add((record, RECORD.normalizedIdentity, Literal(identity.key)))
            if identity.code:
                graph.add((record, RECORD.atcCode, Literal(identity.code)))
                add_substance(graph, record, identity)
        if event.get('stop'):
            graph.add((record, RECORD.recordEndedAt, Literal(event['stop'], datatype=XSD.dateTime)))
        item = event.get('ingredient') or event.get('allergen') or event.get('description')
        if item:
            graph.add((record, RECORD.item, Literal(item)))
        for note in notes_by_event.get((event['patient_id'], event['event_id']), []):
            graph.add((record, RECORD.sourceNote, note))
    return graph


def infer_record_types(graph):
    from owlrl import DeductiveClosure, OWLRL_Semantics

    ontology = Path(__file__).parent / 'data' / 'tracking-ontology.ttl'
    graph.parse(ontology, format='turtle')
    DeductiveClosure(OWLRL_Semantics).expand(graph)


def query_ids(graph, patient_id, cutoff, *, generic=False):
    types = [RECORD.TrackingEvidence] if generic else EVENT_TYPES.values()
    query = QUERY.replace('__TYPES__', ' '.join(item.n3() for item in types))
    bindings = {'patient': Literal(patient_id), 'cutoff': Literal(cutoff, datatype=XSD.dateTime)}
    return {str(row.id) for row in graph.query(query, initBindings=bindings)}


def tracking_graph(patient_id, encounter_id, state):
    """Materialize the calculated state and its sources for SPARQL and export."""
    graph = build_graph(state['evidence'], state['notes'])
    graph.bind('reg', RECORD)
    events = {evidence_ref(e): e for e in state['evidence']}
    for category, rows in state['tracking'].items():
        for row in rows:
            identifier = f"{patient_id}/{encounter_id}/{category}/{row['identity']}"
            node = source_uri('state', identifier)
            graph.add((node, RDF.type, RECORD.TrackedState))
            graph.add((node, RECORD.patient, Literal(patient_id)))
            graph.add((node, RECORD.asOf, Literal(state['cutoff'], datatype=XSD.dateTime)))
            graph.add((node, RECORD.category, Literal(category)))
            graph.add((node, RECORD.item, Literal(row['name'])))
            graph.add((node, RECORD.documentedStatus, Literal(row['status'])))
            graph.add((node, RECORD.effectiveAt, Literal(row['effective_at'], datatype=XSD.dateTime)))
            if row.get('code'):
                graph.add((node, RECORD.atcCode, Literal(row['code']['code'])))
                add_substance(graph, node, clinical_identity(category, row['name']))
            for ref in row['evidence_ids'] + row.get('context_evidence_ids', []):
                event = events[ref]
                source = source_uri('event', ref)
                predicate = RECORD.stateEvidence if ref in row['evidence_ids'] else RECORD.priorEvidence
                graph.add((node, predicate, source))
                if row['status'] == 'conflict':
                    graph.add((node, RECORD.disputedEvidence, source))
                graph.add((source, RECORD.sourceId, Literal(ref)))
                if text := event.get('text') or event.get('description'):
                    graph.add((source, RECORD.sourceText, Literal(text)))
                if since := event.get('reported_since'):
                    datatype = XSD.gYear if since['precision'] == 'year' else XSD.date
                    graph.add((source, RECORD.reportedSince, Literal(since['value'], datatype=datatype)))
    return graph


def query_tracking(graph, patient_id):
    bindings = {'patient': Literal(patient_id)}
    return list(graph.query("""
        PREFIX reg: <urn:clinical-spike:>
        SELECT ?state ?category ?item ?status ?asOf ?sourceId WHERE {
            ?state a reg:TrackedState ;
                reg:patient ?patient ; reg:category ?category ; reg:item ?item ;
                reg:documentedStatus ?status ; reg:asOf ?asOf ; reg:stateEvidence ?source .
            ?source reg:sourceId ?sourceId .
        }
        ORDER BY ?category ?item ?sourceId
    """, initBindings=bindings))


CLASS_QUERY = """
PREFIX reg: <urn:clinical-spike:>
SELECT DISTINCT ?id WHERE {
    ?record reg:patient ?patient ; reg:effectiveAt ?effective ; reg:availableAt ?available ;
        reg:sourceId ?id ; reg:substance ?substance .
    ?substance a ?class .
    FILTER (?effective <= ?cutoff && ?available <= ?cutoff)
}
"""


def query_substance_class(graph, patient_id, cutoff, atc_class):
    """Source records whose substance belongs to an ATC class. A subclass needs inference to match."""
    bindings = {'patient': Literal(patient_id), 'cutoff': Literal(cutoff, datatype=XSD.dateTime),
                'class': source_uri('atc', atc_class)}
    return {str(row.id) for row in graph.query(CLASS_QUERY, initBindings=bindings)}

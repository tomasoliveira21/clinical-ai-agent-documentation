"""As-of retrieval over a small RDF graph, with an optional OWL RL comparison."""
from pathlib import Path
from urllib.parse import quote

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, XSD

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
        record = source_uri('event', f"{event['event_id']}@{event['revision']}")
        graph.add((record, RDF.type, record_type))
        graph.add((record, RECORD.patient, Literal(event['patient_id'])))
        graph.add((record, RECORD.effectiveAt, Literal(event['effective_at'], datatype=XSD.dateTime)))
        graph.add((record, RECORD.availableAt, Literal(event['available_at'], datatype=XSD.dateTime)))
        graph.add((record, RECORD.sourceId, Literal(f"{event['event_id']}@{event['revision']}")))
        if event.get('value'):
            graph.add((record, RECORD.documentedStatus, Literal(event['value'])))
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

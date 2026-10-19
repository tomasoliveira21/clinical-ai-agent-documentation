#!/usr/bin/env python3
"""Reconstruct the documented feasibility example; compare plain facts with SPARQL."""
import hashlib
import json
import platform
from datetime import datetime
from pathlib import Path

import rdflib
import pyparsing
from rdflib import Graph, Literal, Namespace, RDF, OWL, XSD

ROOT = Path(__file__).resolve().parent
EX = Namespace("urn:thesis:feasibility:")


def timestamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def documented_state(rows):
    """Illustrative resolver shared by both representations, not clinical inference."""
    output = {}
    for ingredient in sorted({row["ingredient"] for row in rows}):
        selected = [row for row in rows if row["ingredient"] == ingredient]
        latest = max(timestamp(row["effective"]) for row in selected)
        states = {row["state"] for row in selected if timestamp(row["effective"]) == latest}
        output[ingredient] = next(iter(states)) if len(states) == 1 else "conflicting"
    return output


def canonical(rows):
    return sorted(rows, key=lambda row: (timestamp(row["effective"]), row["identifier"]))


def main():
    facts = json.loads((ROOT / "facts.json").read_text())
    cases = json.loads((ROOT / "cases.json").read_text())
    graph = Graph()
    graph.bind("ex", EX)
    graph.bind("owl", OWL)
    for name in ("MedicationAssertion", "SyntheticPatient"):
        graph.add((EX[name], RDF.type, OWL.Class))
    for patient in sorted({fact["patient"] for fact in facts}):
        graph.add((EX[patient], RDF.type, EX.SyntheticPatient))
    for fact in facts:
        event = EX[fact["identifier"]]
        graph.add((event, RDF.type, EX.MedicationAssertion))
        for key in ("identifier", "ingredient", "state", "assertionType"):
            graph.add((event, EX[key], Literal(fact[key])))
        graph.add((event, EX.patient, EX[fact["patient"]]))
        graph.add((event, EX.source, rdflib.URIRef(fact["source"])))
        for key, predicate in (("effective", "effectiveAt"), ("available", "availableAt")):
            graph.add((event, EX[predicate], Literal(timestamp(fact[key]), datatype=XSD.dateTime)))
    if len(graph) != 87:
        raise AssertionError(f"Expected 87 triples, got {len(graph)}")
    # Stable, readable Turtle without blank nodes or dependence on graph iteration order.
    prefixes = {"ex": EX, "rdf": RDF, "owl": OWL, "xsd": XSD}
    turtle = "\n".join(f"@prefix {name}: <{uri}> ." for name, uri in prefixes.items()) + "\n\n"
    for subject in sorted(set(graph.subjects()), key=str):
        values = sorted(graph.predicate_objects(subject), key=lambda pair: (str(pair[0]), str(pair[1])))
        turtle += subject.n3(graph.namespace_manager) + "\n    "
        turtle += " ;\n    ".join(
            predicate.n3(graph.namespace_manager) + " " + value.n3(graph.namespace_manager)
            for predicate, value in values
        ) + " .\n\n"
    (ROOT / "pilot.ttl").write_text(turtle.rstrip() + "\n")
    loaded = Graph().parse(ROOT / "pilot.ttl", format="turtle")
    if set(loaded) != set(graph):
        raise AssertionError("Turtle round-trip changed the graph")
    query = (ROOT / "as_of_medication.sparql").read_text()
    results = []
    for case in cases:
        cutoff = timestamp(case["cutoff"])
        plain = canonical([
            {key: fact[key] for key in ("identifier", "ingredient", "state", "effective", "available", "source")}
            for fact in facts
            if fact["patient"] == case["patient"]
            and timestamp(fact["available"]) <= cutoff
            and timestamp(fact["effective"]) <= cutoff
        ])
        semantic = []
        for row in loaded.query(query, initBindings={
            "patient": EX[case["patient"]],
            "cutoff": Literal(cutoff, datatype=XSD.dateTime),
        }):
            semantic.append({key: str(row[key]) for key in ("identifier", "ingredient", "state", "source")} | {
                key: row[key].toPython().isoformat().replace("+00:00", "Z")
                for key in ("effective", "available")
            })
        semantic = canonical(semantic)
        expected_ids = case["expected_ids"]
        if plain != semantic:
            raise AssertionError(f"Plain/SPARQL mismatch: {case}")
        if [row["identifier"] for row in semantic] != expected_ids:
            raise AssertionError(f"Unexpected evidence: {case}")
        if documented_state(semantic) != case["expected_state"]:
            raise AssertionError(f"Unexpected state: {case}")
        results.append(case | {"plain": plain, "sparql": semantic,
                               "resolved_state": documented_state(semantic), "passed": True})
    report = {
        "status": "reconstruction from documented specification; original temporary graph not recovered",
        "runtime": {"python": platform.python_version(), "rdflib": rdflib.__version__,
                    "pyparsing": pyparsing.__version__},
        "assertions": len(facts), "patients": len({fact["patient"] for fact in facts}),
        "triples": len(graph), "queries_passed": len(results),
        "turtle_sha256": hashlib.sha256((ROOT / "pilot.ttl").read_bytes()).hexdigest(),
        "cases": results,
    }
    (ROOT / "results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(f"PASS: {len(facts)} assertions; 4 patients; {len(graph)} triples; {len(results)}/6 queries.")
    print("Turtle round-trip, expected evidence IDs, provenance and documented states verified.")


if __name__ == "__main__":
    main()

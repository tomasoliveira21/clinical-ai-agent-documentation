#!/usr/bin/env python3
"""Render the two documented logical architectures with deterministic SVG geometry.

Python standard library + librsvg CLI. No network, cloud SDK or Python packages.
Edit module_one()/module_two() and their explicit orthogonal routes to update.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

NAVY = "#232F3E"
GRAY = "#526171"
ORANGE = "#D96908"
PURPLE = "#7552BC"
GREEN = "#278348"
BLUE = "#147EA3"
PINK = "#BA3475"

# Original generic vector symbols: these do not represent AWS services.
ICONS = {
    "person": '<circle cx="22" cy="12" r="7"/><path d="M9 39v-7a13 13 0 0 1 26 0v7M16 39V29m12 10V29"/>',
    "app": '<rect x="4" y="5" width="36" height="31" rx="2"/><path d="M4 14h36M11 9h1m5 0h1M13 23h18m-18 7h12"/>',
    "search": '<circle cx="18" cy="18" r="12"/><path d="m27 27 12 12M11 16h14m-14 6h10"/>',
    "clock": '<circle cx="22" cy="22" r="17"/><path d="M22 10v13l10 6M5 7v10h10"/>',
    "rules": '<path d="m22 3 16 7v12c0 9-8 15-16 20C14 37 6 31 6 22V10Z"/><path d="m13 22 6 6 12-14"/>',
    "document": '<path d="M9 3h18l9 10v28H9ZM27 3v11h9M15 21h15m-15 7h15m-15 7h10"/>',
    "database": '<ellipse cx="22" cy="9" rx="17" ry="6"/><path d="M5 9v25c0 8 34 8 34 0V9M5 21c0 8 34 8 34 0"/>',
    "agent": '<rect x="5" y="11" width="34" height="27" rx="5"/><path d="M22 4v7M13 23h2m14 0h2M14 31h16M1 20v9m42-9v9"/>',
    "merge": '<path d="M4 7h10l10 15h15M4 37h10l10-15m8-7 8 7-8 7"/>',
    "audio": '<rect x="16" y="3" width="12" height="25" rx="6"/><path d="M9 19v4a13 13 0 0 0 26 0v-4M22 36v6m-8 0h16"/>',
}


class Diagram:
    def __init__(self, width, height, title, subtitle, code):
        self.width, self.height = width, height
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
                      f'<title id="title">{escape(title)}</title>',
                      f'<desc id="desc">{escape(subtitle)} Planned logical architecture; implemented RDF/SPARQL PoC shown separately. Arrows show information flow, not deployed network protocols.</desc>',
                      '<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 9 4.5 0 9Z" fill="#526171"/></marker><marker id="feedback" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 9 4.5 0 9Z" fill="#D96908"/></marker></defs>',
                      '<style>text{font-family:Arial,Helvetica,sans-serif} .edge-label{font-size:17px;fill:#526171;paint-order:stroke;stroke:white;stroke-width:7;stroke-linejoin:round} .small{font-size:18px;fill:#526171}</style>',
                      f'<rect width="{width}" height="{height}" fill="white"/>',
                      f'<rect width="{width}" height="9" fill="{NAVY}"/>']
        self.nodes = {}
        self.edges = []
        self.text(40, 58, "CLINICAL AI AGENT  /  " + code, 18, BLUE, True)
        self.text(40, 105, title, 34, NAVY, True)
        self.text(40, 141, subtitle, 20, GRAY)

    def text(self, x, y, value, size=19, color=NAVY, bold=False):
        self.parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}">{escape(value)}</text>')

    def container(self, x, y, w, h, title, color=BLUE, planned=True, fill="#FFFFFF"):
        dash = ' stroke-dasharray="8 5"' if planned else ''
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{color}" stroke-width="1.8"{dash}/>')
        self.parts.append(f'<rect x="{x}" y="{y}" width="7" height="40" fill="{color}"/>')
        self.text(x+20, y+28, title, 20, color, True)

    def node(self, key, x, y, title, lines, kind="app", color=ORANGE, w=300, h=170, planned=True):
        assert key not in self.nodes
        self.nodes[key] = (x, y, w, h)
        dash = ' stroke-dasharray="6 4"' if planned else ''
        self.parts.append(f'<g id="{key}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="{color}" stroke-width="1.6"{dash}/>')
        self.parts.append(f'<rect x="{x+16}" y="{y+16}" width="54" height="54" fill="{color}"/>')
        self.parts.append(f'<g transform="translate({x+21},{y+21})" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[kind]}</g>')
        self.text(x+82, y+38, title, 21, NAVY, True)
        self.text(x+82, y+63, "PLANNED" if planned else "IMPLEMENTED PoC", 13, color, True)
        for i, line in enumerate(lines):
            self.text(x+18, y+98+i*25, line, 18, GRAY)
        self.parts.append('</g>')

    def edge(self, source, target, points, label="", at=None, feedback=False):
        assert source in self.nodes and target in self.nodes, (source, target)
        for a, b in zip(points, points[1:]):
            assert a[0] == b[0] or a[1] == b[1], (source, target, "non-orthogonal")
        for key, point in ((source, points[0]), (target, points[-1])):
            x, y, w, h = self.nodes[key]
            px, py = point
            assert (px in (x, x+w) and y <= py <= y+h) or (py in (y, y+h) and x <= px <= x+w), (key, point, "endpoint outside boundary")
        # Catch routes passing through unrelated component bodies.
        for key, (x, y, w, h) in self.nodes.items():
            if key in (source, target):
                continue
            for (ax, ay), (bx, by) in zip(points, points[1:]):
                collision = (ay == by and y < ay < y+h and max(min(ax,bx),x) < min(max(ax,bx),x+w)) or (ax == bx and x < ax < x+w and max(min(ay,by),y) < min(max(ay,by),y+h))
                assert not collision, (source, target, "route intersects", key)
        color, marker = (ORANGE, "feedback") if feedback else (GRAY, "arrow")
        d = "M" + " L".join(f"{x},{y}" for x, y in points)
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.2" marker-end="url(#{marker})"/>')
        if label:
            assert at
            self.parts.append(f'<text x="{at[0]}" y="{at[1]}" class="edge-label">{escape(label)}</text>')
        self.edges.append({"source":source, "target":target, "label":label, "points":points})

    def footer(self, y):
        self.parts.append(f'<path d="M40 {y}H{self.width-40}" stroke="#DCE1E7"/>')
        self.text(40, y+36, "LEGEND", 15, NAVY, True)
        self.parts.append(f'<rect x="140" y="{y+19}" width="35" height="22" fill="white" stroke="{BLUE}" stroke-dasharray="6 4"/>')
        self.text(187, y+36, "Planned component / logical boundary", 17, GRAY)
        self.parts.append(f'<rect x="570" y="{y+19}" width="35" height="22" fill="white" stroke="{GREEN}"/>')
        self.text(618, y+36, "Implemented standalone PoC", 17, GRAY)
        self.text(960, y+36, "→  Evidence / information flow", 17, GRAY)
        self.text(1290, y+36, "→  Correction / recheck", 17, ORANGE)
        self.text(40, y+72, "Logical roles may share one process and one model. Hosting, network protocols, authentication and deployment are not specified.", 18, GRAY)
        self.text(40, y+103, "Repository evidence: research/architecture.md · docs/meetings/2026-10-30-status.md · poc/rdf-sparql/  |  Baseline: 30 Oct 2026", 16, GRAY)

    def write(self, directory, renderer, scale):
        directory.mkdir(parents=True, exist_ok=True)
        svg = directory / "architecture.svg"
        svg.write_text("\n".join(self.parts + ['</svg>']) + "\n")
        ET.parse(svg)
        subprocess.run([renderer, "--zoom", str(scale), "--output", str(directory/"architecture.png"), str(svg)], check=True)
        return {"nodes":len(self.nodes), "edges":len(self.edges), "width":self.width, "height":self.height,
                "flows":self.edges, "svg_sha256":hashlib.sha256(svg.read_bytes()).hexdigest()}


def poc(d, y, width=1370):
    d.container(40, y, width, 190, "EXISTING BASELINE  /  standalone RDF–SPARQL feasibility PoC", GREEN, False, "#F6FBF7")
    d.text(65, y+70, "Python + RDFLib 7.2.1 · facts.json → RDF graph → pilot.ttl → SPARQL", 21, NAVY, True)
    d.text(65, y+107, "Same facts queried in Python; shared documented-state resolver; provenance retained.", 19, GRAY)
    d.text(65, y+141, "9 authored assertions · 4 fictional patients · 87 triples · 6/6 checks in results.json.", 19, GRAY)
    d.text(65, y+172, "Feasibility evidence only. No implemented module, LLM, clinical rules or live integration.", 18, GRAY)


def module_one():
    d = Diagram(2740, 1450, "Module 1 | Pre-consultation summary & questions", "Optional physician workflow · shared retrieval, temporal interpretation and bounded checks · modules not yet implemented", "01")
    d.container(350, 185, 2000, 810, "PLANNED PROTOTYPE  /  logical application boundary")
    for x, label in [(40,"PHYSICIAN INPUT"),(390,"SESSION"),(800,"RETRIEVAL"),(1200,"TEMPORAL STATE"),(1600,"CHECKS"),(2000,"RESPONSE"),(2400,"PHYSICIAN OUTPUT")]:
        d.text(x, 280, label, 16, GRAY, True)
    d.node("request",40,330,"Physician",["Select synthetic patient", "Request summary or ask", "a history question"],"person",NAVY,w=270)
    d.node("session",390,330,"Request context",["Patient + evidence cutoff", "Summary / Q&A context", "No consultation required"],w=300)
    d.node("retrieval",800,330,"Hybrid retrieval",["Narrative passages + facts", "Patient / availability filter", "Retrieval engine: TBD"],"search",PURPLE)
    d.node("temporal",1200,330,"Temporal state",["Effective + available time", "Medication / allergy state", "Preserve conflicts & gaps"],"clock",ORANGE)
    d.node("checks",1600,330,"Bounded checks",["Medication / allergy rules", "Review before execution", "Mark missing evidence"],"rules",PINK)
    d.node("response",2000,330,"Grounded response",["Summary or Q&A answer", "Dates + source references", "Uncertainty / to confirm"],"agent",ORANGE)
    d.node("view",2400,330,"Physician view",["Inspect evidence", "Confirm uncertain facts", "Continue Q&A if needed"],"app",NAVY,w=300)
    d.container(710,650,760,300,"PLANNED PATIENT EVIDENCE",PURPLE)
    d.node("notes",750,720,"Clinical notes",["PT-PT narrative passages", "NHS-inspired organisation", "Corpus to be prepared"],"document",GREEN)
    d.node("events",1110,720,"Structured events",["Synthea-based ledger", "Python / SQL OR SPARQL", "Backend choice pending"],"database",PURPLE)
    d.container(1560,650,500,300,"PLANNED KNOWLEDGE PREPARATION",GREEN)
    d.node("knowledge",1600,720,"PT evidence & rules",["Versioned RCM / SmPC", "DGS guidance + rule IDs", "Independent review pending"],"document",GREEN,w=420)
    d.edge("request","session",[(310,415),(390,415)],"Request",(317,399))
    d.edge("session","retrieval",[(690,415),(800,415)],"Context",(703,399))
    d.edge("retrieval","temporal",[(1100,415),(1200,415)],"Evidence",(1107,399))
    d.edge("temporal","checks",[(1500,415),(1600,415)],"State",(1521,399))
    d.edge("checks","response",[(1900,415),(2000,415)],"Findings",(1910,399))
    d.edge("response","view",[(2300,415),(2400,415)],"Answer",(2314,399))
    d.edge("notes","retrieval",[(750,805),(690,805),(690,590),(900,590),(900,500)],"Passages + source IDs",(710,578))
    d.edge("events","retrieval",[(1260,720),(1260,570),(1030,570),(1030,500)],"Facts + dates",(1060,551))
    d.edge("knowledge","checks",[(2020,805),(2100,805),(2100,560),(1850,560),(1850,500)],"Reviewed rules + cited sections",(1855,546))
    d.edge("checks","retrieval",[(1670,330),(1670,305),(830,305),(830,330)],"Missing context → retrieve again",(1140,300),feedback=True)
    d.text(390, 250, "Functional components, not separate deployed services. All module components are planned.", 18, GRAY)
    poc(d,1060)
    d.container(1460,1060,1240,190,"DATA & DEPLOYMENT STATUS",NAVY,False,"#F7F9FB")
    d.text(1485,1120,"Synthea data preparation + authored PT-PT notes: planned.",20,GRAY)
    d.text(1485,1154,"NHS material is a style reference, not a live patient-data integration.",20,GRAY)
    d.text(1485,1188,"No chosen cloud, API, vector database, message broker or model provider.",20,GRAY)
    d.text(1485,1222,"Module 2 can start independently; this summary is not a prerequisite.",20,GRAY)
    d.footer(1300)
    return d


def module_two():
    d = Diagram(3000,1890,"Module 2 | Live consultation support", "Primary physician workflow · parallel logical agents · progressive evidence · physician approval before HL7 export", "02")
    d.container(380,185,2500,1330,"PLANNED PROTOTYPE  /  concurrent logical roles, shared evidence and human review")
    for x,label in [(40,"SYNTHETIC INPUTS"),(420,"COORDINATION"),(860,"PARALLEL AGENTS"),(1280,"TEMPORAL STATE"),(1670,"CHECKS"),(2060,"PROGRESSIVE OUTPUT"),(2460,"REVIEW")]:
        d.text(x,245,label,16,GRAY,True)
    d.node("physician",40,350,"Physician",["Patient + encounter", "Questions and plan", "Synthetic demo session"],"person",NAVY,w=280)
    d.node("dialogue",40,650,"Segment replay",["Authored PT-PT dialogue", "Only available segments", "No future-text leakage"],"document",NAVY,w=280)
    d.node("audio",40,970,"Synthetic audio",["Later extension", "Transcribe + assign speaker", "Technology not selected"],"audio",NAVY,w=280)
    d.node("coord",420,350,"Session coordinator",["Patient / encounter IDs", "Event ID + revision", "Concurrent task updates"],"app",ORANGE)
    d.node("a",860,350,"A · Consultation",["Extract assertions + plan", "Speaker / negation / dates", "Keep segment provenance"],"agent",ORANGE)
    d.node("b",860,650,"B · Patient history",["Preload + topic retrieval", "Narrative + structured facts", "Return dates / sources / gaps"],"search",PURPLE)
    d.node("merge",1280,500,"Temporal reconcile",["Combine A + B by revision", "Available vs clinical time", "Conflicts stay visible"],"merge",ORANGE)
    d.node("check",1670,500,"Bounded checks",["Medication / allergy rules", "Trigger / no trigger / unclear", "Cite regulatory evidence"],"rules",PINK)
    d.node("panel",2060,500,"Clinical panel",["Summary + Q&A + concerns", "Sources / uncertainty", "Pending / updated / reviewed"],"app",BLUE)
    d.node("review",2460,500,"Physician review",["Correct facts / revise plan", "Recheck affected concerns", "Approve selected revision"],"person",NAVY)
    d.container(780,1010,440,440,"PLANNED PATIENT EVIDENCE",PURPLE)
    d.node("notes",820,1070,"Clinical notes",["PT-PT passages", "Corpus not yet instantiated"],"document",GREEN,w=360,h=150)
    d.node("events",820,1270,"Structured events",["Synthea-based ledger", "Python / SQL OR SPARQL"],"database",PURPLE,w=360,h=150)
    d.container(1560,1010,460,290,"PLANNED KNOWLEDGE",GREEN)
    d.node("rules",1600,1070,"PT evidence & rules",["RCM / SmPC + DGS", "Version / rule / section IDs", "Independent review pending"],"document",GREEN,w=380)
    d.node("trace",2070,1070,"Review provenance",["Superseded revisions", "Physician decision + reason", "Storage technology: TBD"],"database",BLUE,w=300)
    d.container(2410,980,420,480,"PLANNED EXPORT  /  local file",BLUE)
    d.node("export",2460,1060,"HL7 exporter",["Only approved revision", "Structure / reference checks", "FHIR R4 JSON proposed"],"document",BLUE)
    d.node("file",2460,1300,"Demo document",["Bundle + Composition", "Recipient / profile: TBD"],"document",GREEN,h=135)
    d.edge("physician","coord",[(320,430),(420,430)],"Context",(333,411))
    d.edge("dialogue","coord",[(320,735),(355,735),(355,480),(420,480)],"Segments",(359,622))
    d.edge("audio","dialogue",[(180,970),(180,820)],"Text + speaker",(194,900))
    d.edge("coord","a",[(720,410),(860,410)],"Task update",(736,392))
    d.edge("coord","b",[(720,475),(770,475),(770,690),(860,690)],"Preload",(782,672))
    d.edge("a","b",[(1010,520),(1010,650)],"New topics",(1024,595))
    d.edge("a","merge",[(1160,430),(1225,430),(1225,550),(1280,550)],"Assertions",(1234,465))
    d.edge("b","merge",[(1160,730),(1230,730),(1230,615),(1280,615)],"Evidence",(1237,702))
    d.edge("merge","check",[(1580,585),(1670,585)],"State",(1599,566))
    d.edge("check","panel",[(1970,585),(2060,585)],"Findings",(1979,566))
    d.edge("panel","review",[(2360,585),(2460,585)],"Review",(2381,566))
    d.edge("review","merge",[(2610,500),(2610,290),(1430,290),(1430,500)],"Corrections / new plan → new revision → recompute and withdraw stale concerns",(1570,279),feedback=True)
    d.edge("check","b",[(1710,670),(1710,870),(1060,870),(1060,820)],"Missing predicate → retrieve more context",(1190,856),feedback=True)
    d.edge("notes","b",[(820,1145),(765,1145),(765,785),(860,785)],"Passages",(779,962))
    d.edge("events","b",[(820,1345),(745,1345),(745,750),(860,750)],"Facts / dates",(594,1236))
    d.edge("rules","check",[(1980,1155),(2015,1155),(2015,640),(1970,640)],"Reviewed rules + sections",(1670,985))
    d.edge("review","trace",[(2510,670),(2510,920),(2220,920),(2220,1070)],"Decision + revision",(2235,997))
    d.edge("review","export",[(2670,670),(2670,940),(2800,940),(2800,1145),(2760,1145)],"Approved revision only",(2690,900))
    d.edge("export","file",[(2610,1230),(2610,1300)],"JSON document",(2624,1271))
    d.text(420,1480,"Shared with Module 1: narrative retrieval, structured queries, temporal state and bounded checks.",20,GRAY)
    d.text(420,1505,"A and B may use the same model. In-process concurrency is proposed; no queue or event bus is implemented.",19,GRAY)
    poc(d,1560,1450)
    d.container(1540,1560,1340,190,"STATUS & INTEGRATION LIMITS",NAVY,False,"#F7F9FB")
    d.text(1565,1620,"All runtime components above are planned. The existing PoC is not connected to them.",20,GRAY)
    d.text(1565,1654,"FHIR R4 is a working proposal; export format / profile / recipient require agreement.",20,GRAY)
    d.text(1565,1688,"No production EHR connection, cloud deployment, authentication or model chosen.",20,GRAY)
    d.text(1565,1722,"Evaluation answers / labels are excluded from the patient-retrieval inputs.",20,GRAY)
    d.footer(1765)
    return d


def audit_sources(repo, output):
    files = ["README.md", "research/architecture.md", "docs/meetings/2026-10-30-status.md",
             "research/datasets.md", "research/pharmacological-sources.md", "research/clinical-scenarios/README.md",
             "poc/rdf-sparql/README.md", "poc/rdf-sparql/build_pilot.py", "poc/rdf-sparql/as_of_medication.sparql",
             "poc/rdf-sparql/results.json", "poc/rdf-sparql/requirements.txt"]
    data = {"baseline":"2026-10-30", "repository":"tomasoliveira21/clinical-ai-agent",
            "git_head":subprocess.check_output(["git","-C",str(repo),"rev-parse","HEAD"],text=True).strip(),
            "files":{rel:hashlib.sha256((repo/rel).read_bytes()).hexdigest() for rel in files}}
    (output/"sources.json").write_text(json.dumps(data,indent=2)+"\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument("--scale",type=float,default=1.5,help="PNG pixels per SVG unit (default 1.5)")
    parser.add_argument("--repo",type=Path,help="Audit source file hashes from the analysed repository")
    args = parser.parse_args()
    renderer = shutil.which("rsvg-convert")
    if not renderer:
        parser.error("rsvg-convert is required (macOS: brew install librsvg; Debian: apt install librsvg2-bin)")
    if args.scale <= 0:
        parser.error("--scale must be positive")
    args.output.mkdir(parents=True,exist_ok=True)
    reports = {}
    for name, diagram in [("module-1-pre-consultation",module_one()),("module-2-live-consultation",module_two())]:
        reports[name] = diagram.write(args.output/name,renderer,args.scale)
    # Compatibility entry point requested by the user: module 1; module 2 stays separate.
    for suffix in ("svg","png"):
        shutil.copyfile(args.output/"module-1-pre-consultation"/f"architecture.{suffix}",args.output/f"architecture.{suffix}")
    if args.repo:
        audit_sources(args.repo,args.output)
    report = {"renderer":subprocess.check_output([renderer,"--version"],text=True).strip(), "png_scale":args.scale,
              "checks":["SVG XML parsed", "orthogonal routes", "edge endpoints on source/target boundaries", "routes avoid unrelated component bodies"],
              "diagrams":reports}
    (args.output/"validation.json").write_text(json.dumps(report,indent=2)+"\n")
    print("Generated both module diagrams (SVG + PNG); geometry checks passed.")


if __name__ == "__main__":
    main()

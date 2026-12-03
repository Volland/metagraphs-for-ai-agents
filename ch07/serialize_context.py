#!/usr/bin/env python3
"""Serialize the Critic's context selection as a citable MEMORY block (Chapter 7).
Usage: serialize_context.py MEMORY.db"""
import os, subprocess, sys
TM, DB = os.environ.get("TM", "tm"), sys.argv[1]
SELECT = """SELECT ?claim ?b ?p ?o ?src ?c WHERE {
  ?b a v:Benchmark . ?b ?p ?o ~ ?claim .
  ?claim v:source ?src ; v:confidence ?c . FILTER(?c >= 0.8) } ORDER BY ?claim"""
RESOLVED = """SELECT ?k ?x ?y ?note WHERE { ?x v:conflictsWith ?y ~ ?k .
  ?k v:resolvedAs ?note ~ ?r }"""

def rows(q):
    out = subprocess.run([TM, "query", DB, "--sparql", q, "--format", "tsv"],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines()[1:]]

def short(t):
    t = t.replace("<urn:tiramemsu:v:", "").replace("<urn:tiramemsu:stmt:", "#").rstrip(">")
    return t.split('"^^')[0].strip('"')

lines = ["MEMORY. Use only these statements. Cite each fact as [#id]."]
for claim, b, p, o, src, c in rows(SELECT):
    lines.append(f"[{short(claim)}] {short(b)} {short(p)} {short(o)}"
                 f" (source {short(src)}, confidence {short(c)})")
for k, x, y, note in rows(RESOLVED):
    lines.append(f"[{short(k)}] {short(x)} conflicts with {short(y)};"
                 f' resolved as "{short(note)}"')
print("\n".join(lines))

#!/usr/bin/env python3
"""Extraction gate (Chapter 7; Appendix B.9). Usage: gate.py MEMORY.db MODEL_OUTPUT.json TURN.txt"""
import json, os, subprocess, sys
TM = os.environ.get("TM", "tm")
DB, OUT = sys.argv[1], sys.argv[2]
TURN = " ".join(open(sys.argv[3]).read().split())     # normalize whitespace
INTEGER = {"v:year"}                                  # declared literal ranges

def known(iri):                                        # referent check against memory
    q = f"ASK {{ {{ {iri} ?p ?o }} UNION {{ ?s ?p {iri} }} UNION {{ ?s {iri} ?o }} }}"
    r = subprocess.run([TM, "query", DB, "--sparql", q], capture_output=True, text=True)
    return "true" in r.stdout

def term(x, p):
    if x.startswith("v:"): return x
    return x if p in INTEGER and x.isdigit() else json.dumps(x)

ok = []
for st in json.load(open(OUT))["statements"]:
    why = []
    if st["quote"] not in TURN:                      why.append("quote not in turn")
    for k in ("s", "o"):
        if st[k].startswith("v:") and not known(st[k]): why.append(f"unknown {st[k]}")
    if st["confidence"] >= 0.9 and not st["source"]: why.append("high confidence, no source")
    tag = "REJECT " + "; ".join(why) if why else "accept"
    print(f'{tag:44} {st["s"]} {st["p"]} {st["o"]} ({st["confidence"]})')
    if not why: ok.append(st)

ann = lambda st: " ; ".join(x for x in [f'v:by {st["by"]}',
        f'v:source {st["source"]}' if st["source"] else "",
        f'v:confidence {st["confidence"]}', f'v:quote {json.dumps(st["quote"])}',
        'v:extractedBy v:llmExtractor'] if x)
body = "\n".join(f'{s["s"]} {s["p"]} {term(s["o"], s["p"])} {{| {ann(s)} |}} .' for s in ok)
r = subprocess.run([TM, "query", DB, "--sparql", f"INSERT DATA {{\n{body}\n}}"],
                   capture_output=True, text=True)
print(r.stdout.strip() or r.stderr.strip())

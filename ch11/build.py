"""Chapter 11: append the 2 December promise record to the team memory.

Usage: python3 ch11/build.py DATABASE   (the database built by ch10/load_complete.sh)
Writes transactions 29-38 (the day, 13:00 to 17:28) and 39 (the 1 December
promise record used for trust). The two verdicts store the frame digest that
holds when they are made.
"""
import hashlib, os, subprocess, sys

TM = os.environ.get("TM", "tm")
DB = sys.argv[1] if len(sys.argv) > 1 else "team.db"

def sparql(q, *flags, fmt="table"):
    r = subprocess.run([TM, "query", DB, "--sparql", q, "--format", fmt, *flags],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    return r.stdout

FRAME = """SELECT ?s ?p ?o WHERE {
  { v:pReport v:conditionalOn* ?s . ?s ?p ?o }
  UNION
  { v:pReport v:conditionalOn* ?pr . ?s v:assesses ?pr . ?s ?p ?o }
}"""

def frame_digest(*flags):
    rows = sparql(FRAME, *flags, fmt="tsv").splitlines()[1:]
    return hashlib.sha256("\n".join(sorted(rows)).encode()).hexdigest()[:12]

T = lambda hm: f'"2026-12-02T{hm}:00"^^xsd:dateTime'

STEPS = [
("13:00", f"""v:pReport v:promiser v:planner ; v:promisee v:user ; v:polarity "+" ;
    v:body "literature report on agent memory covering all retrieved papers" ;
    v:deadline {T('17:30')} ; v:conditionalOn v:pIntegrate .
  v:user v:accepts v:pReport ."""),
("13:05", f"""v:pSearch v:promiser v:searcher ; v:promisee v:analyst ; v:polarity "+" ;
    v:body "20-30 relevant papers, 2023-2026" ; v:deadline {T('14:15')} .
  v:pAnalysis1 v:promiser v:analyst ; v:promisee v:critic ; v:polarity "+" ;
    v:body "thematic analysis of all retrieved papers" ; v:deadline {T('15:30')} ;
    v:conditionalOn v:pSearch .
  v:pCritique v:promiser v:critic ; v:promisee v:integrator ; v:polarity "+" ;
    v:body "gaps and weaknesses of the analyzed papers" ; v:deadline {T('16:00')} ;
    v:conditionalOn v:pAnalysis1 .
  v:pIntegrate v:promiser v:integrator ; v:promisee v:planner ; v:polarity "+" ;
    v:body "report draft, 5,000-7,000 words" ; v:deadline {T('17:00')} ;
    v:conditionalOn v:pCritique .
  v:analyst v:accepts v:pSearch . v:critic v:accepts v:pAnalysis1 .
  v:integrator v:accepts v:pCritique . v:planner v:accepts v:pIntegrate .
  v:integrator a v:Agent . v:researchTeam v:member v:integrator ."""),
("14:00", None),  # verdict 1
("14:07", f"""v:aSearch v:assesses v:pSearch ; v:assessor v:analyst ; v:at {T('14:07')} ;
    v:outcome "kept" {{| v:evidence "27 papers delivered at 14:07, due 14:15" |}} ."""),
("14:15", f"""v:pAnalysis2 v:promiser v:analyst ; v:promisee v:critic ; v:polarity "+" ;
    v:body "in-depth analysis of the 20 most relevant papers" ; v:deadline {T('16:00')} ;
    v:conditionalOn v:pSearch ; v:supersedes v:pAnalysis1 .
  v:critic v:accepts v:pAnalysis2 .
  v:pCritique v:conditionalOn v:pAnalysis2 ."""),
("14:20", None),  # verdict 2
("15:58", f"""v:aAnalysis v:assesses v:pAnalysis2 ; v:assessor v:critic ; v:at {T('15:58')} ;
    v:outcome "kept" {{| v:evidence "20 papers analyzed, delivered 15:58, due 16:00" |}} ."""),
("16:40", f"""v:aCritique v:assesses v:pCritique ; v:assessor v:integrator ; v:at {T('16:40')} ;
    v:outcome "broken" {{| v:evidence "delivered 16:40, due 16:00" |}} ."""),
("17:05", f"""v:aIntegrate v:assesses v:pIntegrate ; v:assessor v:planner ; v:at {T('17:05')} ;
    v:outcome "broken" {{| v:evidence "6,200 words delivered 17:05, due 17:00" |}} ."""),
("17:28", f"""v:aReportSelf v:assesses v:pReport ; v:assessor v:planner ; v:at {T('17:28')} ;
    v:outcome "kept" {{| v:evidence "validated report delivered 17:28, due 17:30" |}} .
  v:aReportUser v:assesses v:pReport ; v:assessor v:user ; v:at {T('17:28')} ;
    v:outcome "partially-kept" {{| v:evidence "20 of 27 papers analyzed in depth; 7 only listed" |}} ."""),
]

# The promise record of the 1 December run (Chapter 8), written afterward,
# with the critique skill on two Agent Cards.
RUN0 = """v:critic v:offers v:critique .   v:reviewer v:offers v:critique .
  v:pSearch0   v:run v:run0 ; v:promiser v:searcher ; v:promisee v:analyst .
  v:pCritique0 v:run v:run0 ; v:promiser v:critic   ; v:promisee v:planner .
  v:pReview0   v:run v:run0 ; v:promiser v:reviewer ; v:promisee v:planner .
  v:a0s v:assesses v:pSearch0   ; v:assessor v:analyst ; v:outcome "kept" .
  v:a0c v:assesses v:pCritique0 ; v:assessor v:planner ; v:outcome "kept" .
  v:a0r v:assesses v:pReview0   ; v:assessor v:planner ; v:outcome "kept" ."""

if __name__ == "__main__":
    vn = 0
    for hm, body in STEPS:
        if body is None:
            vn += 1
            body = f"""v:verdict{vn} v:about v:pReport ; v:judge v:planner ; v:at {T(hm)} ;
              v:value "on-track" ; v:frameDigest "{frame_digest()}" ."""
        pre = "DELETE DATA { v:pCritique v:conditionalOn v:pAnalysis1 . } ;\n" if hm == "14:15" else ""
        print(hm, sparql(pre + "INSERT DATA {\n" + body + "\n}").strip())
    print("run0", sparql("INSERT DATA {\n" + RUN0 + "\n}").strip())

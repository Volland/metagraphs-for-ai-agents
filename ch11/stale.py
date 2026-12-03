import hashlib, os, subprocess, sys

TM, DB = os.environ.get("TM", "tm"), sys.argv[1] if len(sys.argv) > 1 else "team.db"
FRAME = """SELECT ?s ?p ?o WHERE {
  { v:pReport v:conditionalOn* ?s . ?s ?p ?o }
  UNION
  { v:pReport v:conditionalOn* ?pr . ?s v:assesses ?pr . ?s ?p ?o }
}"""
VERDICTS = "SELECT ?v ?d WHERE { ?v v:about v:pReport ; v:frameDigest ?d } ORDER BY ?v"

def sparql(q, *as_of):
    return subprocess.run([TM, "query", DB, "--sparql", q, "--format", "tsv",
                           *as_of], capture_output=True, text=True, check=True).stdout

def frame_digest(*as_of):
    rows = sparql(FRAME, *as_of).splitlines()[1:]
    return hashlib.sha256("\n".join(sorted(rows)).encode()).hexdigest()[:12]

def stale_report(*as_of):
    now = frame_digest(*as_of)
    for line in sparql(VERDICTS, *as_of).splitlines()[1:]:
        v, d = line.split("\t")
        stored = d.strip('"')
        print(f"  {v.split(':')[-1].rstrip('>')}: stored {stored}, frame now {now} ->",
              "current" if stored == now else "STALE")

for tx, at in [("32", "14:07"), ("34", "14:20"), ("38", "17:28")]:
    print(f"as of tx {tx} ({at})"); stale_report("--as-of", tx)

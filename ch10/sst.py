import os, re, subprocess, sys
from collections import deque

TM, DB = os.environ.get("TM", "tm"), sys.argv[1] if len(sys.argv) > 1 else "team.db"

# Signed SST types: 0 NEAR, ±1 LEADS_TO, ±2 CONTAINS, ±3 EXPRESSES
NAMES = {0: "is near", 1: "leads to", -1: "follows from",
         2: "contains", -2: "is part of",
         3: "expresses", -3: "is expressed by"}

def name(term):
    """<urn:tiramemsu:v:x> -> x, <urn:tiramemsu:stmt:n> -> stmt:n, "text" -> text"""
    term = re.sub(r"^<urn:tiramemsu:v:(.*)>$", r"\1", term)
    term = re.sub(r"^<urn:tiramemsu:(stmt:\d+)>$", r"\1", term)
    return re.sub(r'^"(.*)"(\^\^<.*>)?$', r"\1", term)

def load_edges():
    """Every link whose predicate has a declared SST sign, read from the team memory."""
    rows = subprocess.run(
        [TM, "query", DB, "--format", "tsv", "--sparql",
         "SELECT ?s ?sign ?o WHERE { ?p v:sst ?sign . ?s ?p ?o }"],
        capture_output=True, text=True, check=True).stdout.splitlines()[1:]
    return [(name(s), int(name(t)), name(o)) for s, t, o in (r.split("\t") for r in rows)]

EDGES = load_edges()   # (source, signed type, target), as stored

def neighbors(node):
    """Yield (signed type, other) for both orientations; NEAR is symmetric."""
    for s, t, o in EDGES:
        if s == node:
            yield t, o
        if o == node:
            yield -t, s          # -0 == 0, so NEAR stays NEAR

def explain(start, goal, allowed):
    """Breadth-first path search over allowed signed types, with a cycle guard."""
    queue, seen = deque([(start, [])]), {start}
    while queue:
        node, path = queue.popleft()
        if node == goal:
            return path
        for t, nxt in neighbors(node):
            if t in allowed and nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, path + [(node, NAMES[t], nxt)]))
    return None

def downstream(event):
    """Everything reachable by +LEADS_TO: what would not exist without `event`."""
    out, stack = set(), [event]
    while stack:
        for t, nxt in neighbors(stack.pop()):
            if t == 1 and nxt not in out:
                out.add(nxt); stack.append(nxt)
    return sorted(out)

print(len(EDGES), "typed links")
print("Why does the report flag the missing multi-session evaluation?")
for step in explain("searchRun1", "no multi-session evaluation", {1, 2, 3}):
    print("  %s --%s--> %s" % step)
print("Where did 'bitemporal' come from?")
for step in explain("bitemporal", "searchRun1", {-1, -2, -3, 0}):
    print("  %s --%s--> %s" % step)
print("Counterfactual, without searchRun1:", downstream("searchRun1"))
print("Counterfactual, without the Critic's challenge (stmt:47):", downstream("stmt:47"))
print("NEAR only from paperMem0:", explain("paperMem0", "bitemporal", {0}))
print("NEAR then EXPRESSES from paperMem0:")
for step in explain("paperMem0", "bitemporal", {0, 3}):
    print("  %s --%s--> %s" % step)

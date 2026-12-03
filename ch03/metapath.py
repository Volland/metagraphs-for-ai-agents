from itertools import combinations

# Basu-Blanning edges: name -> (invertex V_e, outvertex W_e), both subsets of X.
E = {
    "e1": ({"logs", "metrics"}, {"root cause"}),           # Bob's analysis
    "e2": ({"root cause", "v2 build"}, {"fix plan"}),       # follow-up meeting m2
    "e3": ({"fix plan", "approval"}, {"v2.1 release"}),     # release step
    "e4": ({"logs"}, {"timeline"}),                         # postmortem timeline
}

def is_metapath(M: set[str], B: set[str], C: set[str]) -> bool:
    ins = set().union(*(E[e][0] for e in M))
    outs = set().union(*(E[e][1] for e in M))
    if not (ins - outs <= B and C <= outs):
        return False
    needed, useful = set(C), set()          # every edge must lead to C
    while True:
        new = {e for e in M - useful if E[e][1] & needed}
        if not new:
            return useful == M
        useful |= new
        needed |= set().union(*(E[e][0] for e in new))

def is_dominant(M: set[str], B: set[str], C: set[str]) -> bool:
    smaller_M = any(is_metapath(set(s), B, C)
                    for k in range(1, len(M)) for s in combinations(M, k))
    smaller_B = any(is_metapath(M, set(b), C)
                    for k in range(len(B)) for b in combinations(B, k))
    return is_metapath(M, B, C) and not smaller_M and not smaller_B

B = {"logs", "metrics", "v2 build", "approval"}
C = {"v2.1 release"}
print(is_metapath({"e1", "e2", "e3"}, B, C), is_dominant({"e1", "e2", "e3"}, B, C))
print(is_metapath({"e1", "e2", "e3", "e4"}, B, C))   # e4 leads nowhere near C
print(is_metapath({"e2", "e3"}, B, C))               # root cause is not available
print(is_dominant({"e1", "e2", "e3"}, B | {"timeline"}, C))  # B has a spare input

# Planning: the smallest edge sets that reach the goal from what the agent has.
def plan(have: set[str], goal: set[str]) -> list[list[str]]:
    for k in range(1, len(E) + 1):
        found = [sorted(M) for M in combinations(E, k) if is_metapath(set(M), have, goal)]
        if found:
            return found
    return []

print(plan(B | {"timeline"}, C))    # spare inputs are allowed
print(plan(B - {"approval"}, C))    # no plan without approval

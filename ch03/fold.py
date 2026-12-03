from functools import cache

# Atoms: a string is a node; a tuple (type, *targets) is a link.
# Links may target links, and equal links are the same atom.
Atom = str | tuple

rec = ("recorded-from", ("decided", "m1", "ship v2"), "T-41")
space = [
    ("decided", "m1", "ship v2"),   # d1
    rec,
    ("confidence", rec, "0.8"),
    ("disputes", "Carol", rec),
]

def cata(alg_node, alg_link):
    """Fold: replace every node and link by a value, bottom-up, once per atom."""
    @cache
    def go(a: Atom):
        if isinstance(a, str):
            return alg_node(a)
        return alg_link(a[0], [go(t) for t in a[1:]])
    return go

depth = cata(lambda n: 0, lambda t, kids: 1 + max(kids))
nodes = cata(lambda n: {n}, lambda t, kids: set().union(*kids))

for a in space:
    print(a[0], "depth", depth(a), "grounded in", sorted(nodes(a)))

def ana(step, seed) -> Atom:
    """Unfold: grow an atom from a seed. step returns None (stop) or (type, node, next_seed)."""
    out = step(seed)
    if out is None:
        return seed
    t, node, nxt = out
    return (t, node, ana(step, nxt))

# Unfold a "why?" chain from the follow-up meeting, using known causes.
causes = {"m2": "Outage-17", "Outage-17": "d1"}   # caused (0.95), led_to (0.6)
why = ana(lambda e: ("because", e, causes[e]) if e in causes else None, "m2")
print(why, "depth", depth(why))

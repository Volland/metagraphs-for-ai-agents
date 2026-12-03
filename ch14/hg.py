from collections import defaultdict
from itertools import combinations


class Hypergraph:
    """Hyperedges are indexed by id and may carry properties."""

    def __init__(self) -> None:
        self.edges: dict[str, frozenset[str]] = {}
        self.props: dict[str, dict[str, object]] = {}
        self.incident: dict[str, set[str]] = defaultdict(set)

    def add_edge(self, eid: str, members: set[str], **props: object) -> None:
        if not members:
            raise ValueError("a hyperedge must be non-empty")
        self.edges[eid] = frozenset(members)
        self.props[eid] = props
        for v in members:
            self.incident[v].add(eid)

    def degree(self, v: str) -> int:
        return len(self.incident[v])

    def edges_with(self, v: str, key: str | None = None) -> list[str]:
        """Edges containing v, optionally only those that carry property `key`."""
        return sorted(e for e in self.incident[v]
                      if key is None or key in self.props[e])

    def star_expansion(self) -> set[tuple[str, str]]:
        """Levi graph: one node per hyperedge, one edge per incidence."""
        return {(e, v) for e, members in self.edges.items() for v in members}

    def clique_expansion(self) -> set[frozenset[str]]:
        return {frozenset(p) for members in self.edges.values()
                for p in combinations(sorted(members), 2)}

    def line_graph(self, s: int = 1) -> dict[tuple[str, str], int]:
        """Hyperedges adjacent when they share at least s vertices."""
        out = {}
        for a, b in combinations(sorted(self.edges), 2):
            k = len(self.edges[a] & self.edges[b])
            if k >= s:
                out[(a, b)] = k
        return out

    @classmethod
    def from_star(cls, incidences: set[tuple[str, str]]) -> "Hypergraph":
        groups: dict[str, set[str]] = defaultdict(set)
        for e, v in incidences:
            groups[e].add(v)
        h = cls()
        for e, members in groups.items():
            h.add_edge(e, members)
        return h


h = Hypergraph()
h.add_edge("m1", {"Alice", "Bob", "Carol", "Room A", "Atlas"},
           kind="Meeting", date="2026-03-02", decision="ship v2")
h.add_edge("r17", {"Bob", "Atlas", "Outage-17"}, kind="IncidentResponse")
h.add_edge("m2", {"Bob", "Carol", "Room A", "Atlas", "Outage-17"},
           kind="Meeting", date="2026-03-10")

print("degree(Atlas) =", h.degree("Atlas"))
print("Alice's decisions:", h.edges_with("Alice", key="decision"))
print("star edges:", len(h.star_expansion()),
      "clique edges:", len(h.clique_expansion()))
print("line graph s=1:", h.line_graph(1))
print("line graph s=3:", h.line_graph(3))

# Star expansion is lossless: rebuild the hyperedges from the incidences.
back = Hypergraph.from_star(h.star_expansion())
print("star round-trip equal:", back.edges == h.edges)

# Clique expansion is lossy: one 5-way meeting vs ten pairwise chats.
pairs = Hypergraph()
for i, p in enumerate(combinations(sorted(h.edges["m1"]), 2)):
    pairs.add_edge(f"chat{i}", set(p))
one = Hypergraph()
one.add_edge("m1", h.edges["m1"])
print("same clique expansion:", one.clique_expansion() == pairs.clique_expansion())

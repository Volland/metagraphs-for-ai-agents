import xgi

H = xgi.Hypergraph()
H.add_edges_from({
    "m1": ["Alice", "Bob", "Carol", "Room A", "Atlas"],
    "r17": ["Bob", "Atlas", "Outage-17"],
    "m2": ["Bob", "Carol", "Room A", "Atlas", "Outage-17"],
})
H.set_edge_attributes({"m1": {"date": "2026-03-02", "decision": "ship v2"}})

print(H)
print("edge sizes:", H.edges.size.asdict())
print("degrees:", H.nodes.degree.asdict())
print("date:", H.edges.attrs("date").asdict())
print("dual edges:", {k: sorted(v) for k, v in H.dual().edges.members(dtype=dict).items()})
L = xgi.to_line_graph(H, s=3)
print("s=3 line graph:", sorted(L.edges()))

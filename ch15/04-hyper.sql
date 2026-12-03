SELECT n.name, n.kind, i.role
FROM incidence AS i
JOIN node AS n ON n.id = i.node_id
WHERE i.hyperedge_id = 1
ORDER BY n.id;

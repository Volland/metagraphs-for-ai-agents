SELECT DISTINCT b.hyperedge_id
FROM incidence AS a
JOIN incidence AS b ON b.node_id = a.node_id AND b.hyperedge_id <> a.hyperedge_id
JOIN node AS n ON n.id = a.node_id AND n.kind = 'person'
WHERE a.hyperedge_id = 1
ORDER BY b.hyperedge_id;

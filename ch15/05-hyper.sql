SELECT h.id, h.label, h.starts_at,
       (SELECT count(*) FROM incidence AS all_i
        WHERE all_i.hyperedge_id = h.id) AS arity
FROM hyperedge AS h
JOIN incidence AS i ON i.hyperedge_id = h.id
WHERE i.node_id = (SELECT id FROM node WHERE name = 'Carol')
ORDER BY h.starts_at;

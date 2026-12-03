SELECT i.hyperedge_id
FROM incidence AS i
WHERE i.node_id IN (2, 3)          -- Bob, Carol
GROUP BY i.hyperedge_id
HAVING count(*) = 2;

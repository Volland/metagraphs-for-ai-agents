WITH k AS (
  SELECT i.hyperedge_id,
         string_agg(i.node_id, ',' ORDER BY i.node_id) AS person_key
  FROM incidence AS i JOIN node AS n ON n.id = i.node_id
  WHERE n.kind = 'person'
  GROUP BY i.hyperedge_id
)
SELECT b.hyperedge_id, b.person_key
FROM k AS a JOIN k AS b
  ON b.person_key = a.person_key AND b.hyperedge_id <> a.hyperedge_id
WHERE a.hyperedge_id = 1;

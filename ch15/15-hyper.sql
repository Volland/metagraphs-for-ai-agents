SELECT n.name, h.label, h.starts_at,
       row_number() OVER w AS seq,
       round(julianday(h.starts_at) - julianday(lag(h.starts_at) OVER w), 1)
         AS days_since_prev
FROM node AS n
JOIN incidence AS i ON i.node_id = n.id
JOIN hyperedge AS h ON h.id = i.hyperedge_id
WHERE n.name IN ('Bob', 'Carol')
WINDOW w AS (PARTITION BY n.id ORDER BY h.starts_at)
ORDER BY n.name, seq;

WITH RECURSIVE up(id, depth, path) AS (
  SELECT 2, 0, '/2/'                               -- start: Bob
  UNION ALL
  SELECT m.container_id, up.depth + 1, up.path || m.container_id || '/'
  FROM up JOIN member AS m ON m.member_id = up.id
  WHERE instr(up.path, '/' || m.container_id || '/') = 0
)
SELECT min(up.depth) AS depth, e.kind, e.label
FROM up JOIN element AS e ON e.id = up.id
WHERE up.depth > 0
GROUP BY e.id
ORDER BY depth, e.id;

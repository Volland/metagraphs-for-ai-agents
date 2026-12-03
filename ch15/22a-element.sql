-- Block 22 without the cycle guard: 11 rows, circling until the depth bound.
WITH RECURSIVE chain(id, depth, confidence, path) AS (
  SELECT 11, 0, 1.0, '/11/'                       -- start: decision "ship v2"
  UNION ALL
  SELECT t.member_id,
         c.depth + 1,
         c.confidence * coalesce(me.props ->> '$.confidence', 1.0),
         c.path || t.member_id || '/'
  FROM chain AS c
  JOIN member  AS f  ON f.member_id = c.id AND f.role = 'from'
  JOIN element AS me ON me.id = f.container_id
                    AND me.kind = 'metaedge'
                    AND me.type IN ('led_to', 'caused', 'revisits')
  JOIN member  AS t  ON t.container_id = me.id AND t.role = 'to'
  WHERE c.depth < 10                                   -- depth bound
)
SELECT c.depth, e.label, round(c.confidence, 3) AS confidence, c.path
FROM chain AS c JOIN element AS e ON e.id = c.id
ORDER BY c.depth;

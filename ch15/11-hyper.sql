ALTER TABLE incidence ADD COLUMN dir TEXT CHECK (dir IN ('tail', 'head'));

INSERT INTO hyperedge (id, kind, label, starts_at) VALUES
  (4, 'decision', 'ship v2', '2026-03-02T10:50');
INSERT INTO incidence (hyperedge_id, node_id, role, dir) VALUES
  (4, 1, 'decider', 'tail'), (4, 2, 'decider', 'tail'),
  (4, 3, 'decider', 'tail'), (4, 6, 'decided', 'head');
UPDATE hyperedge SET sealed = 1 WHERE id = 4;

SELECT i.dir, string_agg(n.name, ', ' ORDER BY n.id) AS nodes
FROM incidence AS i JOIN node AS n ON n.id = i.node_id
WHERE i.hyperedge_id = 4
GROUP BY i.dir
ORDER BY i.dir DESC;

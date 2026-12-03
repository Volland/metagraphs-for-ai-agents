INSERT INTO element (id, kind, type, label, starts_at, props) VALUES
  (1,  'vertex', 'person',  'Alice',         NULL, NULL),
  (2,  'vertex', 'person',  'Bob',           NULL, NULL),
  (3,  'vertex', 'person',  'Carol',         NULL, NULL),
  (4,  'vertex', 'room',    'Room A',        NULL, NULL),
  (5,  'vertex', 'project', 'Project Atlas', NULL, NULL),
  (6,  'vertex', 'release', 'Atlas v2',      NULL, NULL),
  (10, 'edge', 'meeting',  'Atlas planning',      '2026-03-02T10:00', NULL),
  (11, 'edge', 'decision', 'ship v2',             '2026-03-02T10:50', NULL),
  (12, 'edge', 'incident', 'Outage-17',           '2026-03-09T08:12', NULL),
  (13, 'edge', 'meeting',  'Outage-17 follow-up', '2026-03-10T15:00', NULL),
  (20, 'metavertex', 'episode', 'Planning episode',  NULL, NULL),
  (21, 'metavertex', 'episode', 'Outage-17 review',  NULL, NULL),
  (22, 'metavertex', 'history', 'Atlas history',     NULL, NULL),
  (30, 'metaedge', 'led_to',   'v2 led to outage',   NULL, '{"confidence":0.6}'),
  (31, 'metaedge', 'caused',   'outage caused f/u',  NULL, '{"confidence":0.95}'),
  (32, 'metaedge', 'asserts',  'Carol asserts #30',  NULL, NULL),
  (33, 'metaedge', 'revisits', 'f/u revisits v2',    NULL, '{"confidence":1.0}');

INSERT INTO member (container_id, member_id, role) VALUES
  -- hyperedges over vertices
  (10, 1, 'organizer'), (10, 2, 'attendee'), (10, 3, 'attendee'),
  (10, 4, 'venue'),     (10, 5, 'topic'),
  (11, 1, 'decider'),   (11, 2, 'decider'),  (11, 3, 'decider'),
  (11, 6, 'decided'),
  (12, 6, 'affected'),  (12, 2, 'responder'),
  (13, 2, 'attendee'),  (13, 3, 'organizer'), (13, 4, 'venue'),
  (13, 5, 'topic'),
  -- metaedges: endpoints are edges or other metaedges
  (30, 11, 'from'), (30, 12, 'to'),
  (31, 12, 'from'), (31, 13, 'to'),
  (32, 3,  'from'), (32, 30, 'to'),
  (33, 13, 'from'), (33, 11, 'to'),
  -- metavertices contain fragments, including other metavertices
  (20, 10, 'part'), (20, 11, 'part'),
  (21, 12, 'part'), (21, 13, 'part'), (21, 30, 'part'), (21, 31, 'part'),
  (22, 20, 'part'), (22, 21, 'part');

INSERT INTO node (id, kind, name, props) VALUES
  (1, 'person',  'Alice',         '{"team":"platform"}'),
  (2, 'person',  'Bob',           '{"team":"product"}'),
  (3, 'person',  'Carol',         '{"team":"platform"}'),
  (4, 'room',    'Room A',        '{"floor":3}'),
  (5, 'project', 'Project Atlas', NULL),
  (6, 'release', 'Atlas v2',      NULL);

INSERT INTO hyperedge (id, kind, label, starts_at, ends_at, props) VALUES
  (1, 'meeting',  'Atlas planning', '2026-03-02T10:00', '2026-03-02T11:00',
      '{"outcome":"ship v2"}'),
  (2, 'incident', 'Outage-17',      '2026-03-09T08:12', '2026-03-09T10:40',
      '{"severity":"SEV-2"}'),
  (3, 'meeting',  'Outage-17 follow-up', '2026-03-10T15:00', '2026-03-10T15:45',
      NULL);

INSERT INTO incidence (hyperedge_id, node_id, role) VALUES
  (1, 1, 'organizer'), (1, 2, 'attendee'), (1, 3, 'attendee'),
  (1, 4, 'venue'),     (1, 5, 'topic'),
  (2, 6, 'affected'),  (2, 2, 'responder'),
  (3, 2, 'attendee'), (3, 3, 'organizer'), (3, 4, 'venue'), (3, 5, 'topic');

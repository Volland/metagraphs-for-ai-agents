BEGIN;
INSERT INTO hyperedge (id, kind, label) VALUES (99, 'meeting', 'Atlas planning, again');
INSERT INTO incidence VALUES (99, 1, 'attendee'), (99, 2, 'attendee'),
  (99, 3, 'attendee'), (99, 4, 'venue'), (99, 5, 'topic');
UPDATE hyperedge SET sealed = 1 WHERE id = 99;
ROLLBACK;
INSERT INTO incidence VALUES (1, 6, 'topic');

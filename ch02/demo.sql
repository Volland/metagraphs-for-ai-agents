CREATE TABLE stmt (id TEXT PRIMARY KEY, s TEXT, p TEXT, o TEXT);
INSERT INTO stmt VALUES
 ('m1:on',  'm1',       'date',        '2026-03-02'),
 ('a1',     'Alice',    'attended',    'm1'),
 ('a2',     'Bob',      'attended',    'm1'),
 ('a3',     'Carol',    'attended',    'm1'),
 ('a2:in',  'a2',       'within',      'm1'),       -- Bob's attendance is inside m1
 ('d1',     'm1',       'decided',     'ship-v2'),  -- taken in m1 by its attendees
 ('d1:in',  'd1',       'within',      'm1'),       -- the decision is inside m1
 ('b1',     'Atlas-v2', 'status',      'ready'),
 ('b1:src', 'b1',       'derivedFrom', 'd1'),       -- edge pointing at an edge
 ('b2',     'Bob',      'owns',        'Atlas'),
 ('b2:src', 'b2',       'derivedFrom', 'a2'),       -- derived from an attendance
 ('o17:on', 'Outage-17','date',        '2026-03-09'),
 ('c0',     'Outage-17','caused',      'm2'),
 ('m2:on',  'm2',       'date',        '2026-03-10'),
 ('c1',     'm2',       'contradicts', 'd1');

-- Which beliefs were derived from episodes that a later episode contradicted?
SELECT b.id AS belief, b.s||' '||b.p||' '||b.o AS claim,
       src.o AS derived_from, ep.o AS episode, k.s AS contradicted_by
FROM stmt b
JOIN stmt src ON src.s = b.id AND src.p = 'derivedFrom'
JOIN stmt ep  ON ep.p = 'within' AND ep.s = src.o
JOIN stmt t1  ON t1.s = ep.o AND t1.p = 'date'
JOIN stmt k   ON k.p = 'contradicts' AND k.o IN (src.o, ep.o)
JOIN stmt t2  ON t2.s = k.s AND t2.p = 'date'
WHERE t2.o > t1.o;

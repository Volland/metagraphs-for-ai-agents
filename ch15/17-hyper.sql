CREATE TABLE hyperedge_link (
  from_id INTEGER NOT NULL REFERENCES hyperedge(id),
  to_id   INTEGER NOT NULL REFERENCES hyperedge(id),
  kind    TEXT NOT NULL,
  PRIMARY KEY (from_id, to_id, kind)
) STRICT, WITHOUT ROWID;

INSERT INTO hyperedge_link VALUES
  (4, 2, 'led_to'),      -- decision "ship v2" -> Outage-17
  (2, 3, 'caused');      -- Outage-17 -> follow-up meeting

SELECT a.label AS from_edge, l.kind, b.label AS to_edge
FROM hyperedge_link l
JOIN hyperedge a ON a.id = l.from_id
JOIN hyperedge b ON b.id = l.to_id;

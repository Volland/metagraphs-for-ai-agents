CREATE TABLE nodeset (
  id    INTEGER PRIMARY KEY,
  label TEXT
) STRICT;
CREATE TABLE nodeset_member (
  nodeset_id INTEGER NOT NULL REFERENCES nodeset(id),
  node_id    INTEGER NOT NULL REFERENCES node(id),
  PRIMARY KEY (nodeset_id, node_id)
) STRICT, WITHOUT ROWID;
CREATE TABLE directed_hyperedge (
  id       INTEGER PRIMARY KEY,
  kind     TEXT NOT NULL,
  tail_set INTEGER NOT NULL REFERENCES nodeset(id),
  head_set INTEGER NOT NULL REFERENCES nodeset(id)
) STRICT;

INSERT INTO nodeset VALUES (1, 'Atlas core team'), (2, 'Atlas v2');
INSERT INTO nodeset_member VALUES (1, 1), (1, 2), (1, 3), (2, 6);
INSERT INTO directed_hyperedge VALUES
  (1, 'decided',  1, 2),     -- {Alice, Bob, Carol} -> {Atlas v2}
  (2, 'reaffirmed', 1, 2);   -- the same two sets, reused

SELECT d.kind,
       (SELECT string_agg(n.name, ', ' ORDER BY n.id) FROM nodeset_member m
        JOIN node n ON n.id = m.node_id WHERE m.nodeset_id = d.tail_set) AS tail,
       (SELECT string_agg(n.name, ', ' ORDER BY n.id) FROM nodeset_member m
        JOIN node n ON n.id = m.node_id WHERE m.nodeset_id = d.head_set) AS head
FROM directed_hyperedge AS d;

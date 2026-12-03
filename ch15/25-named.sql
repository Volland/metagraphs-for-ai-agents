CREATE TABLE named_graph (
  id        INTEGER PRIMARY KEY,
  name      TEXT NOT NULL,
  kind      TEXT,                          -- episodic, semantic, procedural
  parent_id INTEGER REFERENCES named_graph(id)
) STRICT;
CREATE TABLE quad (
  id        INTEGER PRIMARY KEY,
  subject   INTEGER NOT NULL,
  predicate TEXT NOT NULL,
  object    INTEGER NOT NULL,
  graph_id  INTEGER NOT NULL REFERENCES named_graph(id)
) STRICT;

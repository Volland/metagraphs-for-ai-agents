PRAGMA foreign_keys = ON;

CREATE TABLE node (
  id    INTEGER PRIMARY KEY,
  kind  TEXT NOT NULL,                 -- person, room, project, release
  name  TEXT NOT NULL UNIQUE,
  props TEXT CHECK (props IS NULL OR json_valid(props))
) STRICT;

CREATE TABLE hyperedge (
  id        INTEGER PRIMARY KEY,
  kind      TEXT NOT NULL,             -- meeting, incident
  label     TEXT NOT NULL,
  starts_at TEXT,                      -- ISO-8601
  ends_at   TEXT,
  props     TEXT CHECK (props IS NULL OR json_valid(props))
) STRICT;

CREATE TABLE incidence (
  hyperedge_id INTEGER NOT NULL REFERENCES hyperedge(id) ON DELETE CASCADE,
  node_id      INTEGER NOT NULL REFERENCES node(id),
  role         TEXT NOT NULL,          -- organizer, attendee, venue, topic, ...
  PRIMARY KEY (hyperedge_id, node_id)
) STRICT, WITHOUT ROWID;

CREATE INDEX incidence_by_node ON incidence(node_id, hyperedge_id);

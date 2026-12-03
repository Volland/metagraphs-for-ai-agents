PRAGMA foreign_keys = ON;
DROP TABLE IF EXISTS member;
DROP TABLE IF EXISTS element;

CREATE TABLE element (
  id        INTEGER PRIMARY KEY,
  kind      TEXT NOT NULL
            CHECK (kind IN ('vertex', 'edge', 'metavertex', 'metaedge')),
  type      TEXT NOT NULL,           -- person, meeting, caused, ...
  label     TEXT NOT NULL,
  starts_at TEXT,
  props     TEXT CHECK (props IS NULL OR json_valid(props))
) STRICT;

CREATE TABLE member (
  container_id INTEGER NOT NULL REFERENCES element(id) ON DELETE CASCADE,
  member_id    INTEGER NOT NULL REFERENCES element(id),
  role         TEXT NOT NULL,
  PRIMARY KEY (container_id, member_id, role),
  CHECK (container_id <> member_id)
) STRICT, WITHOUT ROWID;

CREATE INDEX member_reverse ON member(member_id, container_id);

CREATE TRIGGER vertex_has_no_members BEFORE INSERT ON member
WHEN (SELECT kind FROM element WHERE id = NEW.container_id) = 'vertex'
BEGIN
  SELECT RAISE(ABORT, 'a vertex cannot contain elements');
END;

CREATE TRIGGER metaedge_roles BEFORE INSERT ON member
WHEN (SELECT kind FROM element WHERE id = NEW.container_id) = 'metaedge'
 AND NEW.role NOT IN ('from', 'to')
BEGIN
  SELECT RAISE(ABORT, 'metaedge members are from/to');
END;

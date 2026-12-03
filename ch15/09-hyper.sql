ALTER TABLE hyperedge ADD COLUMN sealed INTEGER NOT NULL DEFAULT 0
  CHECK (sealed IN (0, 1));
ALTER TABLE hyperedge ADD COLUMN arity INTEGER CHECK (arity >= 2);
ALTER TABLE hyperedge ADD COLUMN member_key TEXT;

-- one hyperedge per (kind, member set)
CREATE UNIQUE INDEX hyperedge_member_set
  ON hyperedge(kind, member_key) WHERE member_key IS NOT NULL;

-- sealing computes arity and the canonical key once
CREATE TRIGGER hyperedge_seal AFTER UPDATE OF sealed ON hyperedge
WHEN OLD.sealed = 0 AND NEW.sealed = 1
BEGIN
  UPDATE hyperedge SET
    arity      = (SELECT count(*) FROM incidence WHERE hyperedge_id = NEW.id),
    member_key = (SELECT string_agg(node_id, ',' ORDER BY node_id)
                  FROM incidence WHERE hyperedge_id = NEW.id)
  WHERE id = NEW.id;
END;

-- a sealed hyperedge's member set is frozen
CREATE TRIGGER incidence_frozen BEFORE INSERT ON incidence
WHEN (SELECT sealed FROM hyperedge WHERE id = NEW.hyperedge_id) = 1
BEGIN
  SELECT RAISE(ABORT, 'hyperedge is sealed');
END;
CREATE TRIGGER incidence_frozen_del BEFORE DELETE ON incidence
WHEN (SELECT sealed FROM hyperedge WHERE id = OLD.hyperedge_id) = 1
BEGIN
  SELECT RAISE(ABORT, 'hyperedge is sealed');
END;

UPDATE hyperedge SET sealed = 1;
SELECT id, kind, arity, member_key FROM hyperedge;

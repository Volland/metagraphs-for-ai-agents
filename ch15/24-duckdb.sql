INSTALL duckpgq FROM community;  LOAD duckpgq;
INSTALL sqlite;  ATTACH 'memory.db' AS lite (TYPE sqlite);
CREATE TABLE element AS SELECT * FROM lite.element;
CREATE TABLE member  AS SELECT * FROM lite.member;

CREATE PROPERTY GRAPH memory
  VERTEX TABLES (element)
  EDGE TABLES (
    member SOURCE KEY (container_id) REFERENCES element (id)
           DESTINATION KEY (member_id) REFERENCES element (id)
  );

WITH g AS (
  FROM GRAPH_TABLE (memory
    MATCH p = ANY SHORTEST
          (h:element WHERE h.label = 'Atlas history')
          -[m:member]->{1,4}
          (x:element WHERE x.label = 'Bob')
    COLUMNS (path_length(p) AS hops, vertices(p) AS via)
  )
),
names AS (SELECT list(label ORDER BY rowid) AS l FROM element)
SELECT hops, list_transform(via, v -> names.l[v + 1]) AS path
FROM g, names;

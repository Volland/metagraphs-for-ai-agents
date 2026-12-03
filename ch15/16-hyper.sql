CREATE INDEX hyperedge_outcome ON hyperedge(props ->> '$.outcome');
EXPLAIN QUERY PLAN
SELECT id FROM hyperedge WHERE props ->> '$.outcome' = 'ship v2';

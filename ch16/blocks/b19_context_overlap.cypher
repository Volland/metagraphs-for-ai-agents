MATCH (c1:Context)<-[:InContext]-(e)-[:InContext]->(c2:Context)
WHERE c1.id < c2.id
RETURN c1.title AS context_1, c2.title AS context_2, e.id AS shared_edge;

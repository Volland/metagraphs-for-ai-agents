INSTALL vector; LOAD vector;
ALTER TABLE Context ADD embedding FLOAT[3];
MATCH (c:Context {id: 'rollout'})  SET c.embedding = [0.9, 0.1, 0.0];
MATCH (c:Context {id: 'review'})   SET c.embedding = [0.2, 0.9, 0.1];
MATCH (c:Context {id: 'lesson-1'}) SET c.embedding = [0.6, 0.6, 0.2];
CALL CREATE_VECTOR_INDEX('Context', 'context_vec', 'embedding');
CALL QUERY_VECTOR_INDEX('Context', 'context_vec', [0.3, 0.9, 0.0], 2)
RETURN node.id AS context, round(distance, 3) AS distance
ORDER BY distance;

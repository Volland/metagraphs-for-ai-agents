INSTALL fts; LOAD fts;
CALL CREATE_FTS_INDEX('Context', 'context_fts', ['title']);
CALL QUERY_FTS_INDEX('Context', 'context_fts', 'outage incidents')
RETURN node.id AS context, round(score, 3) AS score
ORDER BY score DESC;

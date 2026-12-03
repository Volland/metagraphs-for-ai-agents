MATCH (p:Person)-[:IncidentTo]->(e)-[:InContext]->(c:Context)
RETURN c.title AS context, list_sort(collect(DISTINCT p.name)) AS people
ORDER BY context;

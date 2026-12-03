MATCH (a)-[c:Caused]->(b)
OPTIONAL MATCH (a)<-[:IncidentTo]-(x)-[:IncidentTo]->(b)
RETURN a.id AS cause, b.id AS effect, c.confidence AS conf, c.asserted_by AS by,
       list_sort(collect(x.name)) AS shared_members
ORDER BY cause;

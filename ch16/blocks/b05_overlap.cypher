MATCH (m1:Meeting {id: 'm1'})<-[:IncidentTo]-(x)-[:IncidentTo]->(e)
WHERE e.id <> 'm1'
RETURN e.id AS edge, count(x) AS shared, list_sort(collect(x.name)) AS via
ORDER BY shared DESC, edge;

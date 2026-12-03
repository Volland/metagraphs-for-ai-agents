MATCH (p:Person {name: 'Carol'}), (o:Incident {id: 'o17'})
CREATE (p)-[:IncidentTo]->(o);
MATCH (x)-[r:IncidentTo]->(e) WHERE r.role IS NULL
RETURN x.name AS member, e.id AS edge;

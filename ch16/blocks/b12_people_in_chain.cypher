MATCH (e)-[:Caused*0..5]->(:Meeting {id: 'm2'})
MATCH (p:Person)-[r:IncidentTo]->(e)
RETURN p.name AS person, list_sort(collect(e.id + ':' + r.role)) AS involvement
ORDER BY person;

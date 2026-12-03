MATCH (x)-[r:IncidentTo]->(m:Meeting {id: 'm1'})
RETURN label(x) AS kind, x.name AS member, r.role AS role
ORDER BY kind, member;

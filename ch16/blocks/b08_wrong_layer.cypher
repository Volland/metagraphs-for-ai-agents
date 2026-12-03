MATCH (d:Decision {id: 'd1'}), (m:Meeting {id: 'm1'})
CREATE (d)-[:IncidentTo {role: 'part'}]->(m);

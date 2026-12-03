MATCH (d:Decision {id: 'd1'}), (r:Room {name: 'Room A'})
CREATE (d)-[:IncidentTo {role: 'venue'}]->(r);

BEGIN TRANSACTION;
CREATE (:Person {name: 'Dave'});
MATCH (p:Person {name: 'Dave'}), (m:Meeting {id: 'm2'})
CREATE (p)-[:IncidentTo {role: 'attendee'}]->(m);
ROLLBACK;
MATCH (p:Person) RETURN count(p) AS people;

MATCH (:Person {name: 'Carol'})-[r:IncidentTo]->(:Incident {id: 'o17'}) DELETE r;
CREATE NODE TABLE Participation(id STRING PRIMARY KEY, confidence DOUBLE, source STRING);
CREATE REL TABLE ByWhom(FROM Participation TO Person, role STRING);
CREATE REL TABLE InEdge(FROM Participation TO Meeting, FROM Participation TO Incident);
CREATE (:Participation {id: 'pt1', confidence: 0.5, source: 'chat log'});
MATCH (pt:Participation {id: 'pt1'}), (p:Person {name: 'Carol'}), (o:Incident {id: 'o17'})
CREATE (pt)-[:ByWhom {role: 'responder'}]->(p), (pt)-[:InEdge]->(o);
MATCH (p:Person)<-[b:ByWhom]-(pt:Participation)-[:InEdge]->(e)
WHERE pt.confidence >= 0.5
RETURN p.name AS person, b.role AS role, e.id AS edge, pt.confidence AS conf, pt.source AS source;

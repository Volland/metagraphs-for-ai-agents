CREATE REL TABLE PartOf(FROM Decision TO Meeting);
CREATE REL TABLE Caused(
    FROM Decision TO Incident, FROM Incident TO Meeting,
    confidence DOUBLE, asserted_by STRING
);
MATCH (d:Decision {id: 'd1'}), (m:Meeting {id: 'm1'})
CREATE (d)-[:PartOf]->(m);
MATCH (d:Decision {id: 'd1'}), (o:Incident {id: 'o17'})
CREATE (d)-[:Caused {confidence: 0.6, asserted_by: 'Carol'}]->(o);
MATCH (o:Incident {id: 'o17'}), (m:Meeting {id: 'm2'})
CREATE (o)-[:Caused {confidence: 0.95, asserted_by: 'Alice'}]->(m);

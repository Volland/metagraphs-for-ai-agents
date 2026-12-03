// N-layer: entities
CREATE NODE TABLE Person(name STRING PRIMARY KEY);
CREATE NODE TABLE Room(name STRING PRIMARY KEY);
CREATE NODE TABLE Project(name STRING PRIMARY KEY);
CREATE NODE TABLE Release(name STRING PRIMARY KEY);

// E-layer: hyperedges stored as nodes, with typed properties
CREATE NODE TABLE Meeting(id STRING PRIMARY KEY, title STRING, held_on DATE);
CREATE NODE TABLE Decision(id STRING PRIMARY KEY, action STRING, decided_at TIMESTAMP);
CREATE NODE TABLE Incident(id STRING PRIMARY KEY, severity STRING, started_at TIMESTAMP);

// Incidence: one REL table, many FROM/TO pairs, always N -> E
CREATE REL TABLE IncidentTo(
    FROM Person TO Meeting, FROM Room TO Meeting, FROM Project TO Meeting,
    FROM Person TO Decision, FROM Release TO Decision,
    FROM Person TO Incident, FROM Release TO Incident,
    role STRING
);

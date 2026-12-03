COPY (MATCH (x)-[r:IncidentTo]->(e) RETURN label(x) AS kind, x.name AS member,
      label(e) AS edge_kind, e.id AS edge, r.role AS role)
TO 'data/incidence.parquet';
LOAD FROM 'data/incidence.parquet'
WHERE edge_kind = 'Incident'
RETURN *;

MATCH p = (:Person {name: 'Alice'})-[:IncidentTo* ACYCLIC 1..4]-(y)
WITH label(y) AS kind, length(p) AS hops
RETURN kind, list_sort(collect(DISTINCT hops)) AS path_lengths
ORDER BY kind;

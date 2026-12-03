MATCH p = (:Person {name: 'Alice'})-[:IncidentTo* ALL SHORTEST 1..6]-(:Incident {id: 'o17'})
WITH length(p) AS hops, list_transform(nodes(p), n -> coalesce(n.name, n.id)) AS path
RETURN hops, path
ORDER BY list_element(path, 2), list_element(path, 3);

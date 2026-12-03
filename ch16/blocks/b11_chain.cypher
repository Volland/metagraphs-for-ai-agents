MATCH p = (start)-[:Caused*1..5]->(:Meeting {id: 'm2'})
WHERE NOT EXISTS { MATCH ()-[:Caused]->(start) }
OPTIONAL MATCH (start)-[:PartOf]->(within:Meeting)
RETURN within.id AS taken_in, list_transform(nodes(p), n -> n.id) AS chain,
       list_reduce(list_transform(rels(p), r -> r.confidence), (a, b) -> a * b) AS joint_confidence;

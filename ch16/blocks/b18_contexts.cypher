// S-layer: contexts that group edge-nodes
CREATE NODE TABLE Context(id STRING PRIMARY KEY, kind STRING, title STRING);
CREATE REL TABLE InContext(
    FROM Meeting TO Context, FROM Decision TO Context, FROM Incident TO Context,
    role STRING
);
CREATE REL TABLE ContextLink(FROM Context TO Context, relation STRING);

CREATE (:Context {id: 'rollout', kind: 'episode', title: 'Atlas v2 rollout'}),
       (:Context {id: 'review',  kind: 'episode', title: 'Outage-17 review'});
MATCH (m1:Meeting {id: 'm1'}), (d1:Decision {id: 'd1'}), (o17:Incident {id: 'o17'}),
      (m2:Meeting {id: 'm2'}), (r:Context {id: 'rollout'}), (s:Context {id: 'review'})
CREATE (m1)-[:InContext {role: 'trigger'}]->(r),
       (d1)-[:InContext {role: 'outcome'}]->(r),
       (o17)-[:InContext {role: 'consequence'}]->(r),
       (o17)-[:InContext {role: 'trigger'}]->(s),
       (m2)-[:InContext {role: 'outcome'}]->(s),
       (s)-[:ContextLink {relation: 'follows_up'}]->(r);

CREATE (:Context {id: 'lesson-1', kind: 'semantic',
                  title: 'Releases shipped without a canary precede incidents'});
MATCH (d:Decision {id: 'd1'}), (s:Context {id: 'lesson-1'})
CREATE (d)-[:InContext {role: 'instance_of'}]->(s);
MATCH (s:Context {id: 'lesson-1'}), (e:Context {id: 'rollout'})
CREATE (s)-[:ContextLink {relation: 'generalizes'}]->(e);
MATCH (s:Context {kind: 'semantic'})<-[:InContext {role: 'instance_of'}]-(e)
      -[:InContext]->(ep:Context {kind: 'episode'})
RETURN s.title AS lesson, e.id AS evidence, ep.title AS episode;

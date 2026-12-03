CREATE NODE TABLE Agent(name STRING PRIMARY KEY);
CREATE NODE TABLE Tool(name STRING PRIMARY KEY);
CREATE NODE TABLE Resource(uri STRING PRIMARY KEY, kind STRING);
CREATE NODE TABLE ToolCall(id STRING PRIMARY KEY, at TIMESTAMP, status STRING);
CREATE REL TABLE CallArg(
    FROM Agent TO ToolCall, FROM Tool TO ToolCall, FROM Resource TO ToolCall,
    role STRING
);
CREATE REL TABLE Triggered(FROM ToolCall TO ToolCall);

CREATE (:Agent {name: 'Searcher'}), (:Tool {name: 'web_search'}), (:Tool {name: 'fetch'}),
       (:Resource {uri: 'query:metagraph memory', kind: 'query'}),
       (:Resource {uri: 'arxiv:2309.02427', kind: 'page'}),
       (:ToolCall {id: 'tc1', at: timestamp('2026-03-02 10:00:00'), status: 'ok'}),
       (:ToolCall {id: 'tc2', at: timestamp('2026-03-02 10:00:05'), status: 'ok'});
MATCH (a:Agent {name: 'Searcher'}), (t:Tool {name: 'web_search'}),
      (q:Resource {uri: 'query:metagraph memory'}),
      (r:Resource {uri: 'arxiv:2309.02427'}), (c:ToolCall {id: 'tc1'})
CREATE (a)-[:CallArg {role: 'caller'}]->(c), (t)-[:CallArg {role: 'tool'}]->(c),
       (q)-[:CallArg {role: 'input'}]->(c), (r)-[:CallArg {role: 'output'}]->(c);
MATCH (a:Agent {name: 'Searcher'}), (t:Tool {name: 'fetch'}),
      (r:Resource {uri: 'arxiv:2309.02427'}),
      (c1:ToolCall {id: 'tc1'}), (c2:ToolCall {id: 'tc2'})
CREATE (a)-[:CallArg {role: 'caller'}]->(c2), (t)-[:CallArg {role: 'tool'}]->(c2),
       (r)-[:CallArg {role: 'input'}]->(c2), (c1)-[:Triggered]->(c2);
MATCH (:Agent {name: 'Searcher'})-[:CallArg {role: 'caller'}]->(c:ToolCall)
MATCH (x)-[r:CallArg]->(c)
WHERE r.role <> 'caller'
RETURN c.id AS call, r.role AS role, label(x) AS kind, coalesce(x.name, x.uri) AS arg
ORDER BY call, role;

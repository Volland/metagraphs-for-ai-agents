# Chapter 19: edges cannot be endpoints; gradual reification (phases 2 and 3). Run after l1.py.
import real_ladybug as lb
db = lb.Database("lbdb1"); c = lb.Connection(db)
def q(s, show=True):
    try:
        r = c.execute(s)
    except Exception as e:
        print("ERROR:", e); return
    if show:
        print("cols:", r.get_column_names())
        while r.has_next(): print(r.get_next())
print("== edge as endpoint")
q("CREATE REL TABLE DISPUTES(FROM Person TO CAUSED, reason STRING)", False)
q("MATCH (o:Incident)-[k:CAUSED]->(m:Meeting), (c:Person {name:'Carol'}) CREATE (c)-[:DISPUTES]->(k)", False)
print("== reify")
for s in ["CREATE NODE TABLE Causation(id STRING PRIMARY KEY, assertedBy STRING, confidence DOUBLE)",
 "CREATE REL TABLE CAUSE(FROM Causation TO Incident)",
 "CREATE REL TABLE EFFECT(FROM Causation TO Meeting)",
 "CREATE REL TABLE DISPUTES(FROM Person TO Causation, reason STRING)"]:
    q(s, False)
q("""MATCH (o:Incident)-[k:CAUSED]->(m:Meeting)
CREATE (x:Causation {id: o.id + '->' + m.id, assertedBy: k.assertedBy, confidence: k.confidence}),
       (x)-[:CAUSE]->(o), (x)-[:EFFECT]->(m)""", False)
q("""MATCH (x:Causation {id:'Outage-17->m2'}), (c:Person {name:'Carol'})
CREATE (c)-[:DISPUTES {reason:'m2 was already scheduled'}]->(x)""", False)
q("""MATCH (critic:Person)-[d:DISPUTES]->(x:Causation)-[:CAUSE]->(o:Incident),
      (x)-[:EFFECT]->(m:Meeting)
RETURN o.id AS cause, m.id AS effect, x.assertedBy AS claimant,
       critic.name AS critic, d.reason AS why""")

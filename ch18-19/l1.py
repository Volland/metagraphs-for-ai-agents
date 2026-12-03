# Chapter 19: the meeting as a property graph in LadybugDB 0.15 (real_ladybug 0.15.3).
# Creates ./lbdb1 (deleted first); l2.py and l3.py continue on it.
import real_ladybug as lb, shutil, os
shutil.rmtree("lbdb1", ignore_errors=True)
if os.path.exists("lbdb1"): os.remove("lbdb1")
db = lb.Database("lbdb1"); c = lb.Connection(db)
def q(s, show=True):
    r = c.execute(s)
    if show:
        print("cols:", r.get_column_names())
        while r.has_next(): print(r.get_next())
for s in [
 "CREATE NODE TABLE Person(name STRING PRIMARY KEY)",
 "CREATE NODE TABLE Meeting(id STRING PRIMARY KEY, date DATE, topic STRING)",
 "CREATE NODE TABLE Incident(id STRING PRIMARY KEY)",
 "CREATE NODE TABLE Release(name STRING PRIMARY KEY)",
 "CREATE REL TABLE ATTENDED(FROM Person TO Meeting, source STRING, confidence DOUBLE)",
 "CREATE REL TABLE AFFECTED(FROM Incident TO Release)",
 "CREATE REL TABLE CAUSED(FROM Incident TO Meeting, assertedBy STRING, confidence DOUBLE)",
]: q(s, False)
q("""CREATE (:Person {name:'Alice'}), (:Person {name:'Bob'}), (:Person {name:'Carol'}),
       (:Meeting {id:'m1', date: date('2026-03-02'), topic:'Project Atlas'}),
       (:Meeting {id:'m2', date: date('2026-03-10'), topic:'Project Atlas'}),
       (:Incident {id:'Outage-17'}), (:Release {name:'Atlas v2'})""", False)
q("""MATCH (p:Person), (m:Meeting {id:'m1'}) WHERE p.name IN ['Alice','Bob']
CREATE (p)-[:ATTENDED {source:'minutes', confidence:0.95}]->(m)""", False)
q("""MATCH (c:Person {name:'Carol'}), (m:Meeting {id:'m1'})
CREATE (c)-[:ATTENDED {source:'calendar', confidence:0.7}]->(m),
       (c)-[:ATTENDED {source:'chat',     confidence:0.5}]->(m)""", False)
q("""MATCH (o:Incident {id:'Outage-17'}), (r:Release {name:'Atlas v2'})
CREATE (o)-[:AFFECTED]->(r)""", False)
q("""MATCH (o:Incident {id:'Outage-17'}), (m:Meeting {id:'m2'})
CREATE (o)-[:CAUSED {assertedBy:'Alice', confidence:0.95}]->(m)""", False)
print("== parallel edges")
q("""MATCH (p:Person {name:'Carol'})-[a:ATTENDED]->(m:Meeting {id:'m1'})
RETURN id(a) AS edge, a.source, a.confidence ORDER BY a.confidence""")
print("== attendees >=0.9")
q("""MATCH (p:Person)-[a:ATTENDED]->(m:Meeting {id:'m1'})
WHERE a.confidence >= 0.9
RETURN DISTINCT p.name ORDER BY p.name""")

# Chapter 19: containers as nodes with CONTAINS edges (phase 4). Run after l1.py and l2.py.
import real_ladybug as lb
db = lb.Database("lbdb1"); c = lb.Connection(db)
def q(s, show=True):
    r = c.execute(s)
    if show:
        print("cols:", r.get_column_names())
        while r.has_next(): print(r.get_next())
q("CREATE NODE TABLE Episode(id STRING PRIMARY KEY)", False)
q("""CREATE REL TABLE CONTAINS(FROM Episode TO Episode, FROM Episode TO Meeting,
                          FROM Episode TO Incident, FROM Episode TO Causation)""", False)
q("CREATE (:Episode {id:'Atlas history'}), (:Episode {id:'Outage-17 review'})", False)
q("""MATCH (h:Episode {id:'Atlas history'}), (r:Episode {id:'Outage-17 review'}),
      (m1:Meeting {id:'m1'}), (m2:Meeting {id:'m2'}),
      (o:Incident {id:'Outage-17'}), (x:Causation {id:'Outage-17->m2'})
CREATE (h)-[:CONTAINS]->(r), (h)-[:CONTAINS]->(m1),
       (r)-[:CONTAINS]->(o), (r)-[:CONTAINS]->(m2), (r)-[:CONTAINS]->(x)""", False)
q("""MATCH p = (:Episode {id:'Atlas history'})-[:CONTAINS*1..3]->(x)
RETURN length(p) AS depth, label(x) AS kind, x.id AS element
ORDER BY depth, kind, element""")

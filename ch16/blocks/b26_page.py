import real_ladybug as lb
from tab import show

conn = lb.Connection(lb.Database("ch16.lbdb"))
show(conn,
     "MATCH (x)-[r:IncidentTo]->(:Meeting {id: $id}) "
     "RETURN x.name AS member ORDER BY member SKIP $offset LIMIT $size",
     {"id": "m1", "offset": 2, "size": 2})

import pyoxigraph as ox
P = "PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>\nPREFIX ex: <http://example.org/>\nPREFIX stmt: <urn:tiramemsu:stmt:>\n"
tests = {
 "reifier chain": P + "stmt:2 rdf:reifies <<( stmt:1 ex:distanceKm 655 )>> .\nstmt:1 rdf:reifies <<( ex:FRA ex:route ex:LHR )>> .",
 "reifier cycle": P + "stmt:4 rdf:reifies <<( stmt:5 ex:supports ex:x )>> .\nstmt:5 rdf:reifies <<( stmt:4 ex:supports ex:y )>> .",
 "reifier dangling": P + "stmt:2 rdf:reifies <<( stmt:99 ex:source ex:rumor )>> .",
 "nested object": P + "stmt:5 rdf:reifies <<( ex:alice ex:booked <<( ex:FRA ex:route ex:LHR )>> )>> .",
 "nested subject": P + "stmt:2 rdf:reifies <<( <<( ex:FRA ex:route ex:LHR )>> ex:distanceKm 655 )>> .",
}
for k, t in tests.items():
    try:
        n = len(list(ox.parse(t, format=ox.RdfFormat.TURTLE)))
        print(f"{k}: parsed, {n} triples")
    except Exception as e:
        print(f"{k}: REJECTED: {str(e).splitlines()[0][:110]}")

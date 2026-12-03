import pyoxigraph as ox

P = ("PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>\n"
     "PREFIX ex: <http://example.org/>\nPREFIX stmt: <urn:tiramemsu:stmt:>\n")
tests = {
  "reifier cycle":   "stmt:4 rdf:reifies <<( stmt:5 ex:supports ex:x )>> .\n"
                     "stmt:5 rdf:reifies <<( stmt:4 ex:supports ex:y )>> .",
  "reifier dangling": "stmt:2 rdf:reifies <<( stmt:99 ex:source ex:rumor )>> .",
  "nested subject":  "stmt:2 rdf:reifies <<( <<( ex:FRA ex:route ex:LHR )>> ex:distanceKm 655 )>> .",
}
for name, body in tests.items():
    try:
        n = len(list(ox.parse(P + body, format=ox.RdfFormat.TURTLE)))
        print(f"{name}: parsed, {n} triples")
    except SyntaxError:
        print(f"{name}: REJECTED")

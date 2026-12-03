"""Query the team memory's RDF 1.2 statement-graph export in Oxigraph.

  tm export team.db --format sg-nt12 -o team.nt
  python3 ch08/rdf12.py team.nt
"""
import sys
import pyoxigraph as ox

store = ox.Store()
store.load(path=sys.argv[1], format=ox.RdfFormat.N_TRIPLES)
QUERY = """
PREFIX v:   <urn:tiramemsu:v:>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
SELECT ?w ?verdict ?s ?p ?o WHERE {
  v:planner v:trusts ?a ~ ?tr .
  ?tr v:weight ?w .
  ?a v:verdict ?verdict ; rdf:reifies ?t1 .
  BIND(OBJECT(?t1) AS ?claim)
  ?claim rdf:reifies ?t2 .
  BIND(SUBJECT(?t2) AS ?s) BIND(PREDICATE(?t2) AS ?p) BIND(OBJECT(?t2) AS ?o)
}"""
for row in store.query(QUERY):
    print(*row)

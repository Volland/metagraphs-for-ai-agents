#!/bin/sh
# Chapter 6, "The Metagraph Containers in Practice", and Appendix B.6 (mg.db).
# Usage: TM=/path/to/tm sh ch06/mg.sh NEW_DATABASE_PATH   (tm 0.13.0)
set -u
TM=${TM:-tm}
DB=${1:-mg.db}
if [ -e "$DB" ]; then echo "Refusing to overwrite existing database: $DB" >&2; exit 1; fi
"$TM" create "$DB"
q(){ echo "=== $1"; "$TM" query "$DB" --sparql "$1"; }
c(){ echo "=== $1"; "$TM" query "$DB" --cypher "$1"; }
q 'INSERT DATA { v:alice v:booked v:FRA_LHR . }'
q 'INSERT DATA { GRAPH <urn:tiramemsu:stmt:1> { v:fareY v:allows v:freeRebooking . v:bag1 v:weightKg 23 . } }'
q 'SELECT ?s ?p ?o WHERE { v:alice v:booked ?r ~ ?e . GRAPH ?e { ?s ?p ?o } }'
q 'INSERT DATA { GRAPH v:teamA { v:alice v:owns v:billing } GRAPH v:teamB { v:bob v:owns v:search } GRAPH v:teamC { v:carol v:owns v:ads } v:teamA v:within v:payments . v:payments v:within v:org . v:teamB v:within v:org . }'
q 'SELECT ?g ?who ?svc WHERE { ?g v:within* v:org . GRAPH ?g { ?who v:owns ?svc } }'
c 'MATCH (a)-[r:owns]->(b), (r)-[:`sys:inGraph`]->(g)-[:within*0..]->(top {`@id`: "v:org"}) RETURN DISTINCT g, a, b'
q 'INSERT { GRAPH v:episode1 { ?s v:owns ?o } . v:episode1 v:summarizes "who owns what" } WHERE { ?s v:owns ?o }'
q 'SELECT ?s ?p ?o WHERE { GRAPH v:episode1 { ?s ?p ?o } }'
q 'SELECT (COUNT(*) AS ?n) WHERE { ?s v:owns ?o ~ ?e }'
q 'DELETE DATA { v:teamB v:within v:org }'
q 'SELECT ?g WHERE { ?g v:within* v:org . GRAPH ?g { ?who v:owns ?svc } }'
"$TM" query "$DB" --as-of 4 --sparql 'SELECT ?g WHERE { ?g v:within* v:org . GRAPH ?g { ?who v:owns ?svc } }'
q 'INSERT DATA { v:alice v:meets v:bob {| v:with v:carol ; v:with v:dave |} }'
q 'SELECT ?a ?b ?x WHERE { ?a v:meets ?b ~ ?e . ?e v:with ?x }'
c 'MATCH (a)-[r:meets]->(b), (r)-[:with]->(x) RETURN a, b, x'
q 'INSERT DATA { v:with sys:subjectType sys:STMT }'
q 'INSERT DATA { v:bob v:with v:carol }'

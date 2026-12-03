#!/bin/sh
# Re-run every query shown in Chapter 8 against a database built by ch08/load_complete.sh
# (or by a later chapter's loader). Usage: sh ch08/queries.sh team.db
set -u
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DB=${1:?Usage: queries.sh DATABASE}
TM=${TM:-tm}; export TM
S() { python3 "$HERE/show.py" "$DB" "$@"; }
echo '## what Chapter 8 added'; "$TM" diff "$DB" 10 21
echo '## opening a task'
S 'SELECT ?s ?p ?o WHERE { ?t v:a2aTaskId "task-7f3a" . GRAPH ?t { ?s ?p ?o } }'
echo '## state as of 13'
S --as-of 13 'SELECT ?st WHERE { ?t v:a2aTaskId "task-7f3a" ; v:state ?st }'
echo '## claim back to tool call'
S 'SELECT ?id ?tool ?server WHERE {
  v:Graphiti v:modelsTimeAs v:bitemporal ~ ?c .
  ?c v:derivedFrom ?art .
  GRAPH ?t { ?ag v:produced ?art . ?ag v:calls ?tool ~ ?call } .
  ?call v:mcpServer ?server .
  ?t v:a2aTaskId ?id
}'
S 'SELECT ?task ?claim WHERE { ?claim v:assertedBy v:analyst ; sys:inGraph ?task }'
echo '## trust chain'
S 'SELECT ?x WHERE { <urn:tiramemsu:stmt:87> sys:object+ ?x }'
S 'SELECT ?w ?verdict ?s ?p ?o WHERE {
  v:planner v:trusts ?a ~ ?tr .
  ?tr v:weight ?w .
  ?a  v:verdict ?verdict ; sys:object ?c .
  ?s ?p ?o ~ ?c
}'
S 'SELECT ?x WHERE { <urn:tiramemsu:stmt:78> (^sys:subject|^sys:object)+ ?x }'

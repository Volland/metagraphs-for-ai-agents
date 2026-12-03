#!/bin/sh
# Re-run every query shown in Chapter 10 against a database built by ch10/load_complete.sh.
# Usage: sh ch10/queries.sh team.db
set -u
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DB=${1:?Usage: queries.sh DATABASE}
TM=${TM:-tm}; export TM
S() { python3 "$HERE/../ch08/show.py" "$DB" "$@"; }
S 'SELECT ?sign ?p (COUNT(*) AS ?links) WHERE { ?p v:sst ?sign . ?s ?p ?o }
   GROUP BY ?sign ?p ORDER BY ?sign ?p'
S 'SELECT ?a ?b ?basis WHERE {
  ?p v:sst 0 .
  ?a ?p ?b ~ ?e .
  ?e v:inGraph v:analysisRun1 ; v:basis ?basis .
}'
S 'SELECT ?x WHERE { v:searchRun1 v:triggered+ ?x }'
python3 "$HERE/sst.py" "$DB"

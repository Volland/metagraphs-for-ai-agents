#!/bin/sh
# Re-run every query and check shown in Chapter 9 against a database built by
# ch09/load_complete.sh. Needs pyshacl and rdflib for the SHACL step.
# Usage: sh ch09/queries.sh team.db
set -u
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DB=${1:?Usage: queries.sh DATABASE}
TM=${TM:-tm}; export TM
S() { python3 "$HERE/../ch08/show.py" "$DB" "$@"; }
echo '## near-decomposability'
S @"$HERE/boundary.rq"
echo '## lab-level and team-level questions'
S 'SELECT (SUM(?cap - ?used) AS ?freeHours) WHERE {
  ?team v:within v:lab ; v:weeklyCapacity ?cap ; v:currentCommitment ?used }'
S 'SELECT ?who WHERE { GRAPH v:researchTeam { ?who v:skill v:graphDatabases } }'
echo '## SHACL over the lab view, as of transaction 23 and now'
T=$(mktemp -d)
"$TM" query "$DB" --as-of 23 --format ntriples --sparql @"$HERE/lab-view.rq" > "$T/lab23.nt"
python3 "$HERE/validate.py" "$T/lab23.nt" "$HERE/shapes.ttl"
"$TM" query "$DB" --format ntriples --sparql @"$HERE/lab-view.rq" > "$T/lab.nt"
python3 "$HERE/validate.py" "$T/lab.nt" "$HERE/shapes.ttl" | head -3
echo '## an enforced rule rejects a second lead (the commit is rolled back)'
"$TM" query "$DB" --sparql 'INSERT DATA { v:researchTeam v:lead v:critic . }'
"$TM" check "$DB" v:teamRules
rm -r "$T"

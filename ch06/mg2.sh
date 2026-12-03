#!/bin/sh
# Chapter 5 (Power Two, Power Four) and Chapter 6, "Containers That Survive the Export" (mg2.db).
# Usage: TM=/path/to/tm sh ch06/mg2.sh NEW_DATABASE_PATH   (tm 0.13.0)
# Set LEANRDF_SG to the leanrdf-sg executable to run the LeanRDF checks as well.
set -eu
TM=${TM:-tm}
DB=${1:-mg2.db}
if [ -e "$DB" ]; then echo "Refusing to overwrite existing database: $DB" >&2; exit 1; fi
"$TM" create "$DB"
q(){ echo "=== $1"; "$TM" query "$DB" --sparql "$1"; }

# Chapter 5, Power Two: memberships with the user predicate v:inGraph
q 'INSERT DATA {
  v:alice v:owns v:billing {| v:inGraph v:teamA |} .
  v:bob   v:owns v:search  {| v:inGraph v:teamB |} .
  v:carol v:owns v:ads     {| v:inGraph v:teamC |} .
  v:teamA v:contains v:alice . v:teamB v:contains v:bob . v:teamC v:contains v:carol .
  v:teamA v:within v:payments . v:payments v:within v:org . v:teamB v:within v:org .
}'
q 'SELECT ?g ?who ?svc WHERE { ?g v:within* v:org . ?who v:owns ?svc ~ ?e . ?e v:inGraph ?g }'
q 'SELECT ?g ?who      WHERE { ?g v:within* v:org ; v:contains ?who }'

# Chapter 6: the export carries the v:inGraph memberships (run before the enclose below)
OUT=${DB%.db}.nt
"$TM" export "$DB" --format sg-nt12 > "$OUT"
echo "=== grep inGraph $OUT"
grep inGraph "$OUT" | sort
if [ -n "${LEANRDF_SG:-}" ]; then
  J=${DB%.db}.jsonl
  "$LEANRDF_SG" decode "$OUT" > "$J" && "$LEANRDF_SG" check "$J"
  "$LEANRDF_SG" kernel "$J"
  "$LEANRDF_SG" export "$J" | diff - "$OUT" && echo BYTE-IDENTICAL
fi

# Chapter 5, Power Four: enclose (memberships, then a summary) and expand
q 'INSERT { ?e v:inGraph v:episode1 } WHERE { ?s v:owns ?o ~ ?e }'
q 'INSERT { v:episode1 v:serviceCount ?n ; v:owners ?who } WHERE {
  SELECT (COUNT(?e) AS ?n) (GROUP_CONCAT(STR(?s); separator=", ") AS ?who)
  WHERE { ?s v:owns ?o ~ ?e . ?e v:inGraph v:episode1 } }'
q 'SELECT ?p ?o WHERE { v:episode1 ?p ?o }'
q 'SELECT ?s ?p ?o WHERE { ?e v:inGraph v:episode1 . ?s ?p ?o ~ ?e }'
q 'SELECT (COUNT(*) AS ?n) WHERE { ?s v:owns ?o ~ ?e }'

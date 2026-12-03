#!/bin/sh
# Complete Chapter 6 travel fixture, transactions 1–11. Never replaces an existing DB.
set -eu
TM=${TM:-tm}   # the Tiramemsu 0.13.0 CLI: cargo install tiramemsu-cli --version 0.13.0 --locked
DB=${1:?Usage: load_complete.sh NEW_DATABASE_PATH}
if [ -e "$DB" ]; then
  echo "Refusing to overwrite existing database: $DB" >&2
  exit 1
fi
VERSION=$("$TM" --version)
if [ "$VERSION" != "tm 0.13.0" ]; then
  echo "Expected tm 0.13.0, got $VERSION" >&2
  exit 1
fi
echo "$VERSION"
"$TM" create "$DB"
q() { "$TM" query "$DB" --sparql "$1"; }
S='<urn:tiramemsu:stmt:'
for q in \
  "v:FRA v:route v:LHR" \
  "${S}1> v:distanceKm 655" \
  "${S}2> v:source v:atlas" \
  "${S}3> v:confidencePct 90" \
  "v:alice v:booked ${S}1>" \
  "${S}5> v:seat \"12A\"" \
  "${S}5> v:fare 120" \
  "${S}1> v:partOf v:tripPlan" \
  "${S}5> v:partOf v:tripPlan" \
  "${S}1> v:distanceKm 650" \
  "${S}10> v:conflictsWith ${S}2>"
do
  "$TM" query "$DB" --sparql "INSERT DATA { $q . }"
done
"$TM" query "$DB" --sparql 'SELECT ?e ?s ?p ?o WHERE { ?s ?p ?o ~ ?e } ORDER BY ?e'

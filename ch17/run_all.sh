#!/bin/sh
# Replays every TypeQL block of Chapter 17 against a TypeDB 3.5.5 server
# through the console. Files NN-*.tql are the chapter's blocks, in order.
# Usage: TYPEDB_ADDR=127.0.0.1:1729 ./run_all.sh   (user admin/password, no TLS)
# Each step's console output goes to out/<step>.out.
set -u
cd "$(dirname "$0")"
ADDR=${TYPEDB_ADDR:-127.0.0.1:1729}
DB=ch17_meeting
mkdir -p out
run() {  # run NAME SCRIPTFILE
  typedb console --address "$ADDR" --username admin --password password \
    --tls-disabled --diagnostics-disable --script "$2" 2>&1 \
    | sed 's/\x1b\[[0-9;]*m//g' > "out/$1.out"
}
tx() {   # tx NAME KIND DB END FILE...   (END is commit or close)
  name=$1; kind=$2; db=$3; end=$4; shift 4
  s=out/$name.script
  { echo "transaction $kind $db"
    for f in "$@"; do cat "$f"; printf '\nend;\n\n'; done
    echo "$end"; } > "$s"
  run "$name" "$s"
}
db() { printf 'database %s %s\n' "$1" "$2" > out/db.script; run "db-$1-$2" out/db.script; }

for d in $DB ch17_cardtest ch17_kinds; do db delete $d; done
db create $DB

tx s01 schema $DB commit 01-schema.tql
tx w02 write  $DB commit 02-data.tql
tx r03 read   $DB close  03-fetch-m1.tql 07-count-people.tql 08-co-attendees.tql \
                         09-caused-chain.tql 10-earliest-decision.tql
tx e04 write  $DB commit 04-err-two-venues.tql
tx e05 write  $DB commit 05-err-bob-as-venue.tql
tx s06 schema $DB commit 06-plays-card-and-as.tql
tx s11 schema $DB commit 11-attested-define.tql 14-functions.tql
tx w12 write  $DB commit 12-attested-insert.tql
tx r13 read   $DB close  13-attested-query.tql 15-downstream.tql
# The backwards link is inserted, found, and never committed.
tx w16 write  $DB close  16-backwards-insert.tql 17-backwards-query.tql
tx s18 schema $DB commit 18-memory-schema.tql
tx w19 write  $DB commit 19-memory-data.tql
tx r20 read   $DB close  20-memory-query.tql 20b-memory-query-try.tql 21-steps.tql
tx e22 schema $DB commit 22-err-attribute-owns.tql
tx s23 schema $DB commit 23-attendance-define.tql
tx w24 write  $DB commit 24-attendance-insert.tql
tx r25 read   $DB close  25-attendance-query.tql

# The @card default (text only in the chapter), in its own database.
db create ch17_cardtest
tx c1 schema ch17_cardtest commit 00-card-test.tql
tx c2 write  ch17_cardtest commit 00-card-test-insert.tql

# A relation type cannot sub an entity type (DEX29), in its own database.
db create ch17_kinds
tx k1 schema ch17_kinds commit 00-err-relation-sub-entity.tql

for d in $DB ch17_cardtest ch17_kinds; do db delete $d; done
echo "Expected errors in e04 (CNT5), e05 (INF11), e22 (DEX11), c2 (CNT5), k1 (DEX29):"
grep -l -E '\[[A-Z]+[0-9]+\]' out/*.out

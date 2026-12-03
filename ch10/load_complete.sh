#!/bin/sh
# Chapter 10: the research team's memory after Chapter 10.
# Rebuilds Chapter 9's state (transactions 1-26), then declares an SST sign for
# each predicate the retrieval code follows and records the 1 December run as
# typed events (27), with a NEAR judgment scoped to the analysis run (28).
# Never replaces an existing database.
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TM=${TM:-tm}   # the Tiramemsu 0.13.0 CLI: cargo install tiramemsu-cli --version 0.13.0 --locked
export TM
DB=${1:?Usage: load_complete.sh NEW_DATABASE_PATH}
sh "$HERE/../ch09/load_complete.sh" "$DB"
"$TM" query "$DB" --sparql @"$HERE/sst-types.rq"
"$TM" query "$DB" --sparql @"$HERE/near.rq"

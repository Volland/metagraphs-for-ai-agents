#!/bin/sh
# Chapter 11: the research team's memory after Chapter 11 (the complete Part Three state).
# Rebuilds Chapter 10's state (transactions 1-28), then appends the 2 December
# promise record (29-38) and the 1 December promise record used for trust (39).
# Never replaces an existing database.
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TM=${TM:-tm}   # the Tiramemsu 0.13.0 CLI: cargo install tiramemsu-cli --version 0.13.0 --locked
export TM
DB=${1:?Usage: load_complete.sh NEW_DATABASE_PATH}
sh "$HERE/../ch10/load_complete.sh" "$DB"
python3 "$HERE/build.py" "$DB"

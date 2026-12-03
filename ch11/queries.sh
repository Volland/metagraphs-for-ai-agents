#!/bin/sh
# Re-run every query shown in Chapter 11 against a database built by ch11/load_complete.sh.
# Usage: sh ch11/queries.sh team.db
set -u
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DB=${1:?Usage: queries.sh DATABASE}
TM=${TM:-tm}; export TM
S() { python3 "$HERE/../ch08/show.py" "$DB" "$@"; }
S --as-of 38 @"$HERE/outcomes.rq"
S @"$HERE/cascade.rq"
S --as-of 32 @"$HERE/lint.rq"
S --as-of 33 @"$HERE/lint.rq"
python3 "$HERE/stale.py" "$DB"
S @"$HERE/trust.rq"
S @"$HERE/route.rq"

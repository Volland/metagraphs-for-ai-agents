#!/bin/sh
# Chapter 6, "Correcting a Fact Without Losing It": build fix.db with the
# Tiramemsu Rust library (rs/src/main.rs, also Appendix B), then run the
# chapter's queries and the export. Run from the companion repository root:
#   sh ch06/fix.sh
# Requires a Rust toolchain and the tm 0.13.0 CLI (set TM if not on PATH).
set -eu
TM=${TM:-tm}
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if [ -e fix.db ]; then echo "fix.db exists; remove it or run elsewhere" >&2; exit 1; fi
cargo run --quiet --release --manifest-path "$HERE/rs/Cargo.toml"
q(){ echo "=== $*"; "$TM" query fix.db "$@" 2>&1 | sed 's/<urn:tiramemsu:v:\([^>]*\)>/v:\1/g; s/<urn:tiramemsu:stmt:\([0-9]*\)>/stmt:\1/g; s/<urn:tiramemsu:tx:\([0-9]*\)>/tx:\1/g; s/"\([0-9]*\)"^^<http:\/\/www.w3.org\/2001\/XMLSchema#integer>/\1/g'; }
q --history --sparql 'SELECT ?e ?s ?p ?o WHERE { ?s ?p ?o ~ ?e } ORDER BY ?e'
q --sparql 'SELECT ?r ?d ?old WHERE { ?s v:distanceKm ?d ~ ?r . ?r sys:supersedes+ ?old }'
q --history --sparql 'SELECT ?r ?old ?od WHERE { ?s v:distanceKm ?d ~ ?r . ?r sys:supersedes+ ?old . ?x v:distanceKm ?od ~ ?old }'
q --history --sparql 'SELECT ?d ?t ?who ?why WHERE { ?s v:distanceKm ?d ~ ?r . ?r tm:txRetracted ?t . ?t sys:author ?who ; sys:reason ?why }'
q --sparql 'SELECT ?d ?src WHERE { ?s v:distanceKm ?d ~ ?r . ?r v:source ?src }'
q --sparql 'SELECT ?d ?who WHERE { ?s v:distanceKm ?d ~ ?r . ?r tm:txAdded ?t . ?t sys:author ?who }'
"$TM" export fix.db --format sg-nt12 --history | sed 's/<urn:tiramemsu:v:\([^>]*\)>/v:\1/g; s/<urn:tiramemsu:stmt:\([0-9]*\)>/stmt:\1/g; s/<urn:tiramemsu:tm:\([a-zA-Z]*\)>/tm:\1/g' | sort

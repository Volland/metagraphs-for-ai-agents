#!/bin/sh
# Chapter 9: the research team's memory after Chapter 9.
# Rebuilds Chapter 8's state (transactions 1-21), then records the team as a
# holon (22-23), moves internal state into the team's own graph (24), and
# stores and enforces the team's boundary rules (25-26).
# Never replaces an existing database.
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TM=${TM:-tm}   # the Tiramemsu 0.13.0 CLI: cargo install tiramemsu-cli --version 0.13.0 --locked
export TM
DB=${1:?Usage: load_complete.sh NEW_DATABASE_PATH}
sh "$HERE/../ch08/load_complete.sh" "$DB"
q() { "$TM" query "$DB" --sparql "$1"; }

# tx 22: the lab's record of the team: type, lead and members
q 'INSERT DATA {
  v:researchTeam a v:Team ; v:within v:lab ; v:lead v:planner ;
    v:member v:planner, v:searcher, v:analyst, v:critic .
  v:planner a v:Agent . v:searcher a v:Agent . v:analyst a v:Agent . v:critic a v:Agent . }'

# tx 23: the rest of the outside view, a second team, the day's token use,
#        and the inside view: the team's own graph
q 'INSERT {
  v:researchTeam v:owns v:reportService ; v:dependsOn v:opsTeam ;
    v:weeklyCapacity 40 ; v:currentCommitment 35 ; v:dailyTokenBudget 50000 ;
    v:scratchpad "draft outline v3" .
  v:opsTeam a v:Team ; v:within v:lab ; v:lead v:deployer ;
    v:member v:deployer, v:monitor ; v:weeklyCapacity 20 ; v:currentCommitment 12 .
  v:deployer a v:Agent . v:monitor a v:Agent .
  ?t1 v:byTeam v:researchTeam ; v:day "2026-12-01"^^xsd:date ; v:tokens 31000 .
  ?t2 v:byTeam v:researchTeam ; v:day "2026-12-01"^^xsd:date ; v:tokens 24000 .
  GRAPH v:researchTeam {
    v:searcher v:skill v:literatureSearch ; v:capacity 10 .
    v:analyst  v:skill v:claimExtraction, v:graphDatabases ; v:capacity 10 .
    v:critic   v:skill v:citationChecking ; v:capacity 10 .
    v:critic   v:reviews v:analyst .
    ?t2 v:estimatedHours 6 . } }
  WHERE { v:planner v:delegatesTo v:searcher ~ ?t1 .
          v:planner v:delegatesTo v:analyst  ~ ?t2 }'

# tx 24: the scratchpad is internal state: move it into the team's own graph
q 'DELETE DATA { v:researchTeam v:scratchpad "draft outline v3" } ;
   INSERT DATA { GRAPH v:researchTeam { v:researchTeam v:scratchpad "draft outline v3" } }'

# tx 25-26: store the team's boundary rules and enforce them at every commit
"$TM" program put "$DB" v:teamRules "$HERE/team-rules.dl"
"$TM" program enforce "$DB" v:teamRules

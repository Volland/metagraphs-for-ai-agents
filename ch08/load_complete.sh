#!/bin/sh
# Chapter 8: the research team's memory after Chapter 8.
# Rebuilds Chapter 7's fixture (transactions 1-10), then appends the 1 December
# A2A tasks, MCP tool call, claim, assessment and trust (transactions 11-21).
# Never replaces an existing database.
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TM=${TM:-tm}   # the Tiramemsu 0.13.0 CLI: cargo install tiramemsu-cli --version 0.13.0 --locked
export TM
DB=${1:?Usage: load_complete.sh NEW_DATABASE_PATH}
sh "$HERE/../ch07/load_complete.sh" "$DB"
q() { "$TM" query "$DB" --sparql "$1"; }

# tx 11: the A2A task Planner -> Searcher is itself a statement
q 'INSERT DATA { v:planner v:delegatesTo v:searcher
                   {| tm:validFrom "2026-12-01T09:00:00Z"^^xsd:dateTime |} . }'

# tx 12: protocol metadata about the task
q 'INSERT { ?t v:a2aTaskId "task-7f3a" ; v:contextId "ctx-report-42" ; v:state v:working }
   WHERE  { v:planner v:delegatesTo v:searcher ~ ?t }'

# tx 13: the task's contents: a message, an MCP tool call, an artifact
q 'INSERT { GRAPH ?t {
     v:planner  v:says  "Find 2024-2026 papers on graph memory for agents" .
     v:searcher v:calls v:search_papers {| v:mcpServer v:scholar ;
                                           v:query "graph memory agents" ;
                                           v:isError false |} .
     v:searcher v:produced v:paperList . } }
   WHERE  { v:planner v:delegatesTo v:searcher ~ ?t }'

# tx 14: the task completes
q 'DELETE { ?t v:state v:working } INSERT { ?t v:state v:completed }
   WHERE  { v:planner v:delegatesTo v:searcher ~ ?t }'

# tx 15-16: a second task, Planner -> Analyst, holding the Analyst's claim
q 'INSERT DATA { v:planner v:delegatesTo v:analyst {| v:a2aTaskId "task-8b21" ;
                   v:contextId "ctx-report-42" ; v:state v:completed ;
                   tm:validFrom "2026-12-01T10:00:00Z"^^xsd:dateTime |} . }'
q 'INSERT { GRAPH ?t { v:Graphiti v:modelsTimeAs v:bitemporal .
                       v:analyst  v:produced    v:claimTable } }
   WHERE  { v:planner v:delegatesTo v:analyst ~ ?t }'

# tx 17: the claim cites the Searcher's artifact
q 'INSERT { ?c v:derivedFrom v:paperList ; v:assertedBy v:analyst }
   WHERE  { v:Graphiti v:modelsTimeAs v:bitemporal ~ ?c }'

# tx 18-19: the Critic assesses the claim
q 'INSERT { v:critic v:assessed ?c } WHERE { v:Graphiti v:modelsTimeAs v:bitemporal ~ ?c }'
q 'INSERT { ?a v:verdict v:supported ; v:checkedAgainst v:paperList }
   WHERE  { v:critic v:assessed ?c ~ ?a }'

# tx 20-21: the Planner trusts the Critic's assessment
q 'INSERT { v:planner v:trusts ?a } WHERE { v:critic v:assessed ?c ~ ?a }'
q 'INSERT { ?tr v:weight 0.8 } WHERE { v:planner v:trusts ?a ~ ?tr }'

#!/bin/sh
# Complete Chapter 7 team fixture, transactions 1–10. Never replaces an existing DB.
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
# tx 1  the user's request (episode) and a preference
q 'INSERT DATA {
  v:user v:requested v:report1 {| v:partOf v:session1 ;
         tm:validFrom "2026-11-30T09:00:00Z"^^xsd:dateTime |} .
  v:report1 v:topic "long-term memory benchmarks for LLM agents" .
  v:report1 v:format v:slides {| tm:validFrom "2026-11-30T09:00:00Z"^^xsd:dateTime |} . }'

# tx 2  the Planner delegates
q 'INSERT DATA {
  v:planner v:assigned v:searcher {| v:partOf v:session1 ; v:task "find benchmark papers" ;
         tm:validFrom "2026-11-30T09:02:00Z"^^xsd:dateTime |} . }'

# tx 3  the Searcher finds two papers (episodes) and records the entities
q 'INSERT DATA {
  v:searcher v:found v:wu2024 {| v:partOf v:session1 ; v:usedTool v:arxivSearch ;
         tm:validFrom "2026-11-30T09:10:00Z"^^xsd:dateTime |} .
  v:searcher v:found v:maharana2024 {| v:partOf v:session1 ; v:usedTool v:arxivSearch ;
         tm:validFrom "2026-11-30T09:11:00Z"^^xsd:dateTime |} .
  v:wu2024 v:introduces v:LongMemEval .
  v:maharana2024 v:introduces v:LoCoMo .
  v:LongMemEval a v:Benchmark . v:LoCoMo a v:Benchmark . }'

# tx 4  the Searcher records a year, from the arXiv listing
q 'INSERT DATA {
  v:LongMemEval v:year 2024 {| v:by v:searcher ; v:source v:arxiv ; v:confidence 0.95 |} . }'

# tx 5  the Analyst's claims (semantic memory), each with author, source, confidence
q 'INSERT DATA {
  v:LongMemEval v:tests v:temporalReasoning {| v:by v:analyst ; v:source v:wu2024 ; v:confidence 0.9 |} .
  v:LongMemEval v:tests v:knowledgeUpdates  {| v:by v:analyst ; v:source v:wu2024 ; v:confidence 0.9 |} .
  v:LongMemEval v:tests v:abstention        {| v:by v:analyst ; v:source v:wu2024 ; v:confidence 0.85 |} .
  v:LoCoMo      v:tests v:temporalReasoning {| v:by v:analyst ; v:source v:maharana2024 ; v:confidence 0.8 |} .
  v:LoCoMo      v:tests v:multiHopReasoning {| v:by v:analyst ; v:confidence 0.5 |} . }'

# tx 6  the Critic disagrees about the year
q 'INSERT DATA {
  v:LongMemEval v:year 2025 {| v:by v:critic ; v:source v:iclr2025 ; v:confidence 0.9 |} . }'

# tx 7  the Analyst writes a first draft (episode)
q 'INSERT DATA {
  v:analyst v:wrote v:draft1 {| v:partOf v:session1 ;
         tm:validFrom "2026-11-30T10:00:00Z"^^xsd:dateTime |} . }'
# tx 8  the Critic's review: an edge between two statements, itself an episode
q "INSERT DATA {
  ${S}41> v:conflictsWith ${S}18> {| v:by v:critic ; v:partOf v:session1 ;
         tm:validFrom \"2026-11-30T10:20:00Z\"^^xsd:dateTime |} . }"

# tx 9  the Analyst revises the draft (episode)
q 'INSERT DATA {
  v:analyst v:revised v:draft1 {| v:partOf v:session1 ;
         tm:validFrom "2026-11-30T10:30:00Z"^^xsd:dateTime |} . }'
# tx 10  the Planner records why: an asserted causal link, with its own provenance,
#        and how the conflict was resolved
q "INSERT DATA {
  ${S}47> v:ledTo ${S}50> {| v:by v:planner ; v:evidence \"Critic review note on draft1\" |} .
  ${S}47> v:resolvedAs \"2024 is the arXiv preprint; 2025 is the ICLR publication\" {| v:by v:planner |} . }"

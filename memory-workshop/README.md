# Build and check an agent memory

The checked build path of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents), used by Chapter 2 (*Build a Small Memory Now*), Chapter 7 (*Agent Memory as a Statement Graph*) and Chapter 19. Back to the [chapter index](../README.md#chapter-index).

Run commands from the root of the companion repository. Python 3.10+ and its standard-library SQLite module suffice for the encoding comparison. The Tiramemsu examples require the 0.13.0 CLI; no LLM key or database server is needed for these checks.

## Setup

With a Rust toolchain installed:

```sh
cargo install tiramemsu-cli --version 0.13.0 --locked
tm --version
```

Expected: `tm 0.13.0`. Installing the optional MCP server is a separate step:

```sh
cargo install tiramemsu-mcp --version 0.13.0 --locked
```

The scripts call `tm` and `tiramemsu-mcp` from `PATH`. To use another executable, set `TM` or `TIRAMEMSU_MCP` to its path, or pass `--tm` / `--mcp` to the Python scripts.

## Start with the integrated capstone

Install the MCP server as above, then run:

```sh
python3 memory-workshop/capstone.py --output capstone-run
```

This is the early walkthrough in Chapter 2. It creates a new memory, admits two proposals and rejects two, records a source, derives and saves a layout, corrects the preference, detects the stale answer, repairs replayed provenance, retrieves attributed context and checks a template answer. It uses the actual pinned server. The input proposals are hand-authored replay data, not recorded model output; the answer is deterministic, not a live LLM completion.

Expected final lines:

```text
ANSWER: Use markdown for report1.
CHECK: stale answer and unknown citation rejected; empty context abstains
CAPSTONE PASS (replay proposals and template answer; no live LLM evaluation)
```

`--output` requires a new directory and keeps the database, input, gate decisions, full MCP trace, selected context, prompt and answer. Omit it for a temporary run. Set `TIRAMEMSU_MCP` or use `--mcp /path/to/tiramemsu-mcp` to select the server executable. The client negotiates the 2025-06-18 stdio interface supported by this pinned server; it is not a generic client for all protocol revisions.

The correction and provenance repair are separate calls in a single-writer replay. A shared service needs an atomic publication boundary or must withhold the intermediate state from readers. No concurrency, rollback across the whole workflow, model extraction quality or general answer entailment is certified by this example. The exact answer-template check deliberately has a narrower contract.

## Run the complete fixtures

```sh
sh ch06/load_complete.sh travel.db
sh ch07/load_complete.sh team.db
```

Each command refuses an existing output file. Use a new filename to rerun. Chapter 6's loader writes 11 statements in 11 transactions. Chapter 7's writes 56 statements in 10 transactions, preserving the numeric IDs printed in the book.

Chapter 7 continues the team session over MCP (requires `tiramemsu-mcp` 0.13.0):

```sh
python3 memory-workshop/team_session.py team.db
```

It refuses a file that is not at transaction 10, then writes a checkpoint named `end-of-day-1` (tx 11, eid 57), derives `draft1 layout slideDeck` from the preference (tx 12, eid 58, support link 59), saves the answer `draft-layout`, supersedes the preference with `markdown` (tx 13, new eid 60; 2, 58 and 59 retracted) and reports `draft-layout` stale with cause `supportRetracted`. Afterward `team.db` has 58 live statements, 61 statements in total and 13 transactions; the chapter's later queries run on this state.

Inspect the team’s two attributed year claims:

```sh
tm query team.db --sparql 'SELECT ?year ?source WHERE {
  v:LongMemEval v:year ?year ~ ?claim . ?claim v:source ?source
} ORDER BY ?year'
```

The values are 2024 from `v:arxiv` and 2025 from `v:iclr2025`. The fixture preserves both and records the resolution of the apparent conflict. It does not choose a year automatically.

## Extraction gate and prompt serializer (Chapter 7)

Run both on the post-session `team.db`; run the gate on a copy, since it writes a transaction:

```sh
cp team.db extract.db
python3 ch07/gate.py extract.db ch07/extraction/model-output-plus-failures.json ch07/extraction/turn.txt
python3 ch07/serialize_context.py team.db
```

The gate prints five accepts, two rejects and `tx 14: 20 asserted, 0 retracted`. The serializer prints the seven-line `MEMORY` block shown in the chapter. `ch07/extraction/` holds the recorded prompt, turn and model output (one Claude Haiku run, 3 December 2026), the same output with two hand-added failure cases, and the recorded answer.

## The whole loop

```sh
python3 memory-workshop/live_loop.py
```

One pass of extract, gate, write, select, answer and cite-check over Chapter 2's two-turn transcript, reusing `capstone.py`'s client, gate, selection and serializer. Without `ANTHROPIC_API_KEY` it replays `capstone-input.json` and uses the template answer; expected last line: `CITE-CHECK: PASS cited [5], allowed [5] (replay and template)`. With the key set and `pip install anthropic`, it calls `claude-sonnet-5-5` for extraction and answering. The live path has not been executed by the author's checks. When you run it, keep the model id, SDK version, date, prompts, raw replies, gate decisions and cite-check line, and run it more than once.

## Run the checks

```sh
python3 memory-workshop/check_tiramemsu.py
python3 memory-workshop/statement_questions.py
python3 memory-workshop/compare_encodings.py
```

The first command creates and removes temporary databases. It checks:

- Team statement count, two attributed year claims, absence of an unknown year, seven dated episodes, and the expected conflict endpoints.
- Travel statement count and the sourced-distance query.
- Idempotent repeated assertion, two separate booking identities, and two reports about one booking.

Expected final line: `10/10 checks passed (tm 0.13.0)`.

The second loads the team fixture into a temporary file, runs `team_session.py` on it and asks five statement-level questions with expected statement IDs (beliefs resting on a distrusted source, stale saved answers, contested claims, the format statement then and now, and an unknown year). Expected final line: `5/5 statement-level answers match (fixed fixture, not a benchmark)`.

The third command uses two in-memory SQLite databases. Both receive the same scenario and expectations, with no external service:

```text
specialized: 13/13 checks passed
statements: 13/13 checks passed
Both encodings preserve the tested memory behavior.
Scope: fixed fixture; no extraction, answer-quality, concurrency or performance measurement.
```

Thirteen checks cover participants, sources, current state, missing data, a correction, the earlier state, stale support, two containment-cycle cases, and four checks for the challenged-report extension. The extension records an attributed challenge, rejects a decision used where a report is required, preserves both sources, and keeps challenge separate from withdrawal. The conventional schema has separate tables and foreign keys. The statement schema has one row shape and needs additional reference validation beyond this small example. Both explicitly validate containment. Neither implements a general-purpose temporal database, automatic belief revision or complete referential integrity for arbitrary inputs.

## What these results establish

They establish the expected behavior of these fixtures on the tested implementations. They do not measure throughput, LLM extraction, answer quality or deployment readiness. The fair baseline matters: a conventional schema can preserve the same memory facts. The architectural question is which memory operations, validators and maintenance obligations the interface supplies.

The challenged-report extension is implemented in both models. It adds a table and foreign key to the specialized design; the statement design reuses its table but adds vocabulary and target-kind validation. To extend it further, add a challenge to an assessment, with explicit policy and expected results. For an application evaluation, freeze the inputs, model versions and prompts; keep expected answers and source IDs separate from the test inputs. Report storage correctness, unsupported answers, latency and prompt size as distinct measurements.

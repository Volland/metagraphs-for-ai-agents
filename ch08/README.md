# Chapter 8: Agent Interaction and Protocols

Companion code for Chapter 8 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

| File | Book section | Run |
| --- | --- | --- |
| `load_complete.sh` | the team memory after Chapter 8 (A2A tasks, an MCP tool call, a claim, an assessment and trust) | `sh ch08/load_complete.sh team8.db` |
| `queries.sh` | every query in the chapter | `sh ch08/queries.sh team8.db` |
| `hook.py`, `run.py` | orchestrator middleware that turns A2A and MCP events into statements | `cd ch08 && python3 run.py` (writes `events.db`) |
| `rdf12.py` | querying the RDF 1.2 export in Oxigraph | `tm export team8.db --format sg-nt12 -o team.nt && python3 ch08/rdf12.py team.nt` |
| `show.py` | prints `tm query` results the way the book does; used by Chapters 8–11 | `python3 ch08/show.py DB 'SPARQL'` |

`rdf12.py` needs `pip install pyoxigraph==0.5.13`.

Part Three builds one memory across four chapters. Each chapter's `load_complete.sh` rebuilds the previous chapter's state and appends its own transactions; each `queries.sh` reruns the chapter's queries on that state. All need the Tiramemsu 0.13.0 CLI and refuse to overwrite an existing database.

| Loader | Transactions |
| --- | --- |
| `ch08/load_complete.sh` | 1–21 |
| `ch09/load_complete.sh` | 1–26 |
| `ch10/load_complete.sh` | 1–28 |
| `ch11/load_complete.sh` | 1–39 (267 statements) |

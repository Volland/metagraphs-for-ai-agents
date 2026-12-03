# Chapter 7: Agent Memory as a Statement Graph

Companion code for Chapter 7 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

| File | Book section | Run |
| --- | --- | --- |
| `load_complete.sh` | the research team's memory, transactions 1–10, 56 statements | `sh ch07/load_complete.sh team.db` |
| [`../memory-workshop/team_session.py`](../memory-workshop/) | the session over MCP, transactions 11–13 | `cp team.db session.db && python3 memory-workshop/team_session.py session.db` |
| `gate.py` | the extraction gate (also Appendix B.9) | `cp team.db extract.db && python3 ch07/gate.py extract.db ch07/extraction/model-output-plus-failures.json ch07/extraction/turn.txt` |
| `serialize_context.py` | serializing retrieved context as a citable `MEMORY` block | `python3 ch07/serialize_context.py team.db` |
| `extraction/` | the recorded prompt, turn, model output (one Claude Haiku run, 3 December 2026), the same output with two hand-added failures, and the recorded answer | data |
| [`../memory-workshop/live_loop.py`](../memory-workshop/) | the whole loop: extract, gate, write, select, answer, cite-check | `python3 memory-workshop/live_loop.py` |

Needs `tm` and `tiramemsu-mcp` 0.13.0. Chapter 8 continues from `team.db` as written by `load_complete.sh`; run the session on a copy, as above. The checks for this chapter (`check_tiramemsu.py`, `statement_questions.py`, `compare_encodings.py`) and their expected output are in [memory-workshop/README.md](../memory-workshop/README.md).

Without `ANTHROPIC_API_KEY`, `live_loop.py` replays fixed proposals and a template answer. The live model path has not been executed by the author's checks.

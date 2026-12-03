# Chapter 11: Promise Graphs

Companion code for Chapter 11 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

| File | Book section | Run |
| --- | --- | --- |
| `load_complete.sh` | the complete Part Three memory: 39 transactions, 267 statements | `sh ch11/load_complete.sh team11.db` |
| `build.py` | the 2 December promise record (transactions 29–38) and the 1 December record used for trust (39) | called by `load_complete.sh` |
| `queries.sh` | every query in the chapter | `sh ch11/queries.sh team11.db` |
| `outcomes.rq`, `cascade.rq`, `route.rq`, `trust.rq`, `lint.rq` | outcomes, cascades, routing, trust and the promise lint | run by `queries.sh` |
| `stale.py` | verdicts whose frame digest no longer holds | `python3 ch11/stale.py team11.db` |

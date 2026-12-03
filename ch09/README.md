# Chapter 9: Holonic Systems

Companion code for Chapter 9 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

| File | Book section | Run |
| --- | --- | --- |
| `load_complete.sh` | the team recorded as a holon, its own graph, and its stored boundary rules | `sh ch09/load_complete.sh team9.db` |
| `queries.sh` | every query and check in the chapter | `sh ch09/queries.sh team9.db` |
| `team-rules.dl` | the boundary rules stored in memory and enforced at every commit | loaded by `load_complete.sh` |
| `boundary.rq`, `lab-view.rq` | the boundary and the lab's view of the team | run by `queries.sh` |
| `shapes.ttl`, `validate.py` | the SHACL check of the exported holon | run by `queries.sh` |

The SHACL step needs `pip install pyshacl rdflib`.

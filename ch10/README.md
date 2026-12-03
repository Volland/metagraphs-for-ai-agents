# Chapter 10: Semantic Spacetime

Companion code for Chapter 10 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

| File | Book section | Run |
| --- | --- | --- |
| `load_complete.sh` | SST signs for each predicate and the 1 December run as typed events | `sh ch10/load_complete.sh team10.db` |
| `queries.sh` | every query in the chapter | `sh ch10/queries.sh team10.db` |
| `sst-types.rq`, `near.rq` | the SST type census and the scoped NEAR judgment | run by `queries.sh` |
| `sst.py` | traversal by SST type | `python3 ch10/sst.py team10.db` |

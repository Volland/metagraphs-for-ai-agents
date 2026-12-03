# Chapter 2: Graphs, Hypergraphs and Metagraphs

Companion code for Chapter 2 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

| File | Book section | Run |
| --- | --- | --- |
| `demo.sql` | the statement table: edges about edges in one SQL table | `sqlite3 :memory: < ch02/demo.sql` |
| [`../memory-workshop/capstone.py`](../memory-workshop/) | *Build a Small Memory Now* | `python3 memory-workshop/capstone.py --output capstone-run` |

`demo.sql` needs only the `sqlite3` shell. The capstone needs `tm` and `tiramemsu-mcp` 0.13.0 (`cargo install tiramemsu-cli --version 0.13.0 --locked`, and the same for `tiramemsu-mcp`). Its last line is `CAPSTONE PASS (replay proposals and template answer; no live LLM evaluation)`. See [memory-workshop/README.md](../memory-workshop/README.md).

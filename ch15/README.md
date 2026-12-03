# Chapter 15: Hypergraphs and Metagraphs in Relational Databases

Companion code for Chapter 15 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

Every SQL block of the chapter, in book order, as `NN-DB.sql`. `22a-element.sql` is block 22
with the cycle guard removed (the chapter describes its 11-row result in prose).

    python3 ch15/run.py OUTPUT_DIR > ch15/out.txt

`run.py` creates fresh SQLite databases in `OUTPUT_DIR` and runs each block with the `sqlite3`
shell (3.44+, recorded with 3.53) in `.mode table`; the element blocks (18 onward) use their own
database, `memory.db`. Block 24 runs in DuckDB 1.5.6 with the community extension `duckpgq`
(`pip install duckdb==1.5.6`; the extension is downloaded on first use) against that file.
`out.txt` is the recorded output. The chapter's PostgreSQL notes were not executed.

`out.txt` was recorded with the sqlite3 3.53 shell on macOS. Older shells (Ubuntu 24.04 ships 3.45) return the same rows but right-align numbers, print a `COVERING INDEX` plan line for block 16, and word the two expected errors of block 20 differently.

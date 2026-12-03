# Chapter 16: Bipartite and Multipartite Graphs in LadybugDB

Companion code for Chapter 16 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

Requires `pip install real_ladybug==0.15.3` (and `pandas`, `pyarrow` for the Parquet block).

    python3 ch16/run.py > ch16/out.txt

`run.py` deletes `ch16.lbdb`, then runs every file in `blocks/` in name order against one
database file, in the order the chapter shows them. `tab.py` prints results as the text tables
used in the book. `out.txt` is the recorded output for LadybugDB 0.15.3.

`data/` holds the CSV files the chapter loads: `people.csv` and one `Src_Dst.csv` file
(`from,to,role`) per FROM/TO pair of the `IncidentTo` table. `data/incidence.parquet` is
written by block b27.

Blocks b09 (Decision to Room) and b16 (`NOT NULL`) record failures the chapter describes in
prose without listing the code.

`out.txt` was recorded on macOS (arm64). Blocks b23 (vector index) and b24 (full-text search) download the `vector` and `fts` extensions from `extension.ladybugdb.com` on first use. On 3 December 2026 that server returned HTTP 404 for the `linux_amd64` builds of 0.15.0, so those two blocks fail on Linux x86-64 until the extensions are published. Elsewhere, Linux output differs only in the order of labels in one error message and of rows in block b27, which has no `ORDER BY`.

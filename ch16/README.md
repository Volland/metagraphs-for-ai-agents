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

# Chapter 17: TypeDB: Typed Relations as Hyperedges and Metaedges

Companion code for Chapter 17 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

Every TypeQL block of the chapter, in book order, as `NN-*.tql`. Files named `err` are the rejected writes the chapter shows; `00-*` are the two side experiments (the `@card` default and a relation that cannot sub an entity).

Start a TypeDB 3.5.5 server (user `admin`, password `password`, TLS disabled), then:

```sh
TYPEDB_ADDR=127.0.0.1:1729 sh ch17/run_all.sh
```

`run_all.sh` deletes and recreates the databases `ch17_meeting`, `ch17_cardtest` and `ch17_kinds`, replays each block through `typedb console`, and writes each step's console script and output to `out/`. The expected errors are in `e04` (CNT5), `e05` (INF11), `e22` (DEX11), `c2` (CNT5) and `k1` (DEX29). `out/` holds the recorded run.

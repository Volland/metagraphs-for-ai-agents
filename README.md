# Metagraphs for AI Agents: companion code

Runnable examples for the book [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents) by Volodymyr Pavlyshyn. Every folder holds the code for one chapter: the listings the chapter prints, the loaders that rebuild its memory state, and the recorded output the book shows.

The book is a build book. Parts One and Two build an agent memory as a statement graph and run it in [Tiramemsu](https://github.com/Volland/tiramemsu). Part Three adds agents working together. Part Four adds typed contexts and stored rules in [Metastrudel](https://github.com/Volland/metastrudel). Part Five rebuilds the same running example in relational, bipartite, typed, RDF and property-graph backends, so you can choose one.

## Quick start: build a small memory (Chapter 2)

You need Python 3.10 or later and a Rust toolchain (<https://rustup.rs>).

```sh
cargo install tiramemsu-cli --version 0.13.0 --locked
cargo install tiramemsu-mcp --version 0.13.0 --locked
git clone https://github.com/Volland/metagraphs-for-ai-agents.git
cd metagraphs-for-ai-agents
python3 memory-workshop/capstone.py --output capstone-run
```

The last line should be:

```text
CAPSTONE PASS (replay proposals and template answer; no live LLM evaluation)
```

The run admits and rejects proposed memories, records a source, corrects a preference, detects the stale answer that rested on it, and retrieves attributed context, all through the real Tiramemsu MCP server. No API key is needed. [memory-workshop/README.md](memory-workshop/README.md) explains every step and the other checks.

Run all commands from the repository root. Scripts call `tm` and `tiramemsu-mcp` from `PATH`; set `TM` or `TIRAMEMSU_MCP` to use other executables.

## Chapter index

| Chapter | Folder | What runs | Needs | Status |
| --- | --- | --- | --- | --- |
| 1 Introduction | — | no code | | |
| 2 Graphs, Hypergraphs and Metagraphs | [ch02](ch02/), [memory-workshop](memory-workshop/) | statement table in SQLite; the integrated capstone | sqlite3; tm, tiramemsu-mcp 0.13.0 | executed, checked in CI |
| 3 Metagraph Formalisms | [ch03](ch03/) | Basu–Blanning metapaths; Goertzel-style folds | Python stdlib | executed |
| 4 Statement Graphs | [ch04](ch04/) | which RDF 1.2 encodings admit cycles and dangling references | pyoxigraph 0.5.13 | executed |
| 5 Building Metagraphs from Statement Graphs | [ch06/mg2.sh](ch06/) | containers that survive export | tm 0.13.0 | executed |
| 6 Tiramemsu | [ch06](ch06/) | travel memory, containers, correction through the Rust API, LeanRDF checks | tm 0.13.0; Rust; optional rdf-lean | executed |
| 7 Agent Memory as a Statement Graph | [ch07](ch07/), [memory-workshop](memory-workshop/) | team memory, MCP session, extraction gate, context serializer, live loop | tm, tiramemsu-mcp 0.13.0 | executed; live LLM path not executed |
| 8 Agent Interaction and Protocols | [ch08](ch08/) | A2A and MCP events written as statements | tm 0.13.0; pyoxigraph | executed |
| 9 Holonic Systems | [ch09](ch09/) | the team as a holon, boundary rules, SHACL | tm 0.13.0; pyshacl, rdflib | executed |
| 10 Semantic Spacetime | [ch10](ch10/) | SST-typed links and traversal | tm 0.13.0 | executed |
| 11 Promise Graphs | [ch11](ch11/) | promises, assessments, trust, stale verdicts | tm 0.13.0 | executed |
| 12 Metastrudel: Typed Metagraphs | [ch12-13](ch12-13/) | in the Metastrudel repository | Lean 4.35.0 | executed at commit `224ced1`; λProlog listings are design only |
| 13 Higher-Order Logic in the Metagraph | [ch12-13](ch12-13/) | in the Metastrudel repository | Lean 4.35.0 | as Chapter 12 |
| 14 Hypergraphs in Depth | [ch14](ch14/) | a small hypergraph class; XGI | Python; xgi 1.1 | executed |
| 15 Relational Databases | [ch15](ch15/) | every SQL block; SQL/PGQ in DuckDB | sqlite3 3.44+; duckdb 1.5.6 | executed; PostgreSQL notes not executed |
| 16 Bipartite Graphs in LadybugDB | [ch16](ch16/) | every Cypher block | real_ladybug 0.15.3 | executed |
| 17 TypeDB | [ch17](ch17/) | every TypeQL block | TypeDB 3.5.5 server and console | executed |
| 18 RDF 1.2 | [ch18-19](ch18-19/) | triple terms, reifiers, annotations, named graphs | pyoxigraph 0.5.13 | executed |
| 19 Property Graphs | [ch18-19](ch18-19/), [memory-workshop](memory-workshop/) | the meeting in LadybugDB, gradual reification; two SQLite encodings compared | real_ladybug 0.15.3; Python stdlib | executed; Neo4j, GQL and SQL/PGQ snippets not executed |
| 20 Conclusion | — | decision guide; reuses the earlier chapters' code | | |

"Executed" means the author ran the code with the versions shown and the book prints its output. It says nothing about performance, extraction quality or answer quality. The book labels each claim as proved, tested, designed or not executed where it makes it.

## Python packages

Only the chapters that need them:

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install pyoxigraph==0.5.13 real_ladybug==0.15.3 duckdb==1.5.6 xgi pyshacl rdflib pandas pyarrow
```

## Related repositories

- [Tiramemsu](https://github.com/Volland/tiramemsu): the statement-graph store and MCP server used in Parts Two and Three (crates `tiramemsu-cli`, `tiramemsu-mcp`, `tiramemsu`; the book uses 0.13.0).
- [Metastrudel](https://github.com/Volland/metastrudel): the typed metagraph database of Part Four.
- [lean-elpi](https://github.com/Volland/lean-elpi): the λProlog engine Metastrudel builds on.
- [rdf-lean](https://github.com/Volland/rdf-lean): LeanRDF, the Lean proofs behind the statement-graph export (Chapter 6, Appendix B).

## Maintenance

The author maintains this repository and Tiramemsu 0.13.x for at least two years after the book's print release. If an example fails with the versions listed above, please open an issue with the command, its output and your platform.

## License

Code: MIT, see [LICENSE](LICENSE). The book text is not part of this repository.

# Chapters 5 and 6: Building Metagraphs from Statement Graphs; Tiramemsu: Statement Graphs in Practice

Companion code for Chapters 5 and 6 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

Chapter 5 uses `mg2.sh`; everything else here belongs to Chapter 6. All scripts need the Tiramemsu 0.13.0 CLI (`cargo install tiramemsu-cli --version 0.13.0 --locked`). Each refuses to overwrite an existing database.

| File | Book section | Run |
| --- | --- | --- |
| `load_complete.sh` | the travel memory, transactions 1–11 | `sh ch06/load_complete.sh travel.db` |
| `mg.sh` | *The Metagraph Containers in Practice*; Appendix B.6 | `sh ch06/mg.sh mg.db` |
| `mg2.sh` | Chapter 5 (enclose and expand) and *Containers That Survive the Export* | `sh ch06/mg2.sh mg2.db` |
| `fix.sh`, `rs/` | *Correcting a Fact Without Losing It*, through the Rust library | `sh ch06/fix.sh` |
| `travel.nt`, `records.jsonl`, `broken.jsonl` | the LeanRDF round trip and the broken graph | see below |
| `Axioms.lean` | the axiom audit of the LeanRDF theorems | see below |

`fix.sh` builds `rs/` against the `tiramemsu = "=0.13.0"` crate from crates.io, so it needs a Rust toolchain. It writes `fix.db` in the current directory.

`mg2.sh` also runs the LeanRDF checks when `LEANRDF_SG` names the `leanrdf-sg` executable. The `lake exe leanrdf-sg …` commands and `Axioms.lean` run inside a checkout of [rdf-lean](https://github.com/Volland/rdf-lean): copy `travel.nt`, `records.jsonl` and `broken.jsonl` there, and run `lake env lean Axioms.lean` from its root. The expected output is in the chapter.

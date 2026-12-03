# Chapters 12 and 13: Metastrudel: Typed Metagraphs; Higher-Order Logic in the Metagraph

Companion code for Chapters 12 and 13 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

The code for Part Four lives in the [Metastrudel repository](https://github.com/Volland/metastrudel). The book was run against commit `224ced1` with Lean 4.35.0:

```sh
git clone https://github.com/Volland/metastrudel.git
cd metastrudel
git checkout 224ced1
cd lean
lake build metastrudel-ref
```

You need `git`, a C compiler and [elan](https://github.com/leanprover/elan); elan installs the toolchain pinned in `lean/lean-toolchain` on the first `lake` run, and Lake fetches [lean-elpi](https://github.com/Volland/lean-elpi) at commit `b8f861a`. `metastrudel-ref` is not a default target, so a plain `lake build` does not produce it. The executable is written to `lean/.lake/build/bin/metastrudel-ref`; the chapters' commands run from the repository root. Appendix C of the book is the full reference.

The λProlog listings in Chapter 13 that the book marks as designs are not executable at that commit.

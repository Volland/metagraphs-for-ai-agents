# Chapter 4: Statement Graphs: Statements About Statements

Companion code for Chapter 4 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

| File | Book section | Run |
| --- | --- | --- |
| `listing.py` | why the nested encoding needs two rules and the reifier encoding does not | `python3 ch04/listing.py` |
| `rdf12_probe.py` | the same probe over five cases, including a reifier chain and a nested object | `python3 ch04/rdf12_probe.py` |

Needs `pip install pyoxigraph==0.5.13`. Expected output of `listing.py`:

```text
reifier cycle: parsed, 2 triples
reifier dangling: parsed, 1 triples
nested subject: REJECTED
```

# Chapters 18 and 19: RDF 1.2: Triple Terms, Reifiers and Named Graphs; Property Graphs

Companion code for Chapters 18 and 19 of [*Metagraphs for AI Agents*](https://leanpub.com/metagraphforaiagents). Run commands from the repository root. Back to the [chapter index](../README.md#chapter-index).

Chapter 18 (RDF 1.2, in Oxigraph; `pip install pyoxigraph==0.5.13`). Run from this folder, because the scripts import `run.py`:

| File | Book section |
| --- | --- |
| `t1.py` | the meeting as triples; classic reification |
| `t2.py` | triple terms, reifiers and annotations; the pitfall of the `<< >>` shorthand |
| `t3.py` | an edge about an edge; nesting in object and subject position |
| `t4.py` | named graphs per source, overlap, difference and visibility |
| `t5.py` | a decision that depends on an attendance's confidence |
| `t6.py` | an annotation on an annotation |

```sh
cd ch18-19 && python3 t1.py
```

Chapter 19 (LadybugDB; `pip install real_ladybug==0.15.3`). Run in order from this folder; they share the database `lbdb1`:

| File | Book section |
| --- | --- |
| `l1.py` | the meeting as a property graph; parallel edges |
| `l2.py` | an edge cannot be an endpoint; gradual reification |
| `l3.py` | containers as nodes with `CONTAINS` edges |

```sh
cd ch18-19 && python3 l1.py && python3 l2.py && python3 l3.py
```

The chapter's Neo4j, GQL and SQL/PGQ snippets were not executed. Chapter 19 also compares two SQLite encodings with [`memory-workshop/compare_encodings.py`](../memory-workshop/).

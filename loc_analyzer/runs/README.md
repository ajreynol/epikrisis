# LOC snapshots

Each snapshot counts the committed trees at the pins in its `corpus.json`.
The report is generated from per-file evidence and can be reproduced with the
checkouts. Reports use counting rules v2: documentation follows the shared
layout, while JSON, repository metadata and other data files are ignored.
An explicit recount records its timestamp and preserves the snapshot's pins.
See the [LOC analyzer README](../README.md) for the counting rules.

| Subject | Snapshot | Report | Evidence |
| --- | --- | --- | --- |
| Eunoia ecosystem, including noesis, paideia, pathos and the four foundations | 2026-12-16 | [LOC report](eunoia-ecosystem/2026-12-16/report.md) | [Manifest](eunoia-ecosystem/2026-12-16/corpus.json), [totals](eunoia-ecosystem/2026-12-16/loc.json), [per-file counts](eunoia-ecosystem/2026-12-16/files.jsonl) |
| Eunoia ecosystem, including hermeneia, eikon, paideia, pathos, cvc5 and ethos `main` | 2026-12-08 | [LOC report](eunoia-ecosystem/2026-12-08/report.md) | [Manifest](eunoia-ecosystem/2026-12-08/corpus.json), [totals](eunoia-ecosystem/2026-12-08/loc.json), [per-file counts](eunoia-ecosystem/2026-12-08/files.jsonl) |
| Eunoia ecosystem, including telos, kairos, pathos, cvc5 and ethos `main` | 2026-12-04 | [LOC report](eunoia-ecosystem/2026-12-04/report.md) | [Manifest](eunoia-ecosystem/2026-12-04/corpus.json), [totals](eunoia-ecosystem/2026-12-04/loc.json), [per-file counts](eunoia-ecosystem/2026-12-04/files.jsonl) |
| Eunoia ecosystem, including eunoia, paideia, cvc5 and ethos `main` | 2026-09-20 | [LOC report](eunoia-ecosystem/2026-09-20/report.md) | [Manifest](eunoia-ecosystem/2026-09-20/corpus.json), [totals](eunoia-ecosystem/2026-09-20/loc.json), [per-file counts](eunoia-ecosystem/2026-09-20/files.jsonl) |
| Eunoia ecosystem, including eunoia, paideia, cvc5 and ethos `main` | 2026-09-19 | [LOC report](eunoia-ecosystem/2026-09-19/report.md) | [Manifest](eunoia-ecosystem/2026-09-19/corpus.json), [totals](eunoia-ecosystem/2026-09-19/loc.json), [per-file counts](eunoia-ecosystem/2026-09-19/files.jsonl) |
| Eunoia ecosystem, including cvc5 and ethos `main` | 2026-09-18 | [LOC report](eunoia-ecosystem/2026-09-18/report.md) | [Manifest](eunoia-ecosystem/2026-09-18/corpus.json), [totals](eunoia-ecosystem/2026-09-18/loc.json), [per-file counts](eunoia-ecosystem/2026-09-18/files.jsonl) |

The [published LOC index](https://ajreynol.github.io/epikrisis/loc/) discovers
snapshots from their manifests. This Markdown index is maintained alongside the
committed runs.

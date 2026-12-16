# Runs — committed evidence and reports

**Seventeen runs are in this directory and nine carry prose.** The tables
below link to the reports and notes and identify the evidence-only runs.

## Start here

| what to read | what it is |
| --- | --- |
| **[December 16 census — Stretch 3 closed](eunoia-ecosystem-s2/2026-12-16/note.md)** | 18 repositories, 18,830 commits, 985 in Stretch 3 and three in Stretch 4. Includes noesis and tracks logos and kairos as foundations. The table shows each repository’s status, commit pin and counts by stretch. |
| [December 8 census — register change and Stretch 3](eunoia-ecosystem-s2/2026-12-08/note.md) | Seventeen repositories at public main pins after kanon's December 8 register change, 18,170 commits, and 336 commits in Stretch 3's first four days. Adds the new members hermeneia and eikon, keeps paideia by request, and drops aisthesis and eschaton, with matching LOC evidence and changes since December 4. |
| [December 4 census — Stretch 2 closed](eunoia-ecosystem-s2/2026-12-04/note.md) | Seventeen repositories at public main pins, 17,852 commits, and 1,571 commits in Stretch 2, which kanon `1687dc6` closed. Adds the new members telos and kairos and the requested pathos, with matching LOC evidence and changes since September 20. |
| [September 20 census — refreshed history and LOC](eunoia-ecosystem-s2/2026-09-20/note.md) | Fourteen repositories at verified public main pins, 16,706 commits, matching LOC evidence, and changes since September 19. Eunoia and paideia are now registered members. |
| **[September 19 census — eunoia and paideia included](eunoia-ecosystem-s2/2026-09-19/note.md)** | Fourteen repositories, matching history and LOC pins, whole-history and window counts, and refreshed event/claim evidence. A quantitative census; the earlier assessments retain their original scope. |
| **[Stretch 2 — case study](eunoia-ecosystem-s2/2026-09-18/case-study.md)** | A stress test of the analyzer at the register's full size, with the per-repository commit census for kanon's term, the nine defects the run exposed, five things worth measuring next, and advice. **Not a report**, which is what lets it carry the last two. |
| **[Snapshot history — Stretch 1 and Stretch 2](eunoia-ecosystem-s2/2026-09-18/stretches.md)** | The two terms side by side at one pin: 439 commits across Stretch 1's eighteen days against 221 across Stretch 2's four, the eleven days Stretch 1 carried no commit at all, and the thirteen days of it that no record publishes. Every window is hand-read, because the pipeline has none. |
| [Stretch 2 — report](eunoia-ecosystem-s2/2026-09-18/report.md) | The report proper for the same run: ten sources, 1,355 commits, Q1–Q8, eleven assessments. Held to [`judgement.md`](../docs/judgement.md) and validated by `check`. |
| [anoieu — report](anoieu/2026-09-01/report.md) | The first report this tool produced. One repository, 132 commits. The worked example the charter points at. |
| [ecosystem — report](eunoia-ecosystem/2026-09-01/report.md) | The first ecosystem report. Five sources, 889 commits, of which 707 are one of them. |
| [census — note](eunoia-ecosystem/2026-09-02-census/note.md) | **Not a report** — stages 1–2 only, published because the evidence bore on a figure somebody else had already put in the record and holding it would have been the failure this project named for itself. |

## Every run

**Commit-tracking amendment, 2026-09-18.** All six ecosystem runs now record
cvc5 and ethos on `main` in `corpus.json` under `commit_tracking`. Each count is
reconstructed at the latest original source-commit timestamp, with its cutoff,
selection command and full pin recorded. The original pin time is unknown.
The public listing and report pages show these supplemental counts separately;
the assessed-source totals in the table below retain their original scope.

**December 16, 2026.** The census now tracks all four foundations separately.
The source and commit columns below count only the primary corpus. The
[commit table](eunoia-ecosystem-s2/2026-12-16/note.md) includes all sources.

Each row is derived from the run's own `corpus.json` and file list, not from
memory. `stages` is how far the pipeline was taken: **1–2** is a pin and its
candidates, **1–4** adds the declared record and the delta, **1–6** means a
report exists and `check` has accepted it.

| run | sources | commits | candidates | depth | stages | prose |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `eunoia-ecosystem-s2/2026-12-16` | 14 | 2,404 | 2,025 | 1 | 1–4 | census note |
| `eunoia-ecosystem-s2/2026-12-08` | 15 | 2,698 | 1,981 | 1 | 1–4 | census note |
| `eunoia-ecosystem-s2/2026-12-04` | 15 | 2,411 | 1,825 | 1 | 1–4 | census note |
| `eunoia-ecosystem-s2/2026-09-20` | 12 | 1,545 | 707 | 1 | 1–4 | census note |
| `eunoia-ecosystem-s2/2026-09-19` | 12 | 1,470 | 655 | 1 | 1–4 | census note |
| `eunoia-ecosystem-s2/2026-09-18` | 10 | 1,355 | 554 | 1 | **1–6** | report + case study |
| `eunoia-ecosystem/2026-09-02-census` | 5 | 1,019 | 253 | 1 | 1–2 | note |
| `eunoia-ecosystem/2026-09-01-status` | 5 | 890 | 147 | 1 | 1–4 | — |
| `eunoia-ecosystem/2026-09-01` | 5 | 889 | 123 | 1 | **1–6** | report |
| `eunoia-ecosystem-d2/2026-09-02` | 5 | 939 | — | 2 | panel only | — |
| `eunoia-ecosystem-d2/2026-09-01` | 5 | 903 | 199 | 2 | 1–2 | — |
| `anoieu/2026-09-02-presidency` | 1 | 186 | 84 | 2 | 1–2 | — |
| `anoieu/2026-09-02-proto` | 1 | 165 | 81 | 2 | 1–4 | — |
| `anoieu/2026-09-02-assess` | 1 | 168 | 82 | 2 | 1–4 | — |
| `anoieu/2026-09-02b` | 1 | 155 | 63 | 2 | 1–2 | — |
| `anoieu/2026-09-02` | 1 | 136 | 60 | 2 | 1–2 | — |
| `anoieu/2026-09-01` | 1 | 132 | 58 | 2 | **1–6** | report |

**The two `-d2` runs exist to test one thing** and the subject says so in its own
`_why`: whether the 2026-09-01 calibration miss was caused by `prefix_depth` 1
collapsing every `tools/<child>` into one prefix. A separate subject rather than
a retune, so both sets of runs stay comparable.

**The five extra `anoieu` runs are evidence and were never written up.** What
each was for is not recorded anywhere, and this page does not invent it: the
columns above are what they can still be shown to be.

## Nothing compares this page to the directory

The table is hand-written and the directory is the truth, so a run added and not
listed here is drift that nothing will report — the same hazard the charter
states about the command surface, in a second place. It is cheap to check:

```sh
for d in history_analyzer/runs/*/*/; do
  printf '%-46s %s\n' "${d#history_analyzer/runs/}" "$(ls "$d" | grep '\.md$' | tr '\n' ' ')"
done
```

Seventeen rows, nine with prose, or this page is stale.

## How a run is presented

**Published at [ajreynol.github.io/epikrisis](https://ajreynol.github.io/epikrisis/).**
[`ecosystem_report/site`](../../ecosystem_report/site) builds it from this
directory and CI deploys it; the built site is a `.gitignore`d artifact,
because a generated copy of the evidence living in the
tree is one more thing to go stale. **The converter refuses any markdown it has
not been taught** rather than guessing — a renderer that quietly drops a table row
produces a page that reads correctly and is wrong, which is the failure this
repository is arranged against. `history_analyzer/tests/test_site.py` holds that
to it, and checks that no heading or table row is lost and that no link goes
nowhere.

**Markdown is the source, and nothing else.** GitHub renders it, it diffs in review, its
headings are linkable, and it needs no build and no website. A hand-written HTML copy
was tried on 2026-09-18 and removed the same day: GitHub serves HTML as source,
so it was unreadable in the place people actually browse, and a second
hand-written copy of the same prose was a drift hazard for no reader's benefit.
The site above is not that: it is generated from this markdown on every build and
is never edited.

**Commit tables.** From December 16, `bin/figures` prints the Markdown table
for the note from `corpus.json` and `figures.json`. The publisher uses the
same table on both landing pages. Each repository name links to its pin. The
[analyzer guide](../README.md) explains how to add stretches.

**Earlier charts.** `bin/figures` renders a run's `corpus.json`
into themed SVG committed beside it, and any panel the pipeline cannot derive
must be declared in that run's `figures.json` **with the command that produces
it** — the renderer refuses a series without one, and refuses a series drawn over
a different set than the pin. The markdown wraps the pair in `<picture>` so it
follows the reader's theme. Blue is derived, ochre is hand-read.

```sh
python3 history_analyzer/bin/figures history_analyzer/runs/<subject>/<stamp>
```

**Data URIs are not an option**, and it is worth writing down so it is not
rediscovered: GitHub's markdown sanitizer strips `data:` images, so a single
self-contained `.md` with its figures inlined does not render there. A committed
file referenced relatively is the form that works, and it is self-contained in
the only sense a repository needs — nothing is fetched from anywhere.

## What a run directory holds

`corpus.json` the pin · `events.jsonl` the candidates · `claims.jsonl` what the
subject says about itself · `delta.json` the join between them · `ratio.json`,
`panel.json` the measures · `selection.jsonl` every candidate not cited, with the
reason it was dropped · `figures.json` any panel
the pipeline cannot derive, with its command · `census-*.svg` the rendered
figures · `report.md`, `assessments.jsonl` the judgement, and the only files in
here that a program did not write.

**Reports are marked `self` where the subject contains this tool**, and under
[`judgement.md`](../docs/judgement.md) a self-assessment's conclusions are never
cited outward. Every run in this directory is one.

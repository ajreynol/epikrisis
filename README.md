# Epikrisis

Epikrisis provides evidence and analysis for repositories in the **Eunoia
ecosystem**: how projects evolve, how their size and composition change, and
where their recorded accounts differ from the work in their Git histories.

**[Read the published analyses](https://ajreynol.github.io/epikrisis/).**

## Analyses

| Analysis | What it shows | Guide |
| --- | --- | --- |
| [History](https://ajreynol.github.io/epikrisis/history.html) | Commit activity, changes over time, and retrospective reports. | [History analyzer](history_analyzer/README.md) |
| [Lines of code](https://ajreynol.github.io/epikrisis/loc/) | Repository size, implementation and documentation, and language percentages. | [LOC analyzer](loc_analyzer/README.md) |

**[Stretch 3 closed with 985 commits](history_analyzer/runs/eunoia-ecosystem-s2/2026-12-16/note.md).**
Kanon opened Stretch 4 on December 16, 2026, when **logos and kairos** became
foundations. The census shows three commits in Stretch 4 so far.
[Compare the five most active repositories in each stretch](https://ajreynol.github.io/epikrisis/history.html#activity)
by commit count or share. The table shows each repository's role in each
stretch and links to the `main` commit used for both
history and the [LOC snapshot](loc_analyzer/runs/eunoia-ecosystem/2026-12-16/report.md).

Both analyses cover **18 repositories**. Kanon holds the presidency.
The eleven other members include **noesis**, which joined on December 13.
The four foundations are **cvc5, ethos, kairos and logos**. **Paideia and
pathos** remain in the analyses by request.

## Reading the results

History reports are **self-assessments** of the ecosystem that contains this
tool. They help us examine our work; their conclusions are not evidence that
these practices work elsewhere. Reports separate evidence from judgement so
readers can inspect the basis for an assessment and challenge it.

LOC reports measure physical lines of source, scripts and documentation,
including comments and tests. JSON, CI metadata and other data files are excluded.
They describe size and composition, not quality or effort. The analyzer guides
explain the methods and their limits.

## Direction

The longer-term ambition is to develop into Eunoia's **judicial branch**:
examining whether projects and decisions live up to their stated aims, testing
claims against evidence, and making assessments open to review and correction.
Its responsibilities and authority remain to be defined as the ecosystem grows.

## Documentation

The [documentation index](docs/README.md) links to the methods, known limitations
and contributor guides. Browse the [history reports](history_analyzer/runs/README.md)
and [LOC snapshots](loc_analyzer/runs/README.md) for the committed results and evidence.
Setup and usage instructions live in the analyzer guides above.
The [ecosystem report publisher](ecosystem_report/README.md) builds their shared
public site.

The ethics projects [martyria](tools/martyria/README.md) and
[zetesis](tools/zetesis/README.md) remain under `tools/`. Kanon removed them from
the ecosystem register on 2026-12-08, so they are no longer registered child
projects.

## The name

*Epikrisis* (Greek **ἐπίκρισις**) means a retrospective judgement: events first,
then an assessment grounded in them.

## How this repository is maintained

This repository is part of the **Eunoia ecosystem** and follows its
[shared repository policy](https://github.com/ajreynol/kanon/blob/main/docs/policy.md),
kept by kanon.

**Written by AI agents, under light human supervision.** A human directs the
work, decides what this repository is for, and reads what is published here;
nobody vets the internal design, and nothing here is carried into another project
without review.

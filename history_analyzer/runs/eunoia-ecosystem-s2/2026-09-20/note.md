# Ecosystem census at the September 20 pins

Snapshot: **2026-09-20**, recorded at **14:09:31 UTC**. This census covers
**14 repositories** at their public `main` commits: twelve registered members,
including **eunoia and paideia**, and the separately tracked **cvc5 and ethos**.
Their histories contain **16,706 reachable commits** in total. The corresponding
LOC snapshot counts **2,094,250 physical lines**.

Each branch tip was verified against its public origin before pinning. The
history and LOC snapshots use the same commit for every repository.
Working-tree edits and untracked files are outside both analyses.

## Changes since September 19

The repository set and counting rules are unchanged. Each previous pin is an
ancestor of its replacement, so the difference adds **76 reachable commits**.
Implementation grows by **9,883 lines**, documentation falls by **3,143 lines**,
and total counted size grows by **6,740 lines**.

| Measure | September 19 | September 20 | Change |
| --- | ---: | ---: | ---: |
| Whole-history commits | 16,630 | 16,706 | +76 |
| Commits since the handoff | 349 | 425 | +76 |
| Implementation lines | 1,980,504 | 1,990,387 | +9,883 |
| Documentation lines | 107,006 | 103,863 | -3,143 |
| Total counted lines | 2,087,510 | 2,094,250 | +6,740 |

Eunoia and paideia are now members in the
[pinned register](https://github.com/ajreynol/kanon/blob/81d48e94d9a5dca1b80336446615159234835164/scripts/ecosystem/ecosystem.json).
The previous snapshot recorded eunoia as unlisted and paideia as a candidate;
both were already included by explicit request. This refresh records their new
footings without changing the analysis scope. The manifest preserves the
register digest and selection rule under `source_selection`.

Compare the [September 19 census](../2026-09-19/note.md) and its
[LOC snapshot](https://ajreynol.github.io/epikrisis/loc/eunoia-ecosystem/2026-09-19/)
with the [current LOC snapshot](https://ajreynol.github.io/epikrisis/loc/eunoia-ecosystem/2026-09-20/)
and [language breakdown](https://ajreynol.github.io/epikrisis/loc/eunoia-ecosystem/2026-09-20/languages.html).
Those pages give the per-repository totals and file evidence. These are size
and activity measurements; they do not measure effort or quality.

## Commit census

Whole-history counts come from `corpus.json`. Window counts come from
`figures.json`, whose commands use committer timestamps and visit every
reachable commit. Stretch 1 ends at the recorded handoff; the next window
starts one second later, so no boundary commit is counted twice.

| Repository | Whole history | Stretch 1 | Since the handoff | Pin |
| --- | ---: | ---: | ---: | --- |
| aisthesis | 11 | 1 | 10 | [262c93d2c0ba](https://github.com/ajreynol/aisthesis/commit/262c93d2c0bab8b527ab65bc7b63e44ac40a3524) |
| anoieu | 277 | 241 | 36 | [0b6ec541573d](https://github.com/ajreynol/anoieu/commit/0b6ec541573d893e41e55f3c5a1a7a55baa32962) |
| cvc5 | 14,099 | 22 | 13 | [dbf176dfb71b](https://github.com/cvc5/cvc5/commit/dbf176dfb71b272ffbfdee06888dace73fee5aa8) |
| dokimasia | 73 | 43 | 30 | [de0f1b91af8a](https://github.com/ajreynol/dokimasia/commit/de0f1b91af8a1f549725db86dc5565d41220a05b) |
| epikrisis | 52 | 23 | 29 | [aa6c5ef76d35](https://github.com/ajreynol/epikrisis/commit/aa6c5ef76d35603a74e9bd5743714813f8da9158) |
| eschaton | 18 | 0 | 18 | [6ab0c069c3bb](https://github.com/ajreynol/eschaton/commit/6ab0c069c3bba46bd038360a1f687a0bb153b5be) |
| ethos | 1,062 | 5 | 2 | [04a9b4d41508](https://github.com/cvc5/ethos/commit/04a9b4d41508fb0282567c5ad47b35f67afd48f7) |
| eudaimonia | 105 | 71 | 34 | [e72282162dc3](https://github.com/ajreynol/eudaimonia/commit/e72282162dc3d824eb22252b6fc609fb56e0778a) |
| eunoia | 12 | 0 | 12 | [39928896e320](https://github.com/ajreynol/eunoia/commit/39928896e3201a4ada44c58f86bec7a0ab966def) |
| kanon | 152 | 20 | 132 | [81d48e94d9a5](https://github.com/ajreynol/kanon/commit/81d48e94d9a5dca1b80336446615159234835164) |
| koine | 57 | 13 | 44 | [a5df029607a3](https://github.com/ajreynol/koine/commit/a5df029607a3a36646f2c886c706141a361c5d3f) |
| logos | 714 | 15 | 3 | [c8165b2afd32](https://github.com/cvc5/logos/commit/c8165b2afd321ce8d4b168c270b1fb53388e16da) |
| paideia | 15 | 0 | 15 | [22ab9e1b919a](https://github.com/ajreynol/paideia/commit/22ab9e1b919a33549fe5b912381135c83d1de90c) |
| tachyon | 59 | 12 | 47 | [7b986bb2e678](https://github.com/ajreynol/tachyon/commit/7b986bb2e6781e52035afe4493a36fd843e3b326) |
| **Total** | **16,706** | **466** | **425** | |

The following commands reproduce each window at its recorded pin:

```sh
git rev-list --count --since-as-filter=2026-08-29T00:00:00-05:00 --until=2026-09-15T16:15:45-05:00 <pin>
git rev-list --count --since-as-filter=2026-09-15T16:15:46-05:00 --until=2026-09-20T14:09:31+00:00 <pin>
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="overview-dark.svg">
  <img alt="Commit counts for all fourteen repositories in the two recorded windows." src="overview-light.svg">
</picture>

## Scope and evidence

The primary analysis corpus contains **12 repositories and 1,545 commits**.
Its refreshed evidence has **707 candidate events** and **169 declared claims**,
plus the mechanical matches in the delta. Cvc5 and ethos supplement the census
with main-branch commit counts; their events and claims are not assessed here.

This is a quantitative census, with evidence stages 1–4 complete. It makes
no new assessments of the candidates. The [September 18 report](../2026-09-18/report.md)
retains its original ten-source scope and assessments. Candidate events and
mechanical matches need review before they support a judgement; their counts
alone do not establish undocumented work or inaccurate claims. Repository-wide
counts do not isolate when imported child-project content was first written.

[Pins and selection](corpus.json) · [Window counts and commands](figures.json) ·
[Candidate events](events.jsonl) · [Declared claims](claims.jsonl) · [Delta](delta.json).

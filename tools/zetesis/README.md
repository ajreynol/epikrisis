# zetesis

**What standard should guide this ecosystem's conduct, and what evidence would
let somebody check it?** Zetesis supplies reasoned assessments of that question
for the maintainer and for [martyria](../martyria/README.md), which applies them
to particular decisions.

> **No longer in the register (2026-12-08).** Kanon removed martyria and
> zetesis from the ecosystem register at kanon `c666d6b`, because most of
> their work had not changed since September. The files remain in epikrisis,
> but this project is no longer a registered child or part of the ecosystem.
> The footing below records how the project stood while it was registered.

**Footing:** `unadvertised-child` — exploratory assessments should not borrow
the parent's credibility as established results.

## Goals, in order

1. Read the current commitments and identify where permission, ethical
   justification and evidence come apart. The first current assessment is
   [the laws review of 2026-09-20](docs/laws-2026-09-20.md), especially Laws 9
   and 10.
2. Take standards from named external work and state the limits of applying
   them here. That review makes a limited start with the ACM Code; a broader
   standard for the ecosystem remains unestablished.
3. Specify the evidence a particular claim would need, and record missing
   evidence in [findings](docs/findings.md). A finding should name what would
   settle it, rather than end with an exhortation.
4. Test whether these assessments change a decision or improve its evidence.
   Martyria's [worked review](../martyria/docs/law-review-2026-09-20.md) is the
   first consumer of the current assessment. Use beyond this review is not yet
   demonstrated.

**Wishue:** determine whether making conduct checkable also makes the software
and its development more robust. The hypothesis remains open: records useful
for accountability may help diagnose failures, but collecting and reviewing
them also costs attention. A case where that record changes a diagnosis, or
where the added burden delays a needed repair, would be evidence. More polished
self-description would not.

## Out of scope

- Originating a general theory of ethical AI or certifying this ecosystem.
- Deciding whether another project's conduct is good, or ranking people.
- Authorizing investigations, contacting maintainers or publishing findings
  about external tools. Those are human decisions through the parent's normal
  channels.
- Creating a new approval gate for ordinary research or development. These
  assessments advise; they do not acquire authority by being written down.
- Inspecting external research whose eligibility under Law 9 is unestablished.
  Studying our rules does not create an exception to them.

## What it delivers and who maintains it

The dated laws assessment helps the maintainer and martyria distinguish
obligations from recommendations. The findings register identifies missing
evidence and what would settle each gap. Both live under `docs/`; the
[documentation index](docs/README.md) is the complete document list. Zetesis
has no executable command or script data to relocate.

Epikrisis's maintainer is responsible for these artifacts; agents may draft and
revise them under human direction. Refresh an assessment when the relevant law
changes or a real case challenges it, preserving the date and sources of the
earlier reading. No scheduled monitoring or new executable is implied.

**Why epikrisis is its home.** The parent already separates evidence from
judgement in repository histories. This project supplies the ethical questions
that a history or a passing mechanical check cannot answer. Its present
interface is Markdown read by people and martyria; it has no runtime imports,
CI integration or automatic outward channel.

The authority remains kanon's [laws](https://github.com/ajreynol/kanon/blob/main/docs/laws.md),
[policy](https://github.com/ajreynol/kanon/blob/main/docs/policy.md) and
[vision](https://github.com/ajreynol/kanon/blob/main/docs/vision.md), within their
stated scope. The role register at the reviewed revision assigns zetesis no
special role. This project may question the commitments without replacing them.
Neither it nor its parent has independent oversight merely because the work
occupies another directory or repository under the same maintainer.

**Child status permits useful work.** The policy read on 2026-09-20 permits
children to maintain shared artifacts and participate in their parent's work.
Our earlier claim that a useful dependency must graduate was too restrictive.
The present boundaries are a description of this project, not a restriction on
all children. Listing remains unadvertised; that does not make these files
private. Law 11's recorded basis for productivity remains a separate question,
addressed in the laws assessment.

## History and name

*ζήτησις* means inquiry or seeking. The project seeks a defensible standard;
it does not claim to have established one for the ecosystem as a whole.

Started by the maintainer on 2026-09-02 in anoieu, moved to kanon on
2026-09-15, and to epikrisis on 2026-09-17 in `fbde388`. Older entries retain
their original dates and repository context. The naming mistake and its
human review are preserved as [X1](../martyria/docs/witnessed.md#x1--a-name-claimed-without-looking-outside-the-register).

**Refreshed 2026-09-20 at the maintainer's request.** The useful work now is
reading commitments critically and specifying evidence for decisions under
them. The old claim that no external reading has begun is superseded by the
limited reading in the laws assessment; it is not replaced by a claim of
general ethical compliance.

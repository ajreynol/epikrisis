# martyria

**What should we do in this particular situation, and what can be shown about
our conduct?** Martyria assembles evidence and a position the maintainer can
use, drawing its general reasoning from [zetesis](../zetesis/README.md).

> **No longer in the register (2026-12-08).** Kanon removed martyria and
> zetesis from the ecosystem register at kanon `c666d6b`, because most of
> their work had not changed since September. The files remain in epikrisis,
> but this project is no longer a registered child or part of the ecosystem.
> The footing below records how the project stood while it was registered.

**Footing:** `unadvertised-child` — the cases and positions are exploratory
self-assessments, not credentials for the parent.

## Goals, in order

1. Review concrete work against the current commitments. The maintainer's
   2026-09-20 requests are answered in the
   [S7 on apodeixis](docs/stances.md#s7--apodeixiss-pause-and-the-boundary-it-has-chosen)
   and [S8 on member investigations](docs/stances.md#s8--membership-and-declared-defect-investigations).
   Revisit apodeixis when its permission record, disposition or results change;
   this assignment does not authorize starting its experiment.
2. Keep a position with its evidence, owner and conditions for revision in
   [stances](docs/stances.md). S5–S6 address eligibility and stop requests;
   S7–S8 apply them to apodeixis and member investigations.
3. Record what happened, including counter-cases, in
   [witnessed conduct](docs/witnessed.md), and answer complaints in
   [reports](docs/reports.md). A recommended action is not evidence it happened.

**Wishue:** a case in which a review demonstrably changes our conduct before a
mistake, with evidence beyond our own retrospective account. No such result is
claimed for this refresh.

## Out of scope

- Deriving general ethical principles; that is zetesis's inquiry.
- Deciding for external maintainers, grading people or certifying ourselves.
- Sending messages, filing external reports or opening an investigation on its
  own initiative. Human decisions and the parent's reporting discipline govern
  those actions.
- Treating a review as a mandatory gate, or a permission in the laws as an
  instruction to use it.
- Storing confidential investigation material in this public directory.
  Unadvertised work is still public when committed and published.

## What it delivers and who maintains it

The maintainer receives dated case assessments, positions and evidence records
for deciding what to pursue, pause, revise or end. The
[documentation index](docs/README.md) lists each document and its purpose.
Keep written records under `docs/`, the charter here, implementation and data
in the named feature directory, and launchers in the parent's `scripts/`.
After a move, update links from both children and check the complete indexes
as well as the parent's policy contract.
The [Laws 9–10 worksheet](docs/law-review-2026-09-20.md) can be reused for the
next decision without becoming a new approval gate.

Epikrisis's maintainer owns these records. Agents may prepare them under human
direction. Update a case when its evidence or governing commitments change;
retain historical decisions with dated corrections instead of rewriting them
as though today's position had always held.

**Why epikrisis is its home.** The parent's repository histories provide
evidence, zetesis supplies the general assessment, and this project connects
them to a decision. Its interfaces are the Markdown artifacts, links to
zetesis and the optional historical launcher named below. No workflow or CI
job runs the legacy program. Other readers can use the assessments without a
new service or a separate repository.

Kanon's [laws](https://github.com/ajreynol/kanon/blob/main/docs/laws.md),
[policy](https://github.com/ajreynol/kanon/blob/main/docs/policy.md) and
[vision](https://github.com/ajreynol/kanon/blob/main/docs/vision.md) remain the
authorities within their stated scope. The reviewed role register assigns
martyria no special role. Housing it in epikrisis gives it no judicial power
or independence from their shared maintainer.

## Standing permission to observe

The maintainer's grant of 2026-09-02 permits reading ecosystem artifacts and
recording observations without announcing each reading. It does not authorize
outward action or turn an account of artifacts into a judgement of people.

**That grant is bounded by the current laws.** An external tool is not made
internal by listing it. Law 9 governs external inspection; deliberately
searching for its defects also requires the human decision and declaration in
Law 10.1. Access to a neighbouring checkout, correspondence or unpublished
material does not supply either. Record the evidence needed for the case;
do not reproduce confidential correspondence or unnecessary personal data in
the public register. Silence per reading does not establish anyone else's
consent, and the grant is not permission to monitor people.

## The former sleep mechanism

[sleep/sleep.py](sleep/sleep.py) and [sleep/schedule.json](sleep/schedule.json)
survive in the named feature directory as legacy artifacts, with the
parent-level [scripts/martyria_sleep](../../scripts/martyria_sleep) launcher.
Martyria maintains all three; removing the child also requires handling the
launcher. **The ecosystem protocol was retired on 2026-09-17 and INST-1 was
withdrawn**, as recorded in
[kanon's history](https://github.com/ajreynol/kanon/blob/8aa8311ae583ef726ed1e346c713e4b02d44d6b0/docs/history.md#proto-18-was-retired-and-the-sleep-machinery-deleted--2026-09-17).
There is no current ecosystem duty to run this program or to observe its window.
S3 carries the correction; zetesis's F6 retains the unresolved question about
its defaults. The files are retained for that evidence, not offered as a
current service. They must not run in CI.

For an explicit historical invocation, use `python3 scripts/martyria_sleep`
from the repository root; `--health` preserves the summary interface. The
launcher replaces `tools/martyria/sleep.py`. It resolves the implementation
from its own location, and the implementation reads its adjacent schedule,
independently of the working directory. No current workflow calls it, and
moving it did not restore the withdrawn protocol.

The earlier charter argued that shared usefulness required graduation. The
current child-project policy permits shared tools and artifacts, so that
reason no longer holds. Reintroducing this particular mechanism would still
need a purpose and a human decision; changing the child policy did not revive
the withdrawn protocol.

## History and name

*μαρτυρία* means testimony or a witness's evidence. The records distinguish
what someone declared from what an artifact shows, and neither is a credential.

Started by the maintainer on 2026-09-02 in anoieu, held in kanon from
2026-09-15, and moved to epikrisis on 2026-09-17 in `fbde388`. Earlier entries
retain their original context: *this repository* means the host at the time.

**Refreshed 2026-09-20 at the maintainer's request.** S5 and S6 are reasoned
recommendations, not records of a human adoption or an external investigation.
The later apodeixis and pursuit reviews apply those questions to concrete
records. No new experiment, investigation or external contact was performed
by the reviews. Kanon adopted a shorter member-investigation law the same day;
S8 records the difference.

# martyria

**What should we do in this particular situation, and what can be shown about
our conduct?** Martyria assembles evidence and a position the maintainer can
use, drawing its general reasoning from [zetesis](../zetesis/README.md).

**Footing:** `unadvertised-child` — the cases and positions are exploratory
self-assessments, not credentials for the parent.

## Goals, in order

1. Review a concrete decision against the current commitments. Start with
   [the worked Laws 9 and 10 review](docs/law-review-2026-09-20.md): what the
   existing register establishes, what it does not, and what a future
   investigation would need to record.
2. Keep a position with its evidence, owner and conditions for revision in
   [stances.md](stances.md). The current recommendations are S5 on external
   research eligibility and S6 on investigations and stop requests.
3. Record what happened, including counter-cases, in
   [witnessed.md](witnessed.md), and answer complaints in
   [reports.md](reports.md). A recommended action is not evidence it happened.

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

| Artifact | Consumer and use |
| --- | --- |
| [Worked review and reusable case record](docs/law-review-2026-09-20.md) | The maintainer: examine eligibility, authorization, stopping and closure evidence before deciding. |
| [Stances](stances.md) | The person making a decision: a recommendation or historical decision, with its basis and revision conditions. |
| [Witnessed conduct](witnessed.md) | Readers of our record: dated testimony, cases and counter-cases with explicit evidential limits. |
| [Reports against us](reports.md) | The maintainer handling a complaint: record the claimed breach, answer and settling evidence. |
| [cvc5 request self-assessment](case-cvc5-12891.md) | A historical worked example of assessing our own conduct toward another project. |
| [Documentation index](docs/README.md) | Returning readers: locate the current review. |

Epikrisis's maintainer owns these records. Agents may prepare them under human
direction. Update a case when its evidence or governing commitments change;
retain historical decisions with dated corrections instead of rewriting them
as though today's position had always held.

**Why epikrisis is its home.** The parent's repository histories provide
evidence, zetesis supplies the general assessment, and this project connects
them to a decision. Its interfaces are these Markdown artifacts and links to
zetesis; no parent command imports it or uses its schedule, and no CI job runs
its legacy program. Other readers can use the artifacts without a new service
or a separate repository.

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

[sleep.py](sleep.py) and [schedule.json](schedule.json) survive here as legacy
artifacts. **The ecosystem protocol was retired on 2026-09-17 and INST-1 was
withdrawn**, as recorded in
[kanon's history](https://github.com/ajreynol/kanon/blob/8aa8311ae583ef726ed1e346c713e4b02d44d6b0/docs/history.md#proto-18-was-retired-and-the-sleep-machinery-deleted--2026-09-17).
There is no current ecosystem duty to run this program or to observe its window.
S3 carries the correction; zetesis's F6 retains the unresolved question about
its defaults. The files are retained for that evidence, not offered as a
current service. They must not run in CI.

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
The worked review is useful now; operational experience with it remains absent.

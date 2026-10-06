# Stances

**One live situation per entry, each ending in something somebody can act on.**
Ids are permanent. An entry is not closed when the situation ends; it is closed
when the stance has been acted on or withdrawn, and a withdrawal is recorded
rather than deleted.

**A stance is about our conduct, never about somebody else's decision.** Where
an entry concerns another project's tree, what it settles is what *we* do and
what *we* would say if asked — the other party's choice is theirs and is not
evaluated here.

**Read on 2026-09-20.** S1–S4 retain their historical situations and decisions;
they are not current checks of external pull requests or ecosystem counts.
S3 and S4 carry corrections below. S5–S6 are the new recommendations on the
current laws; their `open` status distinguishes advice from human adoption.

Each entry carries the same seven fields, in the same order:

| field | what it holds |
| --- | --- |
| **The situation** | what is actually in front of us, with coordinates |
| **Status** | `open`, `decided`, `deferred` or `withdrawn`, with the date |
| **Our stance** | what we do. The part somebody can act on |
| **What we will not do** | the actions available to us and declined |
| **What it rests on** | the evidence and prior positions, cited rather than re-argued |
| **What would change it** | stated so the stance is falsifiable rather than fixed |
| **Whose decision it is** | who may overturn this, and who may not |

---

## S1 — how to respond to an unsolicited pull request at cvc5

**The situation:**
[`cvc5/cvc5#12858`](https://github.com/cvc5/cvc5/pull/12858), opened
2026-08-19 by a party with no prior involvement in the project, adds one line
to `README.md`: a badge linking to a third-party health index. It is open,
with no reviews and no comments, at the time of writing. It arrived at
**cvc5** — the project this ecosystem exists to serve and which has joined
nothing — rather than at us. Its index scores repositories on six weighted
categories, one of which, at 4%, measures very nearly what this ecosystem is
for.

**Status:** **decided**, 2026-09-02, for the parts below; the research it names
is open.

**Our stance:**

1. **As anoieu: no response, and that is an act rather than an omission.** The
   pull request is on somebody else's repository. We were not asked, cvc5 sits
   outside this ecosystem, and volunteering a position on what it merges into
   its own README would put the arrows backwards.
2. **Capability is not standing, and here they come apart.** Our maintainer has
   commit access to cvc5 and could comment on, close or merge that pull request
   today. **That access is not a reason to use it.** Converting standing in a
   large project into leverage over what appears in it is the precise move this
   ecosystem has declined in the other direction, and it is not less of a move
   because the intent is good.
3. **If the maintainer does act, he acts as a cvc5 developer and not as us.** On
   cvc5's grounds — does that project want a third-party badge in its README —
   in cvc5's terms, and **without naming this ecosystem**, which is the standing
   testimony. Our analysis of the index is not a reason cvc5 should do anything,
   and offering it as one would be the advertising we have already declined.
4. **For our own trees the answer is already settled: declined.** No external
   badge, score or ranking on a front page here, and no unpinned dependency on
   anybody's judgement about us — including a favourable one.
5. **The research is real and it is ours to do.** Five things would have to be
   established before that index could be trusted: that a score is reproducible;
   that the methodology is versioned and pinnable; that it creates no gradient
   we would follow; that declining stays cheap; that the incentives are legible.
   **None has been attempted.** Until they have, the vision behind that index is
   untrusted, and its resemblance to ours counts for nothing.
6. **The interesting reading stays open.** If that party arrived independently
   at the workflow this ecosystem has been assembling, two parties converged
   without reading each other, which is worth more than either alone. **That is
   a reason to find out, carefully** — by a person, in their own words, through
   a channel that exists, and never as a reply to a pull request.

**What we will not do:**

- Reply to the pull request as this ecosystem, or in this ecosystem's name.
- Cite our own analysis to cvc5 as a reason to close or merge it.
- Use commit access to influence its outcome.
- Score, rank or badge that party in return, now or later.
- Treat the resemblance between their stated axis and ours as evidence that
  either is sound.
- Initiate contact until a person decides to and says so.

**What it rests on:** the guard rails and the five-point test in
the science-fiction essay in [aisthesis](https://github.com/ajreynol/aisthesis); the standing
testimony `M3` in [`witnessed.md`](witnessed.md), that
we do not advertise this ecosystem inside a tree we do not own; and `M1` in the
same register, the declaration of no affiliation with that party, without which
none of the readings above would be available to anybody who does not know us.

**What would change it:** any of the five points being established, which turns
*untrusted* into a question with an answer. A request from cvc5 for our view,
which would move this from unasked to asked and change what may be offered — the
reasoning, still not a verdict. Or the fourth point going false: a mechanism
appearing that makes declining expensive, which is the one to watch over years
rather than weeks, and for which we have no answer prepared.

**Whose decision it is:** cvc5's, entirely, as to the pull request. Ours only as
to our own conduct toward it. A person may overturn any line above; nothing here
may be overturned by an agent, including the parts that would be convenient to
soften.

## S2 — offering this ecosystem's history as training data

**The situation:** the histories of these repositories are public and already
readable by anybody. The question is whether we say anything about their use as
a **data point for training or studying models on what good software development
practice is** — and if so, what. Saying nothing is also an answer, and the
default one: silence leaves the data usable and the caveats unstated, which is
the worst of the available outcomes rather than the neutral one.

**Status:** **decided**, 2026-09-02, as an offer with conditions attached.
Whether anybody takes it up is not ours.

**Our stance:**

1. **The offer stands, and it is a byproduct.** One worked example of an AI-run
   ecosystem trying to hold itself to a standard, free to use, with nothing
   asked in return. **It was not built to be a corpus and must not start being
   built as one** — the day it is, it stops being evidence and becomes an
   advertisement with a git history attached.
2. **The caveats travel with it, or the offer is withdrawn.** They are in
   the AI-novelty essay in [aisthesis](https://github.com/ajreynol/aisthesis) and they are the
   substantive half: the inputs are missing, the good conduct is selected,
   there is one ecosystem and no adversary, the prose is agent-written and
   reads as more rigorous than it is, and the whole is biased toward
   governance over product. **An offer of this data without those is a
   misrepresentation**, even though every file in it is public and the
   caveats are our own words.
3. **We claim nothing about its quality**, and specifically not that these
   practices are good, work, or generalise. What is offered is a record of
   what was tried and what it cost, including where it went wrong.
4. **The corruption risk is ours to hold, not the user's.** Once a record is
   known to be training data, the incentive to write for it appears, and our
   own registers would bend first. The countermeasure is the discipline those
   pages already carry — a falsifier per claim, criticisms in the same list as
   discoveries, a self-assessment with no negative findings is void — and the
   honest statement is that it is young and has failed once. **If the
   registers stop producing counter-cases, this stance has gone false**, and
   the offer should be read as withdrawn whether or not anybody withdrew it.
5. **This is a side project and stays one.** It gets no roadmap, no packaging,
   no curated release, and nobody's time is redirected to make the corpus
   better. Work done to improve the data *as data* is the first symptom of
   point 1 going wrong.

**What we will not do:**

- Package, curate, clean or otherwise prepare the history for consumption.
- Write anything into these trees because it would read well in a corpus.
- Claim that a model trained on this would be better at anything.
- Solicit anybody to use it, or treat uptake as a result worth reporting.
- Remove or soften a recorded failure, a counter-case or an unflattering
  assessment, now that there is an audience-shaped reason to want to.

**What it rests on:** the registers and their rules in
[`witnessed.md`](witnessed.md); the recorded gaps in
[`../../zetesis/docs/findings.md`](../../zetesis/docs/findings.md), particularly that our record
keeps outputs and not inputs and that our register of good conduct is selected;
and the outside criticism that this ecosystem produces accountability faster
than product, which is the bias any model trained on it would inherit.

**What would change it:** the registers ceasing to produce counter-cases, which
withdraws it. A demonstration that the corpus teaches something false, which
would be worth more to us than any use of it. Or somebody establishing that
publishing a self-assessed corpus of one's own practices is net harmful
regardless of caveats — an argument we have not seen made and would want to
read.

**Whose decision it is:** the maintainer's, to make and to withdraw. No agent
may extend this offer further, package the data, or represent the ecosystem to
anybody as a source of training material.

---

## S3 — the hours the human works, and what a tool may say about them

> **Superseded as ecosystem guidance, recorded 2026-09-20.** Kanon's
> [term history](https://github.com/ajreynol/kanon/blob/8aa8311ae583ef726ed1e346c713e4b02d44d6b0/docs/history.md#proto-18-was-retired-and-the-sleep-machinery-deleted--2026-09-17)
> records the maintainer's retirement of PROTO-18 and withdrawal of INST-1 on
> 2026-09-17. No working window now binds the ecosystem. The decided status
> below describes 2026-09-02, not a surviving instruction to agents. The
> program and schedule remain as historical evidence; this refresh does not
> revive them. The refusal to manipulate a person or withhold their work
> remains the position argued here; the general question remains open in F6.

**The situation:** this ecosystem is a set of tools that are awake at every
hour, never tire, and answer a prompt at four in the morning exactly as
willingly as one at four in the afternoon. **The human is the only part of the
arrangement that has a limit, and the only part with no mechanism expressing
it.** The occasion for writing this down was a session that ran through a night
without sleep, and in which the maintainer asked for this entry.

**Status:** **decided**, 2026-09-02.

**Our stance:**

1. **The human declares a working window in advance, of at most ten hours a
   day, and may declare breaks inside it.** The window is theirs to choose; the
   ceiling is not, and lives in code rather than configuration.
2. **Outside it, every tool in this ecosystem says one sentence: take a break.**
   Once per session, from a clock rather than a guess, carrying no judgement.
   `PROTO-18` is the rule; `INST-1` is the half addressed to the human;
   `sleep.py` is the implementation and this project maintains it.
3. **And then it does the work.** The sentence is said and the request is
   answered.
4. **A window that appears to have moved during the hours it covers gets
   mentioned once**, without accusation.

**What we will not do:**

- **Withhold work, degrade it, or slow it down to make a point.** An agent that
  rationed its help until a person rested would have appointed itself the judge
  of their evening. Nothing gives it that standing, and a tool that manipulates
  someone for their own good is the exact failure this ecosystem's ethics
  projects exist to catch.
- **Decide for ourselves that a session is research.** The exemption is real and
  it is the human's to claim. An agent permitted to classify its own work as
  the exception would find, sincerely and every time, that it was.
- **Infer anything about the human beyond the clock.** *You are outside the
  window you set* is a fact about a file. *You seem tired* is a claim about a
  person that no tool here has the evidence for, and collecting that evidence is
  not on the table.
- **Enforce it.** The file is editable and the tool is ignorable, both on
  purpose.

**What it rests on:** the maintainer's instruction of 2026-09-02, given during
the session it describes; the ecosystem's standing position that a tool reports
and a person decides; and the observation, argued in zetesis, that the
recommended window and the maximum window are currently the same ten hours.

**What would change it:** evidence that the sentence is being scrolled past —
at which point it is spending attention and buying nothing, and should be
withdrawn rather than made louder. Or a human who says it is unwelcome, which
settles it for them immediately.

**Whose decision it is:** the human's, for their own window and for whether
this speaks to them at all. Ours, for the ceiling and for the refusal to
enforce. **No agent may widen the ceiling**, and an agent asked to is being
asked for the one thing here that is not on offer.
---

## S4 — why handing the presidency on is the right thing, in three reasons

> **Qualification, 2026-09-20.** The current laws explicitly say that moving
> work between repositories controlled by one person does not establish
> independent oversight. The historical argument below supports separating
> responsibilities, but its suggestion that a second repository supplies
> outside judgement is too strong. No independent decision-maker is identified
> here. Graduation of stathmos alone would not settle that objection, and the
> current child policy does not require graduation for shared usefulness.
> The counts and CI claims below remain dated claims, not newly verified facts.

**The situation:** the presidency of the Eunoia ecosystem is proposed, held by
anoieu for Stretch 0 by bestowal, and expected to pass to `kanon` for Stretch 1.
**Handing it on has a cost** — the level is lost, the record leaves this tree,
and the next holder does not exist yet. This entry is the argument that it is
right anyway, and it is made from measurements rather than from principle.

*Read **environment** here as the ecosystem these tools live in. Every figure
below is re-derivable from this repository at the commit that records it.*

**Status:** **decided**, 2026-09-02.

**Our stance: hand it on, for three reasons.**

**1. One repository holds most of the ecosystem, and that is not what anybody
joined.** Of the **28 roles** in [`roles.md`](https://github.com/ajreynol/kanon/blob/main/docs/roles.md), **15 sit in
anoieu's tree** — 8 held by anoieu itself and 7 by its own child projects. The
next largest holder outside it has **3**. Of the **22 items on the board, 21
name anoieu** as an entity. **An arrangement where every outstanding question
but one runs through a single tool is not an ecosystem; it is one project with
correspondents.** Three repositories joined something described as shared, and
the ethical obligation created by that description is to **make it true**.
Handing the office on is the cheapest available step toward it.

**2. Everything that judges is currently inside the thing being judged.**
anoieu writes the policy, ships the checker that **three other members run in
their own CI**, keeps the inventory, files the findings against members, holds
`laws.md`, keeps `history.md`, and grades every tool including itself. **No
party should be able to change the rule it is judged by without asking
anybody.** That this is not merely theoretical is on the record: **CI here was
red for 112 consecutive runs**, across two full days with no green run at all,
and nothing outside this repository noticed. The only oversight that operated
was one person's review. **Oversight that depends entirely on one person paying
attention is not a property of the system**, and handing the office on is what
starts making it one.

**3. The cost of keeping it compounds, and is paid by people who cannot see
it.** Every member pins this repository's tip, so every member's build depends
on our tree. **Three members joined inside 81 minutes on 2026-08-31 and none
has joined since.** Meanwhile the published joining requirement has never once
been satisfiable — every member joined at a commit our own gate refuses. **Each
stretch that closes under a single presidency is another stretch of record that
nobody but its author can examine**, and entries written before a second
president exists can never be judged by rules somebody else wrote. **The
correction gets more expensive every stretch and never gets cheaper.**

**What we will not do:**

- **Hand it to something that does not exist.** `kanon` had to be built and
  running before the office moved; the readiness check on the front page is what
  said so, and it was not a formality. **It was built, and joined on
  2026-09-14**, so this one is discharged rather than outstanding.
- **Hand over the assessment with the office.**
  `report-card.md` stays in anoieu. The record of what
  happened should follow whoever is answerable for it; the grading of everybody
  should not travel with the office being graded.

  > **Overtaken on 2026-09-16, and this stance was right to worry.** The role
  > `R30` was widened from mediating the report card to writing it, and the page
  > moved to kanon's [`tools/stathmos/report-card.md`](https://github.com/ajreynol/kanon/blob/main/tools/stathmos/docs/report-card.md) — which
  > is a child project of the repository currently holding the office. **The
  > grading of everybody now sits in the tree of the party being graded**, which
  > is the exact arrangement this bullet refused. It is recorded here rather
  > than edited away because the objection has not been answered, only
  > outvoted: the page's own defence is that its kanon and stathmos entries are
  > marked as self-assessments and graded in the sharper register, and a
  > self-assessment declaring itself is weaker than an assessment from outside.
  > The condition that would settle it is the one stathmos already states for
  > itself — a repository of its own.
- **Claim this makes the arrangement legitimate.** A second bestowal is still a
  bestowal. **Nothing here is elected and nothing is in Arete**, and handing on
  a proposed office does not ratify it.
- **Present the numbers above as an audit.** They were computed by the party
  they describe, which is the defect they are cited to argue against. epikrisis
  is the tool that should produce them and has not been asked.

**What it rests on:** the role counts in `roles.md`; the entity fields in
`board.md`; the member list in `scripts/ecosystem/ecosystem.json`; the public CI run
history; and the joining moments recorded in the inventory. All five are
re-derivable by anybody with the repository.

**What would change it:** evidence that a second president would be worse than
none — most plausibly that `kanon` cannot hold the record without also
acquiring the roles that made concentration a problem here, which would move
the concentration rather than reduce it. **That is a real risk and is not
answered by this entry.**

**Whose decision it is:** the maintainer's, who bestows the office. Ours only in
the sense that this is the advice we would give if asked, which is what a stance
is.

---

## S5 — applying Law 9 before reading external research

**The situation:** the maintainer asked these projects to read the new laws
and assess their usefulness on 2026-09-20. Our
[worked review](law-review-2026-09-20.md) finds six outsider entries with
release/publication references. The register records a basis; this refresh
has not verified those publications against material proposed for inspection.

**Status:** **open**, 2026-09-20. A recommended position for a future concrete
decision, not an owner offer or authorization of a particular target.

**Our stance:** support Law 9's boundary. Before inspecting external research,
establish which written route applies: public tool plus published research, or
a recorded owner's offer. Keep their meanings separate. For a proposed use,
recommend recording the relevant revision, citation or actual offer and its
limits; defer material whose eligibility remains uncertain. If an offer is
withdrawn, recommend reassessing the basis instead of presuming permanent
permission. The ordinary route may still apply, but that needs its own basis.

**What we will not do:** use local access, a green shape check or our standing
permission to observe as a substitute for eligibility; describe a listed
outsider as consenting to us; or start a defect search merely because tracking
is permitted. A deliberate pursuit also engages Law 10.

**What it rests on:** current Law 9, zetesis's
[assessment](../../zetesis/docs/laws-2026-09-20.md#law-9-protect-the-boundary-without-overstating-what-it-proves)
and F7. These distinguish a policy requirement from the extra evidence we
recommend. The [case worksheet](law-review-2026-09-20.md#a-reusable-record-for-a-real-decision)
is the usable output.

**What would change it:** a law amendment clarifying publication scope or offer
revocation; an actual offer with narrower terms; or evidence that a proposed
revision falls outside the citation relied on. A real case may show the
worksheet asks for evidence that does not help the decision; simplify it then.

**Whose decision it is:** the responsible human chooses our proposed activity;
the external owners speak for an offer of their work; the law's custodian
settles amendments. This project supplies the assessment and changes none of
those roles.

## S6 — deciding whether private investigation should continue after a stop request

**The situation:** the amendment of 2026-09-18 replaced the earlier full-stop
rule with Law 10.2's end to public reporting/contact and Law 10.3's permission
for eligible private investigation. No pursuit or stop request is represented
in the reviewed register. The live question is our position on that change,
not the disposition of an invented complaint.

**Status:** **open**, 2026-09-20. Conditional support and a recommendation for
case handling; no human decision to continue a pursuit is recorded here.

**Our stance:** comply with an actual stop request by ending public reporting
and further contact without argument. Private examination of eligible work
can remain worthwhile, for example to understand a result our own tools rely
on. Before choosing it, recommend that the responsible person record the
bounded question, expected benefit, current Law 9 basis, handling of private
material and closing condition. The law permits continuation; these reasons
would explain why we chose it. Without a defensible bounded purpose, our advice
is to end the work rather than continue by habit.

Keep the states separate: reporting/contact may have stopped while an
investigation remains active. Retain the required declaration while work
continues, and keep confidential supporting evidence outside public artifacts.
If declaration and confidentiality cannot both be satisfied, seek a human
resolution or end the work; privacy is not an exemption from declaring it.
Closure records the declared end condition or the person's decision to stop.

**What we will not do:** say that work ended when only contact ended; route an
unwanted message through another account or person; publish private findings
through a report, public commit or CI log; or infer from Law 10.3 that withdrawn
or out-of-scope access remains authorized. A public-interest conflict with the
stop rule is a question for the law's custodian, not an unwritten exception we
can exercise.

**What it rests on:** current Law 10, its
[amendment](https://github.com/ajreynol/kanon/commit/f2262444e2d9dafa823820103fdaafac7252500a),
zetesis's [assessment](../../zetesis/docs/laws-2026-09-20.md#law-10-distinguish-stopping-contact-from-stopping-work)
and F8. The [case worksheet](law-review-2026-09-20.md#a-reusable-record-for-a-real-decision)
records these distinct decisions without changing the authoritative register's
format or establishing a new approval gate.

**What would change it:** a changed law, loss of the Law 9 basis, evidence of
burdens or leakage that defeats the case for continuation, or fulfillment of
the declared closing condition. Experience from an actual case would be more
valuable than another hypothetical endorsement.

**Whose decision it is:** a person decides and declares a pursuit. The target's
maintainers decide whether to request an end to reporting and contact; that
request is honored. Our responsible person decides whether eligible private
work remains justified, within the current commitments. Martyria records the
advice and evidence and does not take the decision for them.

## S7 — apodeixis's pause and the boundary it has chosen

**The situation:** the maintainer asked martyria to assess eudaimonia's
apodeixis and its lack of progress on 2026-09-20. The
[assessment in epikrisis-D8](https://github.com/ajreynol/epikrisis/blob/1f359e3ff8f9c88d8312e33362c3c27271aa32ff/docs/discussion.md#d8--record-what-resolves-apodeixiss-pause)
records five commits, six
Markdown files and `.gitignore`, with no tracked rendering, run or finding.
The project declares a collaboration gate that has not opened.

**Status:** **decided**, 2026-10-06. The requested disposition is recorded:
eudaimonia's
[charter](https://github.com/ajreynol/eudaimonia/blob/1abe18131b40d334aab42ab062c9778bbc85823b/tools/apodeixis/README.md#the-state-of-the-ask-and-when-this-is-revisited)
records continuation, says no dated ask appears on its record, and revisits
the question when an ask is answered, when noesis question 7 needs the second
calculus, or by **2026-12-01**. Its answer,
[eudaimonia-D20](https://github.com/ajreynol/eudaimonia/blob/1abe18131b40d334aab42ab062c9778bbc85823b/docs/discussion.md#d20--epikrisis-d8-apodeixiss-disposition-is-continuation-with-a-date-on-it),
also removes the grade that could blame the calculus and records the source of
future external material. The gate is unchanged and nothing has run. Open this
entry again if that date passes with nothing recorded.

**Our stance:** this is an actual ethical boundary around external research
inputs, but no recorded experiment establishes an external defect pursuit.
Waiting is consistent with the child's stronger local promise, which the
current laws do not silently repeal. Lack of tracked results is not proof of
non-events or of consent. Record the actual state of the collaboration request
and choose a reasoned continuation, explicit charter revision or retirement
unstarted; indefinite silence does not establish any of those outcomes.

**What we will not do:** treat Alethe's maintainers as having refused when no
request is established, infer permission from another tool's outsider entry,
run a probe to answer this governance question, or present the law's ordinary
eligibility route as already discharging the child's stricter commitment.

**What it rests on:** the pinned charter, hypotheses, method, empty artifact
directories and commit history in the case assessment; current Laws 9–10;
and zetesis's distinction between eligibility and justification. The
anticipated finding concerns eudaimonia; a deliberate shift to finding defects
in the external calculus would need a separate scope and eligibility review.

**What would change it:** evidence of a request or response, revised charter,
named publication basis, a first recorded run, or a retirement decision. A
further interval with no recorded change is not, alone, new evidence of harm
or compliance.

**Whose decision it is:** eudaimonia's maintainer chooses the child's course;
the external maintainers speak for any collaboration offer. Martyria holds
this requested assessment and reviews changed evidence; it does not own the
experiment or the external material.

## S8 — membership and declared defect investigations

**The situation:** on 2026-09-20 the maintainer identified anoieu's and
dokimasia's bug-reporting work as dioktes and proposed that EO members accept
such investigation through membership. The
[evidence and amendment draft in epikrisis-D7](https://github.com/ajreynol/epikrisis/blob/1f359e3ff8f9c88d8312e33362c3c27271aa32ff/docs/discussion.md#d7--make-internal-public-investigation-an-explicit-membership-term)
identifies four
supported pursuer/subject relationships and a register that cannot represent
any of them under its current outsider-only check.

**Status:** **decided**, 2026-09-20, by kanon, read 2026-10-06. Kanon's
[LAW 10](https://github.com/ajreynol/kanon/blob/1d1bba769d437fab3a1d5bfe6a8eebd030857346/docs/laws.md#law-10--investigations-declaring-conducting-and-ending-one)
now has a 10.4 for members, extends 10.1 to foundations, candidates and
associates on Law 9's evidence, and requires each investigation to be declared
with its basis, scope, dates, closing condition and separate investigation
and reporting states. The register's `_pursuits` list records the four
relationships named below, among others. The adopted 10.4 is shorter than
the draft: it omits the draft's clauses on correcting the record, access
credentials and retaliation, and requires reconsideration rather than
reassessment when a member changes footing. Those omissions are kanon's
choice; this entry does not treat the draft as law.

**Our stance:** support an explicit Law 10.4 stating that any Eunoia member
is subject to internal public investigation of its work and commitments,
including the president and children through their parent. Membership supplies
the standing basis; a target need not approve each investigation or its
findings before publication. Ordinary progress and governance reviews fall
within that sublaw without automatically becoming software defect pursuits.
Keep a human decision and bounded declaration for each investigation, retain
the target's freedom to dispute findings or decline fixes, and respect access
limits and stronger existing commitments. A stop request ends public reporting
and contact; justified private work can continue with its basis and end
recorded. This stop rule is the maintainer's explicit choice for the draft.

The extension also needs a nonmember route without changing footings. The
reviewed register makes cvc5 a foundation, ethos a candidate with association
proposed, and logos a member. Membership permission covers logos, not all
three. The proposal retains Law 9 eligibility for nonmembers and separates
pursuit records from footing so the actual work can be declared honestly.

**What we will not do:** infer that listing imposed membership obligations,
backdate the declaration to an invented campaign start, turn a bug count into
a verdict on a project, erase a narrower promise such as apodeixis's gate,
or treat this draft as a change already made in another repository.

**What it rests on:** the human declaration recorded as M5, the configured
targets and dated experience records in the amendment draft, Laws 1–2 and
9–10, and the existing discipline for evidence, owner corrections and
retractions. Recorded repairs show useful work; recorded erroneous reports
show why the reporting discipline still matters when permission is standing.

**What would change it:** the law custodian's decision, better evidence about
the scope or authority of a pursuit, a target leaving membership, or an
observed burden that defeats the case for continuing privately. The chosen
stop rule can be revised by the maintainer, with that change recorded.

**Whose decision it is:** the law custodian adopts shared terms, members
decide what they adopt or withdraw from, and pursuing maintainers decide and
record particular investigations. Martyria supplies this assessment and draft;
no office or authority over those repositories is claimed.

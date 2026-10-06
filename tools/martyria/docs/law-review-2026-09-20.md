# Laws 9 and 10: worked review — 2026-09-20

**Result:** our register records the ordinary Law 9 basis for six outsiders,
and declares no active `dioktes` investigation. That is a finding about our
record, not verification of those tools or proof that nobody is investigating
them. There is no target-specific pursuit to approve or close in this review.

**Later on 2026-09-20:** the maintainer identified anoieu's and dokimasia's
existing defect searches as dioktes. The
[follow-up review and policy request, epikrisis-D7](https://github.com/ajreynol/epikrisis/blob/1f359e3ff8f9c88d8312e33362c3c27271aa32ff/docs/discussion.md#d7--make-internal-public-investigation-an-explicit-membership-term)
records the
evidence and why today's outsider-only register does not represent it. The
empty-register observation here must not be read as absence of real pursuits.

The maintainer asked to refresh the ethics projects, read the new laws and
assess their uses. This review answers that request using our own artifacts.
It does not inspect an external tool's code, ask its owners for anything or
start an external defect search.

## Evidence and scope

Read the clean local kanon checkout at
[`8aa8311ae583ef726ed1e346c713e4b02d44d6b0`](https://github.com/ajreynol/kanon/commit/8aa8311ae583ef726ed1e346c713e4b02d44d6b0)
and epikrisis at
[`447ddb1657ed55a7c974d00a5279cb07eccc1945`](https://github.com/ajreynol/epikrisis/commit/447ddb1657ed55a7c974d00a5279cb07eccc1945),
before this refresh. The [laws assessment](../../zetesis/docs/laws-2026-09-20.md)
records the governing text and reasoning; S5 and S6 in
[stances.md](stances.md) state the recommendations.

| Our artifact | Observation | What remains unestablished |
| --- | --- | --- |
| [Ecosystem register](https://github.com/ajreynol/kanon/blob/8aa8311ae583ef726ed1e346c713e4b02d44d6b0/scripts/ecosystem/ecosystem.json) | `ddsmt`, `murxla`, `carcara`, `lfsc`, `lean-smt` and `isarare` have public repository URLs and publication citations. No entry carries `volunteered` or `dioktes`. | This reading did not verify the cited papers, their correspondence to any intended revision, an owner offer or an actual investigation. |
| [Status audit](https://github.com/ajreynol/kanon/blob/8aa8311ae583ef726ed1e346c713e4b02d44d6b0/tools/stathmos/audits/status_audit.py), `owner_volunteered` and `outsider_trackable` | Tests offer shape and recorded release/publication values. | A valid record is not evidence that its author had authority or that a citation covers the material to be read. This is a stated limit of the audit, not a defect verdict. |
| Register's `dioktes` description | A string records when pursuit began and what closes it; the field is removed when investigation ends. | No structured representation of a stop request, authorizing person or continued private work. The law does not require those extra fields; our proposed review needs the supporting evidence somewhere. |
| [Martyria charter before refresh](https://github.com/ajreynol/epikrisis/blob/447ddb1657ed55a7c974d00a5279cb07eccc1945/tools/martyria/README.md) | Describes PROTO-18 as binding and shared usefulness as a reason to graduate. | These claims are stale: the protocol was retired and the current policy permits useful children. Corrected in the charter; recorded as X3. |
| [Historical S4](stances.md#s4--why-handing-the-presidency-on-is-the-right-thing-in-three-reasons) | Argues for moving the presidency and separating assessment. | Moving between repositories under one maintainer does not establish independent oversight. The dated correction preserves the old argument while narrowing what it supports. |

Reproduce the register observation from a checkout containing the pinned commit:

```sh
git -C /path/to/kanon show 8aa8311ae583ef726ed1e346c713e4b02d44d6b0:scripts/ecosystem/ecosystem.json |
python3 -c 'import json,sys; d=json.load(sys.stdin); print("outsiders:", sorted(k for k,v in d.items() if isinstance(v,dict) and v.get("status")=="outsider")); print("offers:", sorted(k for k,v in d.items() if isinstance(v,dict) and "volunteered" in v)); print("pursuits:", sorted(k for k,v in d.items() if isinstance(v,dict) and "dioktes" in v))'
```

Expected: the six outsider ids above; empty offer and pursuit lists. The command
reads our declaration. A wider claim about ecosystem behaviour would require
different evidence.

## A reusable record for a real decision

This is a worksheet for a person considering a particular action, not a new
approval requirement or a replacement for the authoritative register. Fill only
what the case needs. Write `unknown` when evidence is absent and distinguish
our recommended safeguards from the actual law. Confidential material belongs
in an appropriately restricted record, never in these public Markdown files.

| Question | Evidence or decision to record |
| --- | --- |
| What work, by whom? | Pursuing repository, responsible person, target and a bounded question. Tracking our position and actively seeking their defects are different activities. |
| Which commitments apply? | Law revision, relevant research boundary under Law 8, and applicable reporting policy. |
| Why may we inspect it? | Public repository and publication tied to the intended material, or the dated owner's offer with its scope. Record which route applies; access alone is insufficient. |
| What remains unknown? | Publication/revision match, authority to volunteer, limitations or withdrawal of an offer. Resolve eligibility before inspecting uncertain material. |
| If pursuing defects, who decided and declared it? | Human decision, link to the target's register declaration, start date and closing condition under Law 10.1. This worksheet alone is not the declaration. |
| What makes the work worthwhile? | Expected benefit to our work or its users, foreseeable burdens, a smaller alternative and why the proposed scope is proportionate. Recommendation from zetesis, not an extra enacted law. |
| Has a stop request arrived? | Date, scope, evidence and what reporting/contact was stopped. Keep private correspondence private; a public record need not quote it. |
| Does the work continue? | Separate `investigation: active/ended` from `reporting and contact: permitted/stopped`. If private work continues, record the person's reason, current Law 9 basis and protection against public outputs. |
| Has the eligibility basis changed? | Withdrawal or expiry of an offer, new publication evidence or a change in material. A stop request alone is not automatically a withdrawal, and withdrawal does not settle whether the ordinary route applies. |
| What closes it? | Evidence that the declared closing condition occurred, or a dated decision to end the work, and the corresponding register update. Ending contact alone is not closure of continuing private work. |
| What can we honestly report? | An assessment of our conduct, remaining uncertainty and any contrary evidence; distinguish recorded decisions from observed acts. |

For an actual pursuit, preserve enough history to explain a later change of
state. Access restrictions and necessary redactions may limit outside
verification; say that limit rather than claiming the public record proves
private conduct. If the required declaration and confidentiality cannot both
be respected, the worksheet cannot solve that conflict by labelling the work
private.

## Boundary examples

These are hypothetical applications of the current text, not events in the
register and not permission to act on a target.

| Situation | Reading and recommended disposition |
| --- | --- |
| Public repository, publication unknown, no owner offer | Law 9 eligibility is unestablished. Keep it out of the outsider register and do not inspect/track its research. |
| Owner offers an unreleased tool for a stated comparison | Record the actual offer; release/publication can remain `unknown` or be `none` where absence is established. Use only material and purposes the offer covers. |
| Eligible comparison becomes a deliberate defect search | Law 10 requires a person's decision and a declared pursuit with a closing condition. A previous tracking entry supplies neither. |
| Maintainer asks us to stop; eligibility remains | Public reporting and contact end. Law 10.3 permits private work, but S6 recommends a separate reasoned decision about whether to continue. Do not call continuing work ended. |
| Offer withdrawn; public release/publication still unestablished | Recommend stopping work that depended on the offer. The law lacks a revocation procedure; that gap is not evidence the old offer remains effective. |
| Private continuation would write into a public report or CI log | That output would not be private. Change the handling before continuing, or end the work. An unadvertised directory is insufficient. |
| Declared closing condition is met | End the pursuit and record closure; a new question must not silently extend the old declaration. |

## Use and limits

The immediate consumers were the maintainer considering these recommendations
and martyria's S5/S6. The subsequent apodeixis and pursuit assessments apply
the distinctions to real records. They do not yet establish that the worksheet
changed operational conduct or saved review effort; no new investigation is
needed merely to test it.

The negative result matters: a record with no declared pursuits cannot validate
our handling of a stop request. There is no basis here for a compliance badge,
an automatic stop detector or an assertion of independent oversight. The
corrections to our own stale guidance are the concrete result already obtained.

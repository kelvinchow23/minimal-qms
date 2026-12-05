---
id: SOP-003
title: Design review
rev: A
status: draft          # draft until released with QMS-rev A
owner: Quality lead
standard: ISO 9001:2026 # clause refs not yet checked against the purchased text
---

# SOP-003 Design review

Each section ends with its basis: *ISO §x.y* (required by the standard) or *minimalQMS
choice* (may be changed by teams using minimalQMS). Background: `docs/REVIEW-MODEL.md`.

## 1. Purpose
To verify that a design meets its requirements and controls its risks, to record the
decisions, and to give the approver an informed yes or no.
*Basis: ISO §8.3.4*

## 2. Scope
Formal reviews at gates G1–G4 (SOP-004) and for design changes that require formal review
(SOP-001), plus check-ins between reviews. G0 is passed by an approval, not a review; its
approval is recorded the same way, as `DR-001` with minutes only, so every gate has a record
in one place.

## 3. Types of interaction

| Type | Purpose | Record | Approval |
|---|---|---|---|
| **Check-in** | Report what changed, who changed it and what is next | `worklog.md` | No |
| **Working decision** | Direct the work | `worklog.md` when significant; included in the next review package | No |
| **Formal review** | Approve a set of changes or pass a gate | `02_design/reviews/DR-nnn/` | Yes |

Only a formal review approves.
*Basis: minimalQMS choice*

## 4. Review package
The author, usually an agent, prepares `DR-nnn/package.md` using SOP-003-A01. The package
contains:
- **Scope:** items and revisions reviewed (from → to), CAD versions, ECRs and gate.
- **Change groups:** for each group, what changed and why, who made the change (human,
  agent, or agent directed by a human), links to the files, visuals where useful
  (before/after renders, annotated screenshots, PCB layer images), and the requirements
  and risks affected.
- **Independent findings:** from a fresh agent session with no memory of the design work.
- **Open items:** carried-over actions, known gaps, and the open lines of the findings list
  (section 6a) by ID.
- **Gate checklist:** at a gate review, the answer to each question in the gate checklist
  (SOP-004-A06), with links to the evidence.

Keep the review short enough to be read. Every decision is pre-filled with the agent's
recommendation and a one-line reason, so the approver corrects instead of composing. The
package shows at most five findings that matter; the rest are in the findings list. Findings
about minimalQMS itself are not in a product review (section 6a). At the agent-driven and
balanced levels the package and the minutes are one file, `DR-nnn/review.md` (SOP-004
section 3a).

**Review copy.** The approver may read and comment on a copy of the package in a tool that
allows comments (a shared document). The record stays in the repository: the package as
reviewed, with a link to the copy; each comment answered in the copy and its outcome written
into the minutes in the approver's words. The copy is a convenience, not the record.

*Basis: ISO §8.3.4. The package format and independent agent review are a minimalQMS
choice (SOP-001 section 8).*

## 5. Walkthrough
1. The agent presents each change group in turn. The approver questions and challenges it.
2. The approver gives each group a disposition: accept, reject (with reason), or accept
   with action (`A-nnn`, with an owner).
3. The approver accepts or rejects each independent finding, with a reason for rejection.
4. The agent asks one question that names exactly what is being approved, e.g. *"Approve
   DR-004: PRX-0002 rev B, 5 groups accepted, 1 with action A-012?"*
5. The approver answers yes or no. The answer is the approval (SOP-001 section 7).

Conduct the review in an agent tool that keeps the session, so the approval can be quoted
with its date and time (SOP-001 section 7).
*Basis: ISO §8.3.4, §8.3.6. The walkthrough format is a minimalQMS choice.*

## 6. Records
`DR-nnn/` contains:
- `package.md` as reviewed, with its visuals;
- `minutes.md`, generated using SOP-003-A02, with participants (humans, and agents with
  their models), the disposition of every group and finding, actions, and the decision,
  with the approval quoted, its date and time, and where the conversation is kept. The raw
  transcript is not committed to a public repository (SOP-001 section 7).

The minutes are merged by a human through a PR (SOP-001). An action remains open until it
is closed with evidence or carried forward at the next gate.
*Basis: ISO §8.3.4, §8.3.6. Quoting the approval is a minimalQMS choice.*

## 6a. Findings list
Every finding about the product is kept in one list, `02_design/reviews/findings.csv`
(SOP-003-A04), whatever raised it: a review, an independent check, a build, a test, or the
as-found inventory of an adopted design (SOP-004 section 7a). Each line has an ID (`F-nnn`),
the date, where it came from, the finding, the agent's recommendation with a one-line reason,
the human's decision (accept, reject with a reason, or defer to a named gate or iteration),
who decided, the status, and the record that holds the detail.
- The agent adds lines and recommendations. Only the human decides.
- A gate approval is not asked while a line raised before that gate is undecided: each is
  decided or deferred first.
- A review package lists the open lines by ID instead of repeating them.
- Findings about minimalQMS itself are kept apart, in `qms/qms-findings.csv`.

*Basis: ISO §8.3.4 (problems found in reviews and the actions taken are recorded). One list
is a minimalQMS choice.*

## 7. Check-ins
The agent adds a short entry to `worklog.md` (SOP-003-A03) after each work session, or more often when
useful: what changed and who changed it, what is next, what is blocked, and items for the
next review. The entry also records the time spent in the session, by activity (SOP-004
section 8): the agent's working time, and the human's hands-on time. The agent estimates the
human's time from the session's own record (e.g. the times of the human's messages), states
it, and the human corrects it; where there is no such record, the agent asks. Time spent on
the QMS itself (procedures, work instructions, the parts library, the lab repository, tools)
is entered apart from the product's time. No other reply is required.
*Basis: minimalQMS choice. Supports ISO §7.1.6.*

## Appendices
Appendices are forms and templates that belong to this SOP. They carry the SOP's revision
and change only through a revision of this SOP.

| ID | Title | File | Used in product repos as |
|---|---|---|---|
| SOP-003-A01 | Review package | [SOP-003-A01-review-package.md](SOP-003-A01-review-package.md) | `02_design/reviews/DR-nnn/package.md` |
| SOP-003-A02 | Review minutes | [SOP-003-A02-review-minutes.md](SOP-003-A02-review-minutes.md) | `02_design/reviews/DR-nnn/minutes.md` |
| SOP-003-A03 | Work log | [SOP-003-A03-worklog.md](SOP-003-A03-worklog.md) | `worklog.md` |
| SOP-003-A04 | Findings list | [SOP-003-A04-findings.csv](SOP-003-A04-findings.csv) | `02_design/reviews/findings.csv` |

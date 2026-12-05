---
id: SOP-007
title: Test and release
rev: A
status: draft          # draft until released with QMS-rev A
owner: Quality lead
standard: ISO 9001:2026 # clause refs not yet checked against the purchased text
---

# SOP-007 Test and release

Each section ends with its basis: *ISO §x.y* (required by the standard) or *minimalQMS
choice* (may be changed by teams using minimalQMS).

## 1. Purpose
To verify that each built unit meets its requirements before release, using suitable
equipment, and to record who released it.
*Basis: ISO §8.6, §8.3.4, §7.1.5*

## 2. Scope
Testing and release of every unit built under SOP-006, and the test equipment used.
Design validation is planned through requirements and gates (SOP-004).

## 3. Test procedures
Each requirement verified by test (SOP-004) refers to a test procedure
`02_design/test_procedures/TP-nnn.md`, issued in appendix A03 of the build document. A test procedure states the setup, the equipment,
the steps, and for each measurement the limits and the requirement checked. Test
procedures are controlled documents (SOP-001) and are approved at G2 (design freeze).

**Hardware bring-up comes first.** The test that releases hardware is a bring-up test: each
sensor, actuator and interface is found, answers, and gives a plausible reading or response,
with limits a good unit meets comfortably. Tests of what the product's software does (logging,
networking, recovery) belong to the software item (SOP-004 section 5) and are not needed to
release the hardware.

Software used for testing (test firmware, scripts) belongs to the test procedure that
uses it. It is stored with the procedure, named by version in it, and checked once to
confirm that it measures what it claims (section 4).
*Basis: ISO §8.3.4, §8.6*

## 4. Test equipment
The organization keeps one equipment register, `equipment.csv` in its lab repository
(`docs/INTERFACES.md`, "Lab repository"), which may be private. It lists each instrument used
for an accept or reject decision, and each production machine (e.g. a 3D printer), by `EQ-nnn`:
kind, model, serial, location, whether it requires calibration, the calibration due date and
the certificate reference. Products cite equipment by `EQ-nnn` in their test procedures and
build records; they do not keep their own list. Production machines make parts and do not
measure, so they need no calibration; they are kept fit for use (SOP-006 section 8).
- Equipment past its calibration due date must not be used.
- When equipment is found faulty or out of calibration, assess earlier results made with
  it and raise an NC where required.
- Instruments used only for indicative checks are marked `cal_required: no`, with a reason.

*Basis: ISO §7.1.5*

## 5. Testing
Record results in `test_results.csv`, one row per measurement: serial number, test
procedure and step, date, tester, equipment, measured value, limits and result (`pass` or
`fail`). An agent may run automated tests and record their results. A human performs or
confirms any measurement the agent cannot take directly.

Determine the cause of each failure:
- **Design cause:** the design does not meet the requirement. Correct it by a design change
  (SOP-001), review the change, and retest (SOP-004 section 6). This is not an NC.
- **Unit cause:** the unit does not match the approved design (wrong part, assembly
  error, defective part). Raise an NC (SOP-008); the unit is not released until the NC is
  dispositioned.

*Basis: ISO §8.3.4 (design verification), §8.6, §8.7*

## 6. Release
Units are released at G4. A unit may be released when all tests for its configuration have passed, or failures are
covered by an NC dispositioned `use-as-is`; its trace record is complete where one is kept
(SOP-006); it matches the released revision of its design, or its differences are recorded
in `release.yaml` and dispositioned; and no deviation prevents release. The agent prepares `release.yaml` with this evidence. The
release approver approves it (SOP-001 section 7) and merges it. The checks (SOP-001 section 6) confirm the evidence
before merge.

**Release conditions.** A product is not released (G3 and G4 are not approved) while any of
these is open. Each is closed, or decided by a named person at the release review:

| Record | May not be | Is closed by |
|---|---|---|
| Requirement of an item being released | without a result, or `fail` | `pass` with its evidence; or a named person accepts the failure (nonconformance `use-as-is`), and the user is told |
| Risk | `open` | `closed`, `accepted` or `transferred` (SOP-004 section 5) |
| Build check on a unit being released | open | done, or the difference recorded and dispositioned |
| Nonconformance | without a disposition | a disposition; a corrective action for a later build is `later:` |
| Review | waiting for a decision | the person's decision, quoted |
| Review finding | `open`, or needing a decision | accepted and done, rejected with a reason, or `later: <what closes it>` |
| Change request the iteration takes up | `open` | approved and merged, rejected, or superseded |
| Redline | `open` | `incorporated` in the released documents |
| Deviation | not approved | approval by a named person |
| Document a person follows | with no statement of how far a person checked it | the person's own words, or the mark "Not reviewed by a person" |

What may stay, marked `later: <what closes it>` and listed as carried forward: a corrective
action that takes effect at the next build, a finding for the next revision, and future
improvements. Requirements, risks and findings of an item that is not being released are out
of scope, not open. Purchasing records do not block a release.

The agent runs `python tools/lifecycle.py --release-check` before asking for the G3 and G4
approvals and shows the person the result. It lists every item that blocks the release and
fails while there is one. The tracker states the same count while the project is in progress.
*Basis: ISO §8.6, §8.3.5. The list is a minimalQMS choice.*

## 7. Records
`TP-nnn.md`, `test_results.csv` and `release.yaml` (product repo), and `equipment.csv` (lab
repository), are controlled under SOP-001. Calibration certificates may be kept in the organization's own systems and
referred to by number.

## Appendices
Appendices are forms and templates that belong to this SOP. They carry the SOP's revision
and change only through a revision of this SOP.

| ID | Title | File | Used in product repos as |
|---|---|---|---|
| SOP-007-A01 | Test procedure | [SOP-007-A01-test-procedure.md](SOP-007-A01-test-procedure.md) | `02_design/test_procedures/TP-nnn.md` (issued in appendix A03) |
| SOP-007-A02 | Test results | [SOP-007-A02-test-results.csv](SOP-007-A02-test-results.csv) | `builds/B00n/test_results.csv` |
| SOP-007-A03 | Equipment and calibration list | [SOP-007-A03-equipment.csv](SOP-007-A03-equipment.csv) | lab repository `equipment.csv` (not in product repos) |
| SOP-007-A04 | Release record | [SOP-007-A04-release.yaml](SOP-007-A04-release.yaml) | `builds/B00n/release.yaml` |

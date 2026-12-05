# Interfaces: shared names across the SOPs

The SOPs pass records to each other. This file fixes the names they share, so every
SOP, template, CI check and agent uses the same ones. **If a SOP needs a new shared name,
add it here first.**

## Product repo layout

```
roles.yaml                      SOP-001  who holds which role
worklog.md                      SOP-003  check-ins and notable working decisions
00_planning/
  plan.yaml                     SOP-004  gates: target and actual dates
  scorecard.csv                 SOP-004  agent and human time per activity, per iteration
  history/                      SOP-004  earlier iterations: README.md (one row per release) and
                                         iteration_<n>/plan.yaml, scorecard.csv as they stood at release
  gates.yaml                    SOP-004  what each gate requires
01_requirements/
  requirements.yaml             SOP-004  REQ-nnn with verification method
  risks.csv                     SOP-004  RISK-nnn (lightweight FMEA)
02_design/
  reviews/DR-nnn/               SOP-003  package, minutes, transcript, visuals
  reviews/findings.csv          SOP-003  every finding about the product, with its decision (F-nnn)
  as_found/                     SOP-004  adopted designs only: the design as found (CAD
                                         copy, documents, photos if any), kept unedited, and
                                         inventory.csv (SOP-004-A07)
  build_document/               SOP-006  sources of each build document: steps, pictures,
                                         bom.csv, inspection_checks.csv, CAD/ECAD exports
  test_procedures/TP-nnn.md     SOP-007  test procedure and analysis sources, test tools
  software/                     SOP-004  software and firmware source
  future_improvements.csv       SOP-004  FI-nnn: what could be better and can wait
03_build_package/               SOP-004  the build documents only, flat (no subfolders)
  <PN>_assembly_instructions_rev_<X>.pdf               SOP-006  build document: the assembly instruction
  <PN>-A01_bom_rev_<X>.csv       SOP-002  appendix: BOM for ordering
  <PN>-A02_make_files_rev_<X>.zip SOP-004 appendix: STL/3MF, drawings, Gerbers (with CAD version)
  <PN>-A03_test_rev_<X>.pdf SOP-006/007 appendix: incoming, in-process and
                                         final checks, test procedures, analyses
  <PN>-A04_traveller_rev_<X>.pdf/.csv SOP-006 appendix: build traveller, one per unit
  <PN>-A05_incoming_rev_<X>.pdf/.csv SOP-006 appendix: incoming
                                         inspection record, one per delivery
  <PN>-A06_software_rev_<X>.zip  SOP-004  appendix: released software or firmware (from G3)
04_user_documents/              SOP-004  what goes with a unit; not needed to build it
  <PN>_operating_and_service_guide_rev_<X>.md  SOP-004  outline at G2, completed at G3, issued at G4
qms/
  forms/                        all     copies of every SOP appendix (replaced by copier update)
  qms-findings.csv              -       findings about minimalQMS itself, raised in this product
purchasing/
  purchases.csv                 SOP-005
  requisitions/<order_ref>.csv  SOP-005  purchasing upload files as submitted
builds/B00n/
  build.yaml                    SOP-006  build header and unit list
  order_sheet.md                SOP-005  what to order: one req per supplier, totals, stock
  parts_plan.csv                SOP-005  per part: needed, from stock, to order, made in house
  stock.csv, extras.csv         SOP-005  stock counted for the build (pn, qty_on_hand, source);
                                         extra lines on its reqs
  <supplier>-<date>.csv         SOP-005  upload file per supplier (as submitted: purchasing/requisitions/)
  B00n_print_<printer>[_n].3mf  SOP-006  sliced plates (project + G-code) as printed
  print_log.csv                 SOP-006  per part per plate: file, machine (EQ-nnn), filament, state
  A05 records                   SOP-006  filled incoming inspection records (critical parts only)
  trace.csv                     SOP-006  optional: which purchases went into which unit
  test_results.csv              SOP-007
  release.yaml                  SOP-007  release decision per unit
builds/unit_history.csv         SOP-006  changes to units after release
nonconformance/NC-nnn.md        SOP-008
deviations/DEV-nnn.md           SOP-001
```

Folders and files below `03_build_package/` that have no record yet (`purchasing/`, `builds/`,
`nonconformance/`, `deviations/`) are not created in a new product repo; they are
created, with these names, when their first record is made.

## Part numbers (default; SOP-002 section 3)

SOP-002 sets the rules a part number must meet; this is the default format. A team that
changes it changes it here, and adapts the tools that read part numbers (the OTS library's
`new_pn.py` and `check.py`, the build-document generator, the CAD BOM checks).

| Type | Default format | Example |
|---|---|---|
| OTS part | `CCC-NNNN`: `CCC` = category code from the OTS library's `categories.csv` | `HWB-0001` M3x8 screws |
| Private OTS part | `CCC-NNNN` with `NNNN` from 5001, kept in the private OTS library (organization-only parts, non-public prices) | `ECM-5001` |
| Custom part | `PPP-NNNN`: `PPP` = project code from the OTS library's `projects.csv` | `PRX-0004` printed lid |
| Custom assembly | `PPP-A-NNNN`: the fixed `-A-` marks an assembly | `PRX-A-0003` assembled PCB |

- `CCC` and `PPP` are 3 capital letters and never the same.
- Custom parts and custom assemblies have **separate** number sequences per project: the first
  part is `PPP-0001` and the first assembly `PPP-A-0001`.
- Allocate numbers with `new_pn.py`.
- Any BOM line whose PN contains `-A-` is an assembly, with its own build document and BOM;
  the product's structure is found by following those lines (SOP-002).

## Lab repository

One repository per organization (it may be private) holds what all its products share and the
public should not see. Products refer to it by ID or name and do not copy it.

```
equipment.csv        SOP-007  instruments and production machines (EQ-nnn): kind, model, serial, calibration
qualifications.csv   SOP-006  register of in-house process qualifications (QUAL-nnn) by machine model, material family, profile (SOP-006-A07)
qualifications/QUAL-nnn/  SOP-006  qualification record (SOP-006-A09), sliced file and photo
suppliers.csv        SOP-005  approved suppliers: status, basis, evidence, certificate expiry
suppliers_evidence/  SOP-005  certificate copies, distributor listings, questionnaires
```

Parts and their suppliers' part numbers stay in the public OTS library (anyone rebuilding a
product needs them).

## IDs

| ID | Meaning | Defined in | Example |
|---|---|---|---|
| `<PN>-rev<X>` | Tag of a released revision; on the top assembly it is the baseline of a released configuration | SOP-002 | `PRX-0002-revB`, `PRX-A-0001-revB` |
| Part numbers | OTS part, custom part, custom assembly | SOP-002; default format above | `HWB-0001`, `PRX-0004` rev `B`, `PRX-A-0003` rev `A` |
| `<PN>-YYMMDD<letter>` | Serial number (assemblies only) | SOP-002 | `PRX-A-0003-261118A` |
| `ECR-nnn` | Change request: a line in `00_planning/ecrs.csv`, in the project's own sequence | SOP-001 | `ECR-004` |
| `SOP-nnn-Ann` | SOP appendix (form or template) | SOP-001 | `SOP-003-A01` review package |
| `DEV-nnn` | Deviation | SOP-001 | `DEV-001` |
| `DR-nnn` | Formal design review | SOP-003 | `DR-004` |
| `A-nnn` | Action from a review | SOP-003 | `A-012` |
| `F-nnn` | Finding about the product. A project may prefix where it was raised (`G2R-3`: the G2 review; `B001-C1`: build B001's check) | SOP-003 | `F-007` |
| `G0`–`G4` | Gates | SOP-004 | `G2` |
| `REQ-nnn` | Requirement | SOP-004 | `REQ-007` |
| `RISK-nnn` | Risk (FMEA line) | SOP-004 | `RISK-003` |
| `FI-nnn` | Future improvement | SOP-004 | `FI-002` |
| `RL-nnn` | Redline: a correction to a build document found while building | SOP-004 | `RL-007` |
| `AN-nnn` | Analysis that verifies a requirement without a test | SOP-007 | `AN-001` |
| `<PN>-A01` to `-A06` | Appendix of a build document: A01 BOM, A02 make files, A03 test, A04 traveller, A05 incoming inspection, A06 software | SOP-004 section 9 | `PRX-A-0001-A03` |
| `A1`, `B4`, `H2`, `W1` | BOM line reference (`ref`): A custom part, B bought part, H hardware, W wire | SOP-002 | `B4` |
| `Qn` | Finding about minimalQMS itself, raised by a project | `qms/qms-findings.csv` | `Q12` |
| `P-nnnn` | Purchase line | SOP-005 | `P-0042` |
| `B00n` | Build | SOP-006 | `B002` |
| `TP-nnn` | Test procedure | SOP-007 | `TP-001` |
| `EQ-nnn` | Test or measuring equipment | SOP-007 | `EQ-003` |
| `QUAL-nnn` | Process qualification (lab repository) | SOP-006 | `QUAL-002` |
| `NC-nnn` | Nonconformance | SOP-008 | `NC-005` |

IDs are never reused. Numbers are zero-padded so they sort correctly.

A reader of a product repo does not see this file. Every product therefore carries a "Key to
the numbers" in its project tracker (`tools/lifecycle.py`), linked from its README; the tracker
tool holds the reader's copy of this table and is changed with it.

### Status words
The tracker colours a record by the first word of its `status`:

| Starts with | Means | Shown as |
|---|---|---|
| `closed`, `approved`, `incorporated`, `accepted`, `released`, `pass` | finished | done |
| `open` | work to do | open |
| `needs ...`, `not decided`, `not verified`, `fail` | a person must decide | needs a decision |
| `later: <what closes it>`, `waiting ...` | decided; closed by later work (carried forward) | later |
| `transferred`, `out of scope`, `superseded`, `rejected`, `dropped` | not part of this release | dropped |

## Release file names (SOP-002 section 4)

SOP-002 requires only that each released file, output folder and tag identifies its PN and
revision. These are the defaults; the playbook skills and tools use them. A team that
changes them changes them here.

| Item | Default | Example |
|---|---|---|
| File | `<PN>_<short-name>_rev_<X>.<ext>` | `PRX-0004_lid_rev_B.step` |
| Output folder (several files of one release) | `<PN>_rev<X>_<short-name>/` | `03_build_package/electronics/PRX-0002_revB_driver-pcb/` |
| Build document | `<PN>_assembly_instructions_rev_<X>.pdf` (the assembly instruction) | `PRX-A-0001_assembly_instructions_rev_B.pdf` |
| Build document appendix | `<PN>-A<nn>_<short-name>_rev_<X>.<ext>` (A01 BOM, A02 make files, A03 inspection and test procedures, A04 build traveller, A05 incoming inspection record, A06 software; A07 on as needed). Each appendix's title says what it is, e.g. "A04 Build traveller (one per unit)". Forms to be filled (A04, A05) also come as CSV, for an agent or a spreadsheet; the filled copy is kept in `builds/B00n/` | `PRX-A-0001-A02_make_files_rev_B.zip` |
| Git tag | `<PN>-rev<X>` | `PRX-0002-revB` |
| Version name in the CAD tool | `<PN> rev <X>` | Fusion milestone `PRX-0004 rev B` |

- `<PN>` and `<X>` are written exactly as in the BOM, in capitals.
- `<short-name>` is lower case, words joined by hyphens, with no spaces.
- Released files add the release date after the revision, `_rev_<X>_<YYMMDD>`, e.g.
  `PRX-A-0001-A01_bom_rev_B_261126.csv`; drafts and designs approved for build have no date.
- Title block status: `Draft`, `Approved for build` or `Released` (SOP-002 section 5).
- Folders and files that existed before these defaults keep their names.

How to apply these names in each tool is in the playbook (`minimal-qms-playbook`).

## Gates (SOP-004)

| Gate | Name | Passed by |
|---|---|---|
| G0 | Scope approved | Approval of the plan |
| G1 | Requirements reviewed | Formal review (SOP-003) |
| G2 | Design freeze | Formal review; build document approved for build (SOP-002 section 5) |
| G3 | Verified | Formal review of build and test results; build document released, tagged (SOP-002, SOP-006, SOP-007) |
| G4 | Released | Formal review: units released with the operating and service guide; future improvements listed (SOP-007) |

## Scorecard activities (SOP-004 section 8)

`planning`, `requirements`, `design`, `part_selection`, `purchasing`, `documentation`,
`review`, `build`, `test`, `release`. Time entries in `worklog.md` and rows in
`scorecard.csv` use these names. Time spent on the QMS itself (procedures, work instructions,
the parts library, the lab repository, tools) is entered in `worklog.md` as `qms`; it is not
an activity of the product and has no scorecard row.

## Shared columns

| Column | Values | Used in |
|---|---|---|
| `class` | `A` / `B` / `C` | OTS library and BOM sources; sets the A01 Purchasing column |
| OTS `notes` starting `Obsolete` | e.g. `Obsolete: discontinued; use HWB-0012` | OTS parts have no lifecycle column; an obsolete part keeps its PN and row (SOP-002 section 5) |
| `unit_price` | price of **one piece**, with `currency` and `price_date` | OTS `parts/CCC.csv`, BOM sources |
| OTS `notes` starting `Price on request` | e.g. `Price on request: request a quote from the supplier`; `unit_price` and `price_date` blank | a public OTS part whose price is not public; the price is a price row (same PN, price columns and a source note) in the private OTS library (SOP-005 section 6) |
| `pack_qty` | pieces per orderable pack, whole number ≥ 1 (`1` if sold singly); the pack price is `unit_price × pack_qty` | OTS `parts/CCC.csv` only; custom parts are one piece per item |
| purchasing columns | `manufacturer, manufacturer_pn, supplier, supplier_pn, link, unit_price, pack_qty, currency, price_date`: same names and order in both places, one value per cell (no `mpn`) | OTS `parts/CCC.csv`, BOM `bom.csv` |
| what must match | `match` (`mpn` or `spec`, `-` for custom parts) and `match_check` (the design feature to check when a `spec` part differs, or `-`); replaces `exact_part` (SOP-002 section 4) | BOM `bom.csv` |
| alternates | `alternates`: approved drop-in MPNs for the PN, `<manufacturer> <MPN>` separated by `; `, blank for none (SOP-002 section 4) | OTS `parts/CCC.csv` |
| `model`, `model_source` | `model`: blank (no 3D model yet), `supplier` (the supplier's or manufacturer's own model), `drawing` (built from the manufacturer's drawing, datasheet or board file), `community` (someone else's model) or `ghost` (not modelled on purpose; an empty design so the CAD BOM is complete). `model_source`: the web page the model or drawing came from. One model per PN, shared by every product; where it lives in the organization's CAD is `models.csv` (`pn, fusion_design, fusion_link, notes`) in the private OTS library | OTS `parts/CCC.csv` only |
| `description` | one line, what the part is first, then key specs; fasteners `Type, size, [style, ]material` (e.g. `Screw, M3 x 6 mm, button head hex drive, 18-8 stainless`) | OTS `parts/CCC.csv`, BOM |
| `qty` (purchases) | pieces, not packs: 2 packs of 100 is `200` | purchases.csv |
| `result` | `pass` / `fail` / `na` | inspection.csv, test_results.csv |
| `disposition` | `use-as-is` / `rework` / `scrap` / `return` | NC records |
| `status` (supplier) | `approved` / `conditional` / `removed` | lab repository suppliers.csv |
| dates | ISO format `YYYY-MM-DD`, the actual date, never backdated | everywhere |
| people | the `id` from `roles.yaml` | everywhere |
| `order_ref` | the organization's own requisition or PO number; the documents stay in its own system | purchases.csv |

## Who produces what for whom

```
SOP-004 plan, requirements, risks ──► SOP-003 reviews check designs against them
SOP-003 review approval ───────────► SOP-004 gate passed
SOP-002 BOM (class) ──────────────► SOP-005 what to buy · SOP-006 what to inspect
SOP-005 purchases.csv (P-nnnn) ────► SOP-006 inspection and trace.csv
SOP-006 inspection fail ───────────► SOP-008 NC record
SOP-006 built units (serials) ─────► SOP-007 tests and release
SOP-007 unit built wrong ──────────► SOP-008 NC record
SOP-007 design fails test ─────────► SOP-001 design change, retest
SOP-008 corrective action ─────────► SOP-001 ECR, if the design must change
```

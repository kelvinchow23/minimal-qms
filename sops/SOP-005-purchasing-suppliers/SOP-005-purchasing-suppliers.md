---
id: SOP-005
title: Purchasing and suppliers
rev: A
status: draft          # draft until released with QMS-rev A
owner: Quality lead
standard: ISO 9001:2026 # clause refs not yet checked against the purchased text
---

# SOP-005 Purchasing and suppliers

Each section ends with its basis: *ISO §x.y* (required by the standard) or *minimalQMS
choice* (may be changed by teams using minimalQMS).

## 1. Purpose
To buy the correct items from suitable suppliers and to keep a traceable record of each
purchase.
*Basis: ISO §8.4*

## 2. Scope
All items and services bought for a product: parts, PCBs, printing and machining. The
organization's ordering process is outside this procedure. Requisitions, POs, approvals
and invoices remain in the organization's own systems; the product repo keeps a list that
refers to them.
*Basis: minimalQMS choice*

## 3. Suppliers
The organization keeps one supplier list for all its products, `suppliers.csv` in its lab
repository (`docs/INTERFACES.md`, "Lab repository"), which may be private. Products name a
supplier on their BOM lines; they do not keep their own list. The list gives each supplier a
status (`approved`, `conditional` or `removed`), a date, the evidence for its basis (e.g. a
public page showing authorized-distributor status), and a basis chosen from:

| Basis | Meaning |
|---|---|
| `certified` | Holds a current quality-system certificate (ISO 9001, or a sector standard such as ISO 13485 or AS9120). A copy of the certificate is kept with the list and its expiry date recorded; at expiry, save the renewed certificate or approve on another basis |
| `authorized-distributor` | Authorized distributor for the manufacturer (e.g. Mouser, Digi-Key) |
| `manufacturer-direct` | Bought from the manufacturer or its own store |
| `established-supplier` | Widely used industrial supplier with published specifications (e.g. McMaster-Carr) |
| `prior-good-results` | Used before without nonconformances |
| `sole-source` | Only available source for the item |
| `qualified` | Custom-part supplier (e.g. a machine shop) qualified by a questionnaire on its quality controls, or by its first batches checked in full and passed; the questionnaire or inspection records are kept as evidence |
| `trial` | First order; status `conditional` until the parts have been used without a nonconformance |

- Prefer evidence a stranger can check: a certificate copy, the manufacturer's own list of
  authorized distributors, or the supplier's published quality page, each with the date it
  was checked.
- An approved supplier does not need ISO 9001 certification; the basis above is enough for
  catalogue parts. A supplier of critical custom parts (SOP-006 section 3) is chosen on
  `prior-good-results`, a certification, or a first order checked in full.
- Add a supplier before its first order. A supplier added after the fact requires a
  deviation (SOP-001 section 9).
- Review the supplier's status when the supplier causes a nonconformance (SOP-008).

*Basis: ISO §8.4.1*

## 4. Purchase list
Record each item ordered as one line in `purchases.csv`:
- line ID (`P-nnnn`), PN, description, quantity, supplier and link to the item;
- order date; on receipt, the quantity received (`received_qty`). A line with a received
  quantity counts as received;
- `order_ref` (the organization's requisition or PO number), the received date and the
  supplier's lot or job number are optional. Fill them where the organization's system
  gives them or someone needs them; leave them empty otherwise. They are required only for
  a class A part (SOP-002 section 6) and wherever traceability to purchases is required
  (SOP-006 section 6);
- inspection result for critical parts (SOP-006 section 3); `na` for other lines.

Order for a build document approved for build at G2, or released (SOP-002 section 5).
Parts for design work before G2 are the exception; mark them `proto` in `notes`; they must
not be used in a build.
*Basis: ISO §8.4.3, §8.5.2. Referring to external records instead of copying them is a
minimalQMS choice.*

## 5. Ordering for a build
1. Generate the purchasing upload files with the OTS library's `requisition.py`, from
   `bom.csv` and the build quantity. It produces one file per supplier in the purchasing
   system's upload format, less stock on hand.
2. Check the files, then upload them to the organization's purchasing system.
3. Record each placed order with the OTS library's `record_order.py`. It adds the
   `purchases.csv` lines and stores the uploaded file in `purchasing/requisitions/`.

*Basis: minimalQMS choice*

## 5a. Parts already on hand
A part taken from stock instead of bought is listed in the build's `stock.csv` with where it
came from: a purchase line, a supplier and rough date, the original unit of an adopted design
(SOP-004 section 7a), or `unknown`.
- Stock from a recorded purchase or an approved supplier is used like a bought part.
- Stock of a Class A or critical part whose source is unknown, or is not an approved supplier,
  is accepted by a check instead of by its supplier: its markings match the BOM line's MPN or
  a listed alternate (SOP-002 section 4), it is undamaged, and it works in the unit's tests. The check and who made it are
  recorded with the part in `build.yaml` (`from_stock`). No deviation is needed.
- Class B and C stock needs no check beyond matching its BOM line: the MPN or an alternate
  where `match` is `mpn`, the description and the `match_check` where it is `spec`.
- Stock of an `mpn` line that cannot be shown to be that MPN or an alternate is a different
  part (SOP-002 section 4).

*Basis: ISO §8.4.2 (controls in proportion to the effect on the product). Accepting stock by a
check is a minimalQMS choice.*

## 6. Prices
- A price that is not public (a quote or a negotiated discount) must never be recorded in a
  public repo, issue or website.
- The OTS library row of such a part has no price and notes starting `Price on request`.
- The price is kept in the private OTS library, with a note naming its source (e.g. the
  requisition number in the purchasing system).
- In a public product repo, the stored upload files show such prices as `on request`.
- A published BOM cost states the cost per unit, the date of its oldest price and the number
  of parts on request.

*Basis: minimalQMS choice*

## 7. Records
`purchases.csv` and the uploaded files in `purchasing/requisitions/` (product repo), and
`suppliers.csv` (lab repository), are controlled under SOP-001. The organization keeps
the documents behind each `order_ref` for the same retention period, and retrieves them
by reference when required.
*Basis: ISO §7.5.3*

## Appendices
Appendices are forms and templates that belong to this SOP. They carry the SOP's revision
and change only through a revision of this SOP.

| ID | Title | File | Used in product repos as |
|---|---|---|---|
| SOP-005-A01 | Purchase list | [SOP-005-A01-purchases.csv](SOP-005-A01-purchases.csv) | `purchasing/purchases.csv` |
| SOP-005-A02 | Supplier list | [SOP-005-A02-suppliers.csv](SOP-005-A02-suppliers.csv) | lab repository `suppliers.csv` (not in product repos) |

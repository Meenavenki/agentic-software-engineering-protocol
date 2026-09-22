# Architecture Evolution Report

## Document Information

| Field | Value |
|---|---|
| Document | Architecture Evolution Report |
| Initiative | Orthogonal Test Framework |
| Version | 1.0.0 |
| Status | Approved |
| Owner | Founder |
| Updated By | Software Architect |
| Last Updated | 2026-08-06 |
| Current Stage | Architecture Evolution |
| Related Artifacts | milestone-review-m2.md, architecture.md, decision-log.md |

## Trigger

M2 Milestone Review identified M2-TD-001 as a must-address correction before M3.

## Architectural Correction

RepresentativeValue becomes the sole canonical value and value-provenance model.

- Each value has id, source_ids, data, categories, and validity.
- effective_source_ids returns source_ids or a one-item sequence containing id when source_ids is empty.
- Normalization merges values only when normalized data and validity match.
- Merged values union categories, preserve all effective source IDs, and select a deterministic canonical id.
- Assignment directly connects DimensionBinding and canonical RepresentativeValue; multiple Dimension members remain the source for multiple JSON nodes in one Dimension.
- InputMemberProvenance, RepresentativeValueProvenance, and AssignmentProvenance are removed.

## Assessment

The correction eliminates duplicate models while preserving deterministic evidence. It keeps source identity explicit after deduplication and avoids merging values whose validity differs.

## Technical Debt Assessment

M2-TD-001 is resolved architecturally by Architecture v2.0. The approved plan must be amended with focused implementation work before M3 begins.

## Recommendation

Approve Architecture v2.0, then amend the M3 Work Items to implement canonical RepresentativeValue normalization and remove the duplicate provenance wrappers before Execution Core work begins.

## Human Decision

Approved by Founder on 2026-08-06. Proceed to Milestone Planning to amend the M3 Work Items.

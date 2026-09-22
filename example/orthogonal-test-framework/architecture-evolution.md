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
| Last Updated | 2026-08-05 |
| Current Stage | Architecture Evolution |
| Related Artifacts | milestone-review.md, architecture.md, decision-log.md |

## Trigger

M1 Milestone Review identified M1-TD-001 as a must-address correction before M2.

## Architectural Correction

Provider source configuration is moved out of ValueGenerationContext:

- ManualValueProvider receives one value_set_id at construction.
- SchemaValueProvider receives one resolved SchemaNode at construction.
- ValueGenerationContext contains only DimensionBinding categories and a valid-only, invalid-only, or all-values selector.
- Multiple Dimension members, and hence multiple resolved schemas, support multiple JSON nodes within one Dimension during Scenario construction and provenance.

## Assessment

This correction clarifies source ownership, keeps SchemaValueProvider's single-node constraint explicit, preserves ManualValueProvider's curated-value contract, and prevents provider APIs from carrying multi-member Dimension construction data.

## Technical Debt Assessment

M1-TD-001 is resolved architecturally by Architecture v1.9. The implementation work must be made explicit in the approved plan before M2 begins.

## Recommendation

Approve Architecture v1.9, then amend the M2 Work Items to perform the provider-context refactor before Scenario Generation implementation proceeds.

## Human Decision

Approved by Founder on 2026-08-05. Return to Milestone Execution and begin WI-0003 with the provider-source refactor.

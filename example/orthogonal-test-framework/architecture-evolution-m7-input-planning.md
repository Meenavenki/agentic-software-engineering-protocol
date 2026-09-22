# Architecture Evolution Report - M7 Coherent Planning and Execution

## Document Information

| Field | Value |
|---|---|
| Document | Architecture Evolution Report |
| Initiative | Orthogonal Test Framework |
| Version | 2.0.0 |
| Status | Approved |
| Owner | Founder |
| Updated By | Software Architect |
| Last Updated | 2026-08-09 |
| Current Stage | Milestone Execution |
| Related Artifacts | `requirements.md` v1.0, `architecture.md` v3.0, `milestone-plan.md` v2.8, RD-027, RD-028, D-078 through D-087 |

## Trigger

Interactive review of WI-0020 and WI-0021 found that the implementation mixed
structural declarations with provider policy, generated product identities,
stored entity declarations inside Bindings, configured bases at Input Space,
regenerated reusable spaces across suites, retained incomplete provenance, and
introduced a second execution model beside the approved generic pipeline.

The review was completed in six correction batches followed by a dedicated
Expectation-model review. All decisions were approved by the Founder and now
require coherent governed artifacts before implementation resumes.

## Approved Evolution

### 1. Structural Generation Model

- Dimension Members are structural; Dimension owns one mandatory shared
  composition target.
- Each Binding owns `entity_id`, one explicit provider, optional list
  Combination, and provider/member filters.
- Single scalar/object and complete multi-member values pass atomically.
- `CompleteListCombination` and `SubsetCombination` are the only initial list
  strategies; cross-member composition is removed.
- Each resolved Orthogonal Set generates one finalized Scenario Space once.

### 2. Entity Catalog and Product Composition

- Entity Declarations contain stable ID, unique name, optional parent ID, and
  entity-level base reference. No configuration key/materialized identity split
  or generated UUID/timestamp/ordinal exists.
- Effective catalogs validate uniqueness, parent closure, acyclicity, and
  identical reuse across inheritance and combined spaces.
- Product placement is resolved by mandatory composition target through an
  explicit owner-relative registry.
- Root and child bases are selected per entity. Product composition applies
  Scenarios parent-first and retains invalid/duplicate overwritten product IDs
  for production validation.

### 3. Suite-Driven Planning

- A Test Suite declares Orthogonal Sets, not Input Spaces.
- Each set supplies one Scenario Space; a suite's spaces form exactly one
  derived Input Space through explicit Cartesian/pairwise composition.
- `ScenarioRequest` retains the qualified Test Suite-to-original-Scenario edge.
- Complete product inputs deduplicate globally by canonical content while every
  source path remains attached.
- One canonical input executes once per required Layer in one run.

### 4. Typed Product Execution

- Planned execution is the only runtime path.
- Concrete Layers invoke real production APIs once per `(case, Layer)` and
  return immutable typed Observations.
- Product result, Test evidence, and admitted downstream Observable are
  independent.
- `TARGET`, `REJECTION`, `NO_TARGET`, and `ERROR` retain exact semantics.
- A target propagates only for a required child route when every applicable Test
  passes; a failure blocks only its case.

### 5. Authoritative Evidence

- One immutable Execution Run Record retains configuration, original Scenarios,
  requests, cases, routes, attempts, typed Observations, Test/Expectation
  evidence, Observables, diagnostics, artifacts, route outcomes, and counts.
- Every identity is deterministic and content-addressed.
- Reports are deterministic projections. Wall-clock timing, persistence,
  caching, and telemetry are outside canonical evidence.
- The parallel legacy Scenario/Observable runtime and its filters,
  propagation flags, and Test-emitted Observables are retired.

### 6. Expectation Model

- Tests declare expected product result and at most one explicit root
  Expectation.
- Atomic Expectations are typed, declarative, immutable, reusable, and pure.
- Composite Expectations support explicit `ALL` and `ANY`, evaluate all ordered
  children, and retain `PASSED`, `FAILED`, or `ERROR` evidence.
- Product-specific Expectations live beside product Layer adapters and never
  invoke production code.

## Implementation Sequencing Decision

The approved corrections shall not be implemented in one shot. M7 introduces
seven sequential correction Work Items:

1. Structural Dimensions, Bindings, and entity declarations.
2. Provider candidate generation and list Combination.
3. Entity-owned bases and product composition.
4. Scenario Spaces, ScenarioRequests, and suite-driven planning.
5. Typed product transitions, Tests, Observables, and propagation.
6. Authoritative run evidence, deterministic identities, reports, and legacy
   runtime retirement.
7. Declarative Expectations and consumer migration.

Each Work Item must pass its focused and cumulative verification gate and
receive Founder review before the next begins.

## Deferred Work

Persistent storage/caching, cross-run reuse, multiple Input Spaces per suite,
general t-way coverage, budgets, sampling, parallel generation, one-to-many
Layer output, overlapping-space joins, additional Composite operators,
ordered/repeated list strategies, and operational telemetry remain deferred.

## Required Artifact Revisions

- Requirements v1.0
- Architecture v3.0
- Milestone Plan v2.8
- WI-0020/WI-0021 status and dependency corrections
- WI-0022 through WI-0028 sequential correction batches

## Approval Resolution

The Founder approved this consolidated evolution and its related governed
artifacts on 2026-08-09 through RD-029. The Initiative returned to M7 Milestone
Execution beginning with WI-0022.

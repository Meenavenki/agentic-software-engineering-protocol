# Milestone Plan

## Document Information

| Field | Value |
|---|---|
| Document | Milestone Plan |
| Initiative | Orthogonal Test Framework |
| Version | 2.9.0 |
| Status | Approved |
| Owner | Founder |
| Updated By | Project Planner |
| Last Updated | 2026-08-10 |
| Current Stage | Milestone Execution |
| Related Artifacts | `requirements.md` v1.3, `architecture.md` v3.1, RD-040 through RD-043, `decision-log.md`, `work-items/` |

## Milestone Summary

| ID | Milestone | Objective | Work Items | Status |
|---|---|---|---|---|
| M1 | Foundation Contract Alignment | Align recovered context, provider, and resolver contracts. | WI-0001, WI-0002 | Accepted |
| M2 | Scenario Generation | Deliver deterministic compatibility-aware Scenario Generation. | WI-0003, WI-0004 | Accepted |
| M3 | Execution Core | Deliver canonical values, provenance, graph validation, and traversal. | WI-0018, WI-0005, WI-0006 | Accepted |
| M4 | Generic Layer Pipeline | Deliver generic Layer pipeline capabilities. | WI-0007, WI-0008 | Accepted; contracts superseded where identified by RD-027 |
| M5 | Reusable Expectations | Deliver initial Atomic/Composite Expectations. | WI-0009 | Accepted; model superseded by RD-028 |
| M6 | Execution Evidence and Reporting | Deliver initial Run Record and reports. | WI-0010, WI-0011 | Accepted; contracts superseded where identified by RD-027 |
| M7 | Object/Property Pipeline Proof | Complete the pytest-native authoring correction, then finish the five-Layer product proof. | WI-0012 through WI-0016, WI-0019 through WI-0032 | Completed and accepted through RD-047/D-199 |

## M7 Pytest-Native Authoring Correction

The following work is sequential because each item establishes the contract
consumed by the next. Founder direction D-147 authorizes reasonable in-scope
decisions without additional class-by-class pauses; each item still requires
focused verification and recorded evidence.

| Work Item | Scope | Dependency | Completion Evidence |
|---|---|---|---|
| WI-0029 | Public pytest authoring descriptors, ScenarioTestCase, ExpectedOutcome, and internal suite/Test declarations | Architecture v3.1 | Authoring/compiler unit tests |
| WI-0030 | One-Input-Space planning integration, QualifiedTestCompiler, qualified declarations, engine/evidence/report integration | WI-0029 | Planning/runtime/evidence tests |
| WI-0031 | ScenarioPytestPlugin, ScenarioRunSession, and ScenarioPytestItem | WI-0030 | pytest collection/selection/shared-run tests |
| WI-0032 | Object/Property Schema suite migration, transitional suite removal, and cumulative proof | WI-0031 | Focused Schema and cumulative initiative verification |

## M7 Correction Implementation Batches

Implementation shall be sequential. A batch starts only after the preceding
batch passes focused/cumulative verification and is accepted by the Founder.

| Batch | Work Item | Scope | Dependency | Review Gate |
|---|---|---|---|---|
| I1 | WI-0022 | Structural Dimensions, Bindings, Entity Declarations, and catalog resolution | Approved v1.0/v3.0 artifacts | Founder acceptance of I1 |
| I2 | WI-0023 | Provider candidate generation, normalization, filtering, and list Combination | WI-0022 accepted | Founder acceptance of I2 |
| I3 | WI-0024 | Entity-owned bases, placement registry, candidate creation, and product composition | WI-0023 accepted | Founder acceptance of I3 |
| I4 | WI-0025 | One Scenario Space per set, ScenarioRequests, suite-derived Input Space, global case deduplication, and routes | WI-0024 accepted | Founder acceptance of I4 |
| I5 | WI-0026 | Typed product Observations, declarative Tests, once-per-case/Layer transitions, Observables, and propagation | WI-0025 accepted | Founder acceptance of I5 |
| I6 | WI-0027 | Authoritative Run Record, deterministic identities, route outcomes, reports, and legacy runtime retirement | WI-0026 accepted | Founder acceptance of I6 |
| I7 | WI-0028 | Declarative typed Expectations, structured results/diagnostics, and consumer migration | WI-0027 accepted | Accepted 2026-08-10 through RD-036 |

## M7 Product-Proof Sequence

After WI-0028 acceptance:

1. Close the superseded portions of WI-0020 and WI-0021 using accepted
   WI-0022 through WI-0028 evidence. **Completed 2026-08-10 through RD-038.**
2. Complete WI-0029 through WI-0032 and resubmit WI-0019 using the
   pytest-native Object/Property Schema proof.
3. Close WI-0012 against the corrected Object/Property declarations.
4. Execute WI-0016 inventory reconciliation.
5. Execute WI-0013 APPIR Layer and default-compatibility verification.
6. Execute WI-0014 DBIR and DBIR diff Layers.
7. Execute WI-0015 PostgreSQL Layer and end-to-end deterministic report proof.

## M7 Acceptance Criteria

- Every correction batch is independently reviewed and accepted.
- Every resolved Orthogonal Set generates one already-filtered Scenario Space.
- Every suite derives one Input Space from its Orthogonal Sets and retains
  direct ScenarioRequest provenance.
- Product suites/tests are authored as pytest classes/methods and compile into
  immutable internal declarations before production execution.
- Each QualifiedTestDeclaration maps to one stable pytest item while equivalent
  cases share one Layer attempt and one authoritative Run Record.
- Entity-owned bases and owner-relative placement produce fresh complete inputs
  without generated identities.
- Equivalent complete inputs create one canonical case and execute production
  once per required Layer.
- Every applicable Test evaluates the shared typed Observation; only required
  targets whose Tests all pass become Observables.
- The authoritative Run Record retains complete deterministic provenance and
  every route outcome; reports are immutable projections.
- Atomic/Composite Expectations are typed, declarative, pure, reusable, and
  represented by complete structured evidence.
- The Object/Property configuration executes through Schema, APPIR, DBIR, DBIR
  diff, and PostgreSQL using real production APIs.
- The focused initiative verification gate and all batch-specific tests pass.

## Dependency Map

```text
M1 -> M2 -> M3 -> M4 -> M5 -> M6 -> M7

WI-0022
  -> WI-0023
  -> WI-0024
  -> WI-0025
  -> WI-0026
  -> WI-0027
  -> WI-0028
  -> WI-0020/WI-0021 closure
  -> WI-0029
  -> WI-0030
  -> WI-0031
  -> WI-0032/WI-0019 acceptance
  -> WI-0012 closure
  -> WI-0016
  -> WI-0013
  -> WI-0014
  -> WI-0015
```

## Parallel Execution

No pytest-native correction items execute in parallel. Their contracts are
dependency ordered and modify overlapping authoring, planning, execution, and
pytest collection surfaces.

## Verification Policy

Every correction batch shall run:

- its new focused tests;
- all previously accepted correction-batch tests;
- `python -m pytest test_framework/tests tests/framework/tests tests/schema -q -p no:cacheprovider`;
- `python -m compileall -q test_framework tests/framework`;
- `git diff --check`.

If the cumulative suite cannot run because an approved earlier batch has
intentionally removed a legacy contract not yet migrated, the Work Item shall
define and run a deterministic temporary migration gate and record the exact
reason. No failure may be silently ignored.

## Scope and Deferrals

Persistent caching/storage, cross-run reuse, multiple Input Spaces per suite,
general t-way coverage, budgets, sampling, parallel generation, one-to-many
Layer output, overlapping-space joins, additional Composite operators,
ordered/repeated list strategies, distributed pytest/xdist coordination, and
operational telemetry remain out of M7.

M7 includes only the PostgreSQL v16 provider Layer. MySQL, MSSQL, SQLite, and
other provider implementations, corrections, and end-to-end proofs are
deferred to separate future initiatives and do not affect M7 acceptance.

## Approval History

Milestone Plan v2.0 through v2.7 governed the recovered implementation through
the WI-0020/WI-0021 review. RD-027 and RD-028 require the seven correction
batches in this revision.

Milestone Plan v2.8 was approved by the Founder on 2026-08-09 through RD-029.

Milestone Plan v2.9 incorporates approved Requirements v1.3 and Architecture
v3.1. It was approved under Founder direction D-147 on 2026-08-10 through
RD-043.

Milestone 7 and the Initiative were completed and accepted by the Founder on
2026-08-13 through RD-047/D-199.

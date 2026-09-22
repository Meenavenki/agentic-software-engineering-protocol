# Initiative Status

## Initiative

**Title:** Orthogonal Test Framework
**Type:** Existing capability (recovered from `test_framework/`)

## Current State

**Protocol Stage:** Initiative Completion
**Status:** Completed

## Completed Milestone

Milestone 7 - Object/Property Pipeline Proof completed and accepted the
pytest-native Schema, APPIR, DBIR, and DBIR-diff batches. The PostgreSQL v16
Layer, five-Layer bootstrap proof, name-normalized invocation deduplication, and
incremental old/current Object/Property DBIR batch are implemented and
semantically verified. Name-normalized DBIR-diff routing converges equivalent
PostgreSQL inputs without changing exact DBIR-diff evidence or losing
originating case/Test/route provenance. The public decorator/compiler boundary,
qualified Test planning/evidence, pytest adapter, and explicit Layer Observable
handoffs are verified under Requirements v1.3.5 and Architecture v3.1.11.

## Completed Work Items

WI-0012 through WI-0014, WI-0016, WI-0019, and WI-0029 through WI-0032 are
completed. WI-0014 DBIR and DBIR diff was accepted through RD-046/D-190.
WI-0015 PostgreSQL v16 Layer and end-to-end proof is completed and accepted
through D-199.

## Pending Founder Actions

- None for this Initiative. Deferred work is tracked for separately authorized
  future initiatives.

## Current Blockers

- None for product work. On this workstation, another Windows process holds
  one empty root `.pytest_cache` directory and one stale persisted-input case
  directory open. All other scratch/report artifacts were removed, and the
  verified checkpoint was promoted into the normal `output/test-reports`
  catalog.

## Next Planned Action

None. This Initiative is closed. Further evolution requires a separately
authorized Initiative.

The provider scope is PostgreSQL v16 only. MySQL, MSSQL, SQLite, and other
providers are deferred to separate future initiatives and do not block this
Initiative.

## Artifacts

| Artifact | Status |
|---|---|
| requirements.md | v1.3.5 - Approved through D-174 |
| architecture.md | v3.1.11 - Incremental state-pair and bounded-matrix clarification through D-198 |
| milestone-plan.md | v2.9.0 - Approved through RD-043 |
| architecture-evolution-m7-pytest-authoring.md | v0.1.0 - Approved through RD-040 |
| work-items/WI-0022..WI-0028 | Completed and accepted |
| work-items/WI-0020..WI-0021 | Closed through RD-038 |
| work-items/WI-0019 | Completed and accepted through RD-044/D-157 |
| work-items/WI-0012 and WI-0016 | Completed through D-161 |
| work-items/WI-0013 | Completed and accepted through RD-045/D-175 |
| work-items/WI-0014 | Completed and accepted through RD-046/D-190 |
| work-items/WI-0015 | Completed and accepted through D-199 |
| work-items/WI-0029..WI-0032 | Completed and accepted through D-157 |
| review-discussions.md | RD-046 and RD-047 closed |
| decision-log.md | Updated through D-199 |
| completion.md | v1.0.0 - Approved through D-199 |

## Verification

- Active APPIR verification: 698 tests passed across six separate
  Object/Property semantic suites plus current semantic/default/convergence
  contract tests.
- Current Schema/framework gate: 2,547 tests passed (2,329 Schema and 218
  framework tests).
- DBIR product proof: 718 tests passed: 357 DBIR parameters, 357 DBIR-diff
  parameters, and four direct Layer contract tests. Object and Property own
  separate pytest suite classes at both Layers.
- The persistence-boundary-corrected APPIR gate passes 712 tests, and the
  combined DBIR/framework/builder/validator gate passes 787 tests. Dedicated
  APPIR/DBIR auto-generation suites cross seven configurations with
  sole/composite primary-key topology; nonpersistent generation stops in APPIR,
  and the three valid sole-key integer/GUID/ULID cases route through DBIR diff.
- Canonical-name review correction passes 2,329 Schema tests, 698 APPIR tests,
  and a 758-test DBIR/framework/unit gate. Object `tableName` and Property
  `columnName` omission, valid override, invalid SQL identifier, and wrong-type
  representatives now prove generated names, overrides, Layer ownership, and
  leaf routing.
- Focused legacy/current DBIR regression gate: 633 tests passed across the DBIR
  builder, DBIR validator, ChangeSet builder/validator, Orthogonal Set loader,
  and APPIR Property suite.
- PostgreSQL v16 end-to-end proof: 365 tests passed across separate Object,
  Property, and Property auto-generation pytest suites plus three direct Layer
  contracts. All 362 planned scenario cases
  traversed Schema -> APPIR -> DBIR -> DBIR diff -> PostgreSQL with zero route
  loss. The leaf produced 344 SQL targets, 17 deliberate no-target outcomes for
  nonpersistent Objects, and one expected provider rejection with its diagnostic.
- PostgreSQL/framework/provider regression gate: 801 tests passed. Every emitted
  PostgreSQL phase is parsed with the installed `pglast` 6.16 PostgreSQL 16.1
  grammar; the latest run report is verified and records 32,018.904 ms total
  pytest time.
- PostgreSQL semantic correction: all 365 leaf/contract tests additionally
  compare scenario-derived expected DDL semantics with the parsed PostgreSQL
  AST. This exposed and corrected omitted bootstrap primary/unique constraints.
  The focused PostgreSQL object/provider gate passes 89 tests.
- PostgreSQL leaf artifacts are persisted as 688 phase-specific `.sql` files in
  the retained checkpoint run. The manifest maps every file to its artifact,
  transition, execution case, pytest qualified Test, ScenarioTestCase GUID, and
  pytest parameter ID. Framework/report verification passes 10 focused tests.
- Persistence review found that those 688 references contain only 124 unique
  attachment contents: seven unique `validate.sql` values and 117 unique
  `apply-schema.sql` values. The 344 attempts contain 117 unique two-phase SQL
  bundles but 276 current PostgreSQL artifact IDs because source
  DBIR/ChangeSet data participates in leaf identity. These measurements expose
  the upstream convergence gap; they do not make file deduplication the primary
  correction.
- The primary deduplication correction was applied earlier than SQL persistence:
  DBIR-diff ChangeSets that differ only in physical SQL names now form one explicit
  downstream routing-equivalence class. PostgreSQL receives one representative
  ChangeSet while route and Test evidence retain every originating name-only
  case. The verified run retains 362 PostgreSQL attempts and all 362 completed
  routes while reducing product invocations from 278 to 212 with zero route
  loss. Exact persisted-file deduplication remains secondary.
- Name-normalized routing verification passes 221 framework tests, 737 DBIR
  tests, 365 PostgreSQL scenario/contract tests, and 16 focused PostgreSQL
  parser/projector/emitter tests. Python compilation and diff hygiene pass.
- Incremental DBIR verification passes 333 tests: 18 standalone changes, seven
  coupled/supersession groups, all 300 unordered unit pairs, one all-changes
  case, and one matrix-shape contract. Exact ChangeSet semantics and parsed
  PostgreSQL AST migration operations are both asserted.
- The current combined focused framework/DBIR/incremental gate passes 1,309
  tests; bootstrap PostgreSQL remains green at 365 tests, and bootstrap plus
  incremental PostgreSQL passes 698 tests. The applicable PostgreSQL snapshot,
  optimizer, and AST-projector gates pass 75, 25, and four tests respectively.
- The coupled Property set has 108 validity-audited values covering all 11
  Property types, all three timezone values, both enum storage formats,
  `isNullable` omission/default behavior, both Boolean values, and wrong type.
- Scalar presence is retained through normalization, Scenario identity,
  planning, composition, and persisted evidence; APPIR expectations assert
  actual omitted defaults and distinguish omission from explicit null.
- Every Object/Property Schema default is materialized into APPIR. Equal APPIR
  target content converges to one downstream production invocation while each
  originating case retains independent verification provenance.
- Seven pre-existing unit-test modules are retained under `tests/app_model_old`
  and excluded from normal pytest discovery; active tests remain under
  `tests/app_model`.
- Default compatibility and type-attribute semantic matrices are provider-owned
  and execute through the Property APPIR suite; no parallel direct validator
  matrix remains.
- Python compile validation and diff hygiene passed.
- Persisted APPIR input catalog: one current plan under
  `output/test-reports/test-inputs`, linked by the current run manifest;
  previous scenario/report catalogs are removed on each run.
- Every executed scenario run replaces `output/test-reports` with one
  deterministic JSON report per configured Layer plus a manifest/latest pointer;
  `pytest -s` prints the same Layer summaries and report location.
- The manifest explicitly reconciles each requested target path by case ID and
  every rejection/error by attempt-level diagnostics. Multiple requested Layers
  are independently assured. Non-canonical collection, planning, persistence,
  execution, per-Layer, report-publication, and complete pytest-session
  durations are reported without changing identities.
- Deterministic incremental pairwise coverage verification passed without
  materializing the full Cartesian product.
- The current combined DBIR run independently assures both requested targets:
  all 369 planned DBIR routes and all 362 planned DBIR-diff routes reach
  completed outcomes with no lost cases. Its DBIR diagnostic ledger reconciles
  100 expected rejection attempts and 109 diagnostic occurrences without
  missing or unexpected rejections.
- Incremental old/current Object/Property DBIR state-pair coverage is complete.
  Cross-entity expansion is deferred because the current 43 visible change
  classes would create 903 unordered pairs before dependency groups; sequence
  diff's remaining legacy-change-module dependency is tracked for that future
  work.

## Last Updated

2026-08-13

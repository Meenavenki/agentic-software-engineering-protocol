# Review Discussions

## Review History

### RD-047 - WI-0015 PostgreSQL v16 Layer Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0015, PostgreSQL v16 Layer adapters, provider SQL parser, production provider corrections, and PostgreSQL pytest suites |
| Referenced Section | DBIR-diff-to-PostgreSQL validation, planning, generation, syntax assurance, and five-Layer routing |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-12 |
| Status | Closed - Accepted through D-199 |
| Comment | The PostgreSQL v16 leaf and end-to-end proof are implemented; other providers and incremental old-to-new generation remain explicitly deferred. |

**Assessment:** `PostgresTransition` accepts only an admitted DBIR-diff
`Observable` containing a `ChangeSet`. For the current single-state suites it
reconstructs the target `DatabaseDBIR` solely from bootstrap `CreateObject`
changes, builds the dependency tree, plans phases, invokes the production
PostgreSQL provider validator, generates through `PostgresProvider.generate`,
and parses every emitted phase. Non-bootstrap ChangeSets fail explicitly so
future incremental state-pair support cannot be mistaken for current coverage.

The provider-owned parser requires `pglast` 6.x with a PostgreSQL 16 grammar;
missing or mismatched infrastructure cannot be reported as invalid product
SQL. Ordinary statements use `parse_sql`, and PL/pgSQL bodies use
`parse_plpgsql`, without database execution. The frozen `PostgresSqlOutput`
evidence envelope,
provider-validation diagnostics, syntax diagnostics, validity, generation, and
syntax Expectations preserve native and canonical evidence without recreating
provider rules in tests.

Three separate pytest suite classes cover Object generation, Property
generation, and Property auto-generation. The layer reports no target for the
17 nonpersistent Object cases, reports the one unsupported ULID auto-generation
configuration as the expected diagnostic-backed provider rejection, and emits
syntax-valid SQL for the remaining 344 cases.

Production corrections exposed by the proof restore `BaseProvider` phase/pass
methods to the class, make `PhasePlanner` understand the current immutable
semantic changes, and render PostgreSQL defaults and enum values as typed SQL
literals. Focused unit tests retain these corrections.

**Verification:** The PostgreSQL suite passes 365 tests: 362 generated scenario
parameters and three direct Layer contracts. Its consolidated five-Layer report
is successful and independently proves 362/362 routes across every edge with
zero lost cases. Diagnostic assurance reconciles the single
expected provider rejection with one error diagnostic and reports no missing
or unexpected rejection. The leaf has 344 targets, 17 no-target outcomes, and
one rejection. The latest report records 32,018.904 ms total pytest duration
and 2,416.034 ms PostgreSQL Layer execution. A broader provider/framework/DBIR
regression gate passes 801 tests.

**Requested decision:** Review the PostgreSQL classes beginning with
`PostgresTransition`, then accept WI-0015 and authorize M7 completion review,
or request PostgreSQL-bounded corrections.

**AST semantic correction (2026-08-12):** Founder review correctly identified
that the original `PostgresGenerationExpectation` checked only phase presence,
while `PostgresSyntaxExpectation` checked grammar. Neither compared expected
DDL with generated DDL. It is now named `PostgresPhaseEmissionExpectation`, and
a separate `PostgresSqlSemanticsExpectation` derives expected schema semantics
from each qualified product input. A provider-owned `pglast` AST projector
extracts actual tables, columns, PostgreSQL types, nullability, defaults,
identity, checks, primary keys, and unique constraints. Equality is insensitive
to formatting, whitespace, quoting presentation, statement layout, and
PostgreSQL's visible 63-byte identifier truncation.

The first comparison exposed a real provider defect: bootstrap `CREATE TABLE`
omitted declared primary and unique constraints because owned creates were
expanded but the unique-set emitter deliberately skipped owned changes. The
object emitter now includes those constraints in the table definition. All 365
PostgreSQL leaf/contract tests pass with semantic comparison, and 89 focused
PostgreSQL parser/projector/emitter/object tests pass. Three existing focused
renderer snapshots were updated for the corrected constraint output; the
framework does not create a snapshot per scenario.

**Checkpoint continuation (2026-08-12):** Because PostgreSQL v16 is the current
leaf, generated phase SQL is now persisted as generic product-artifact report
attachments. The retained run contains 688 `.sql` files, and its manifest maps
each file to the Layer, suite, Test, pytest parameter ID, ScenarioTestCase GUID,
qualified Test GUID, execution case, transition attempt, and artifact content
identity. The PostgreSQL suite passes all 365 tests in this checkpoint.

The next execution batch is incremental DBIR handling: author paired old/current
state Scenario spaces, assert every supported ChangeSet kind using the D-185
old/new/identity/disposition/destructiveness/dependency contract, and extend
PostgreSQL planning/generation/AST expectations accordingly. After that batch,
perform the Milestone 7 and Initiative completion review.

**Status:** Checkpointed - resume with incremental DBIR handling.

**Deduplication review (2026-08-12):** The 688 persisted SQL files represent 344
leaf attempts with two emitted phases each, but contain only 124 exact attachment
contents. This exposed a more important upstream issue: many DBIR-diff
ChangeSets preserve the same change semantics and vary only in physical SQL
table/column or derived identifier names.

The first resumption task is to define a PostgreSQL-routing equivalence identity
for DBIR-diff outputs that normalizes those SQL names. Equivalent ChangeSets are
filtered before duplicate PostgreSQL invocation, and only one representative is
routed to the leaf. The originating cases are not removed from verification:
their ScenarioTestCase, qualified Test, parameter, route, and expectation
provenance all associate with the retained invocation, as occurs with other
canonical convergence in the framework.

This is not AST grouping after SQL generation and not merely report-file
deduplication. DBIR remains responsible for verifying exact generated and
metadata-overridden SQL names. PostgreSQL receives materially distinct change
semantics once. After this correction, remeasure persisted SQL; identical
remaining attachments may additionally use one content-addressed file without
changing execution semantics.

**Updated resume order:** name-normalized DBIR-diff invocation deduplication;
incremental old/current DBIR handling; Milestone 7 and Initiative completion
review.

**Name-normalized invocation correction (2026-08-12):** The first resumption
task is implemented as an explicit `routing_equivalence_id`, separate from the
exact DBIR-diff `target_content_id`. The normalized ChangeSet projection removes
only logical/physical table, column, and derived SQL identifier choices owned
and already asserted by DBIR. It retains versions, change/entity kinds, entity
IDs, structure, types, defaults, constraints, disposition, destructiveness,
dependency data, and non-SQL metadata. PostgreSQL AST comparison uses the same
identifier-normalized semantic boundary while preserving exact AST evidence.

The final PostgreSQL run retains all 362 case attempts, qualified Tests, and
completed routes with zero loss, but converges them to 212 provider invocations
instead of 278. It remains fully verified with 344 targets, 17 expected
no-target outcomes, and one diagnostic-backed expected rejection. The
case-qualified artifact projection still contains 688 SQL references with 117
exact contents; persistence deduplication remains explicitly secondary.

Focused/cumulative verification passes 221 framework tests, 737 DBIR tests,
365 PostgreSQL scenario/contract tests, and 16 PostgreSQL parser/projector/
emitter tests. Python compilation and diff hygiene pass. Incremental old/current
DBIR work has not started.

**Status:** Checkpointed - name-normalized invocation correction complete;
incremental DBIR remains the next separately reviewed batch.

**Incremental old/current correction (2026-08-12):** The next batch is complete
for the Initiative's Object/Property scope. `DBIRStatePair` carries a frozen
envelope around complete old/current databases and versions into DBIR diff;
`DBIRDiffOutput` retains that
context with the validated ChangeSet. PostgreSQL now validates the target state,
generates against the source state, and plans over the union dependency tree.
Bootstrap routing and the D-196 name-normalized invocation identity remain
verified and unchanged in responsibility.

The requested bounded matrix contains 18 standalone changes, seven dependent or
supersession groups, all 300 unordered pairs across those 25 units, and one
all-standalone-changes case: 326 incremental cases plus one matrix-shape contract
and one incremental routing-context contract.
Each case asserts exact ChangeSet kinds, identity presence, Boolean
destructiveness, target disposition, PostgreSQL syntax, and provider-owned AST
migration operations. The matrix exposed five product defects hidden by
bootstrap and direct renderer tests: ordinary property diffs crashed in recreate
detection; type and enum changes omitted required phases; type changes deleted
the old column without copying data; nullable-to-required emitted validation but
no `SET NOT NULL`; and PostgreSQL `RENAME COLUMN` was combined illegally with
comma-separated ALTER actions. All are corrected, and the affected low-level
PostgreSQL snapshots now record syntax-valid separate rename statements.

**Verification:** 328 incremental tests pass. The combined focused
framework/DBIR/incremental gate passes 1,309 tests; the unchanged bootstrap
PostgreSQL proof passes all 365 tests; the combined bootstrap plus incremental
PostgreSQL gate passes 693 tests; 75 PostgreSQL apply-schema snapshot parameters,
25 applicable migration-optimizer tests, and four AST projector tests pass.
Python compilation passes.

**Tracked discussion items:** Exact attachment-content persistence deduplication
remains secondary to the completed invocation deduplication. Extending this
pairwise matrix to every currently visible DBIR entity change class would begin
at 903 pairs before dependency groups, so association/unique/index/check/
sequence coverage is deliberately deferred to separately bounded initiatives.
Sequence diff also still consumes the legacy change module and should be unified
before its incremental matrix. One unrelated existing optimizer unit constructs
`CreateIndexIntent` without its now-required `definition`; it is excluded from
the applicable 25-test gate and remains ordinary legacy test debt. A broader
cross-entity diff run also reaches 1,384 passes before the unrelated existing
`test_force_recreate_index` fixture assigns tuple metadata through a trailing
comma; that index-test defect is likewise deferred from the Object/Property
batch.

**Status:** Checkpointed - incremental Object/Property DBIR handling complete;
Founder review and Initiative completion discussion requested.

**Gateway tightening (2026-08-13):** The incremental PostgreSQL assertions now
compare complete projected operation records (phase, kind, schema, table,
subject, and target) with exact multiplicity. A two-column-rename case must
therefore match both old/new column pairs and cannot pass through a loose
existence check. The focused incremental/projector gate passes 333 tests and
the combined bootstrap plus incremental PostgreSQL gate passes 698 tests. The
additional test is a bounded duplicate-kind contract for two independent
column renames; the 326-case matrix remains unchanged.

**Founder decision (2026-08-13):** Approved. WI-0015 and the PostgreSQL v16
Layer, name-normalized invocation deduplication, and bounded incremental
Object/Property proof are accepted. Deferred cross-entity, persistence,
sequence, legacy-test, and other-provider work remains non-blocking.

**Status:** Closed - Accepted through D-199.

### RD-046 - WI-0014 DBIR and DBIR-Diff Layer Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0014, DBIR/DBIR-diff Layer adapters, production DBIR corrections, and Object/Property pytest suites |
| Referenced Section | APPIR-to-DBIR generation/validation and DBIR-to-ChangeSet generation/validation |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-11 |
| Status | Closed - Accepted through D-190 |
| Comment | The separately bounded DBIR and DBIR-diff batch is implemented and verified; PostgreSQL and later Layers remain unchanged. |

**Assessment:** `DBIRTransition` requires an admitted APPIR `Observable`, invokes
the production `build_db_ir` and `ModelIRValidator`, retains native/canonical
DBIR artifacts and diagnostics, and propagates only error-free finalized
`DatabaseDBIR` values. `DBIRDiffTransition` requires that admitted DBIR
`Observable`, creates a deterministic empty-to-current bootstrap ChangeSet,
and validates it with both semantic and data-batching ChangeSet validators.
The bootstrap is deliberate for the current single-state Object/Property
Scenarios; old-to-new incremental variation can be added when a suite authors
two application states.

Four separate pytest suite classes cover Object DBIR, Property DBIR, Object
DBIR diff, and Property DBIR diff. They reuse the upstream declarations while
applying Layer-specific representative qualification at the individual
binding, so a value excluded for `autoGenerate` does not disappear from an
unrelated Boolean member. A DBIR-specific complete base supplies the valid
identity/primary-key context needed to keep an attribute suite orthogonal to
unrelated database invariants.

Production corrections preserve APPIR indexes, sequences, primary unique-set
flags, typed property attributes, deterministic derived-check names, enum
diagnostic flattening, and deterministic object diff order. Pre-finalization
association access now fails explicitly, and compatibility guards keep the
existing DBIR/ChangeSet unit contracts valid.

**Verification:** 718 DBIR product/contract tests pass: 357 DBIR parameters,
357 DBIR-diff parameters, and four direct Layer contracts. The focused DBIR
regression gate passes 633 tests; APPIR passes 698 tests; Schema/framework
passes 2,547 tests. The combined report independently reconciles 357 planned
DBIR routes and 357 planned DBIR-diff routes with zero lost cases. All 194
expected DBIR rejection attempts reconcile to diagnostics; there are no
missing or unexpected rejections.

**Canonical-name correction (2026-08-12):** Founder review identified that
metadata preservation alone did not prove the critical DBIR canonical-name
derivation or override behavior. Independent Object `metadata.db.tableName`
and Property `metadata.db.columnName` Orthogonal Sets now cover omission,
valid override, invalid SQL identifier, and wrong JSON type. Projection
evidence explicitly asserts `canonical_name` and `is_name_overridden` against
the configured `CanonicalNameGenerator` or exact metadata override. The DBIR
validator now emits the registered `invalid_table_name_override`, matching its
existing `invalid_column_name_override` responsibility. Schema rejects wrong
types, DBIR rejects invalid SQL identifiers, and omitted/valid names reach DBIR
diff. Verification passes 2,329 Schema tests, 698 APPIR tests, and a 758-test
DBIR/framework/unit gate. The latest four-Layer report independently reaches
all 357 planned DBIR and 359 DBIR-diff routes with zero loss and reconciles all
216 expected DBIR rejections, including 12 invalid-table and 21 invalid-column
override occurrences.

**Requested decision:** Accept WI-0014 and authorize the separately bounded
WI-0015 PostgreSQL provider Layer batch, or request DBIR-limited corrections.

**Class review - `DBIRTransition` (2026-08-12):** Accepted by the Founder. The
review confirmed that it consumes only an admitted APPIR Observable, invokes
the production `build_db_ir`, finalizes the complete `DatabaseDBIR`, validates
it through `generators.db_generator.validator.db_ir_validator.ModelIRValidator`,
retains artifacts and diagnostics, and propagates only an error-free DBIR
target. Unexpected builder/finalization exceptions remain product errors rather
than being misclassified as ordinary validation rejections.

**Class review - `DBIRValidationDiagnostic` (2026-08-12):** Accepted by the
Founder. The adapter retains the native `GenValidationIssue` alongside its
stable code, message, path, object, severity, domain, details, and deterministic
content identity. It performs no validation and introduces no parallel product
rules.

**Class review - `DBIRValidityExpectation` (2026-08-12):** Accepted by the
Founder for the current Object/Property scope. It requires exactly one native
`DatabaseDBIR` artifact and exact equality between expected and observed error
code sets; the enclosing `ExpectedOutcome` independently asserts target versus
rejection disposition. Per-code diagnostic multiplicity remains visible in
reports and will be reconsidered when multi-object and incremental scenarios
can produce repeated same-code failures in one transition.

**Class review - `DBIRProjectionExpectation` (2026-08-12):** Accepted by the
Founder after the canonical-name correction. For the bounded Object/Property
scope it now proves persistent projection, defaults, unique-set primary state,
collection membership, generated table/column canonical names, exact metadata
overrides, and override flags. Other entity-specific canonical projections
remain owned by their future Orthogonal Sets and Expectations.

**Class review - DBIR Layer definition and pytest wiring (2026-08-12):**
Accepted by the Founder. The reusable `dbir` `TransitionLayer` declares APPIR
as its parent and owns only `DBIRTransition`; pytest collection binds each
authored Object/Property suite declaration to that Layer while `conftest.py`
supplies the Schema-to-APPIR-to-DBIR parent chain. The planner rejects Layer
mismatches, and the definition contains no product expectation or Scenario
policy.

**Class review - `DBIRDiffTransition` (2026-08-12):** Accepted by the Founder
for the explicitly bounded bootstrap path. It consumes only an admitted DBIR
Observable, invokes the production empty-to-current `build_changeset`, retains
the native/canonical ChangeSet, applies both semantic/cross-entity and
data-batching validators, and propagates only error-free targets. `from_version`
is intentionally absent and `scenario-target` is deterministic test version
evidence. The minimal object ODT is valid for create-only bootstrap changes;
the next incremental step will introduce a first-class old/new state pair and
complete dependency topology rather than reusing this bootstrap input shape.

**Class review - `DBIRDiffValidationDiagnostic` (2026-08-12):** Accepted by the
Founder. The Layer-owned adapter retains each native semantic or data-batching
`GenValidationIssue` together with stable report fields and deterministic
identity. It performs no ChangeSet validation or expected-outcome inference.

**Expectation review - DBIR diff (2026-08-12):** The Founder authorized the
recommended bootstrap projection correction and required comprehensive
change-kind handling when incremental scenarios are introduced.
`DBIRDiffValidityExpectation` retains the established exact error-code-kind
contract. `DBIRDiffProjectionExpectation` now proves not only versioning,
CreateObject-only bootstrap shape, deterministic IDs, and one change per source
Object, but also exact canonical equality between every source DBIR Object and
the Object carried by its `CreateObject`. A focused negative contract changes
the payload while retaining the same ID and proves the expectation fails. The
bootstrap diff gate plus direct contracts passes 364 tests.

The incremental follow-up must introduce change-kind-specific expectations for
every supported Object, Property, Association, Unique Set, Index, Sequence, and
Check create/modify/delete/rename/recreate operation. Each expectation must
assert the applicable old/new/native payload, identity, disposition,
destructiveness, and relevant dependency context; it must not reuse the
CreateObject bootstrap assumption.

**Expectation acceptance (2026-08-12):** The Founder accepted
`DBIRDiffValidityExpectation` and the corrected
`DBIRDiffProjectionExpectation` for this bootstrap scope. D-185 remains the
binding expectation contract for later incremental old-to-new suites.

**Auto-generation correction (2026-08-12):** Review found that the ordinary
single-member `autoGenerate` suite could only exercise `false`: `true` depends
on property type, nullability, default/computed/persistence state, and sole
primary-key topology. A separate Property APPIR suite crosses the full
seven-value
auto-generation configuration Orthogonal Set with sole and composite primary
key topologies. The declaration uses an explicit complete-list combination so
each curated `uniqueSets` topology remains one member value rather than being
split into arbitrary list subsets. Its 14 APPIR cases cover both topologies and
terminate the two nonpersistent combinations. The remaining 12 cases qualify
to DBIR to cover the valid integer, GUID, and ULID forms plus unsupported-type,
explicit-default, computed, and composite-primary-key rejection families. Only
the three valid sole-primary-key forms qualify into DBIR diff.

**Persistence-boundary correction:** Founder review rejected retaining
nonpersistent properties in `ObjectDBIR`. APPIR now owns the contradictory
`autoGenerate=true` plus `isPersistent=false` rule and emits
`property_autogenerate_requires_persistence`; DBIR construction continues to
project only persistent properties. The dedicated APPIR suite proves this
configuration, while DBIR qualification excludes it and retains the type,
default, computed, and sole/composite-primary-key cases. The defensive DBIR
validator rule for directly constructed invalid DBIR remains unchanged, but it
is not part of the normal APPIR-to-DBIR route.

**Updated verification:** A combined 789-test DBIR/framework/builder/validator
gate passed before the persistence-boundary review. After correction, the full
APPIR gate passes 712 tests and the combined DBIR/framework/builder/validator
gate passes 787 tests. Its report independently reconciles 369/369 DBIR routes
and 362/362 DBIR-diff routes with zero loss. All 100 expected DBIR rejections
have diagnostics, with no unexpected or diagnostic-free rejection. The three
positive auto-generation configurations continue to reach DBIR diff and retain
exact source Object payloads in their `CreateObject` changes.

**Resolution:** The Founder accepted WI-0014 and directed progress to the next
step. WI-0014 is complete through D-190, and WI-0015 PostgreSQL v16 Layer work
is active.

### RD-045 - WI-0013 APPIR Layer Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0013, production `app_model/`, APPIR Layer adapters, and Object/Property APPIR pytest suites |
| Referenced Section | Complete APPIR building, semantic validation, evidence, and Schema-to-APPIR routing |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-10 |
| Status | Closed - Accepted through D-175 |
| Comment | The separately bounded APPIR batch is implemented and verified; DBIR and later Layers remain unchanged. |

**Assessment:** `AppIRBuilder` now preserves duplicate Object occurrences for
semantic validation while retaining its established ID-keyed lookup. Explicit
Property defaults retain presence, including explicit null, and
`AppIRValidator` applies general compatibility checks across every declared
property type and applicable type attributes. Incompatibilities emit the
registered `property_default_incompatible` issue.

`AppIRTransition` receives only an admitted Schema Observable, invokes the real
builder and validator once, retains one native/canonical APPIR artifact and all
native/canonical diagnostics, and propagates only an error-free `AppModelIR`.
Three separate pytest-native suite classes cover Object APPIR validation,
Property APPIR validation, and duplicate Object ID validation. Each suite owns
one derived Input Space and builds its own expected result before execution.

**Verification:** 347 focused APPIR scenario parameters passed; all 414 tests
under `tests/app_model` passed; 1,373 Schema parameters and 197 framework tests
passed; the curated combined gate passed 1,970 tests. The final APPIR persisted
catalog contains one plan directory and maps 347 pytest parameters directly to
their input files.

**Requested decision:** Accept WI-0013 and authorize the separately bounded
WI-0014 DBIR/DBIR-diff implementation batch, or request APPIR-limited
corrections.

**Observable/reporting correction (2026-08-11):** The concrete APPIR transition
now receives the admitted Schema `Observable` envelope, validates its parent
Layer, and only then extracts the `CompleteApplicationInput`; the framework no
longer unwraps child inputs implicitly. Completed shared pytest runs publish a
replace-on-run JSON catalog with one Schema/APPIR report and a run manifest.
Running with `pytest -s` prints the same Layer summaries and persisted path.
All 698 active APPIR tests and 214 framework tests pass.

**Assurance/telemetry correction (2026-08-11):** Reports now prove case flow
independently for every requested target Layer and every edge in that target's
path; a framework test covers simultaneous APPIR and DBIR targets. Diagnostic
assurance reconciles each rejection/error attempt with its own diagnostic and
expected outcome, including diagnostic code/severity/result breakdowns.
Non-canonical collection, planning, persistence, execution, per-Layer,
publication, and complete pytest-session durations are included in persisted
and `pytest -s` reporting. The corrected gate passes 698 APPIR and 216 framework
tests.

**Artifact consolidation correction (2026-08-11):** Persisted product inputs
now live under `output/test-reports/test-inputs` beside content-addressed run
reports. The run manifest links directly to the current input-plan manifest.
Input cleanup replaces the plan catalog before execution, while report cleanup
preserves that catalog and removes all prior report artifacts.

**Latest-run correction (2026-08-11):** Persisted report-run IDs now contain a
timezone-aware UTC timestamp and the canonical execution digest. Canonical
execution/report identities remain deterministic. Publishing a new run removes
the prior report directory, preserves the current `test-inputs`, and advances
`LATEST.txt`; automated repeat-publication coverage proves only one run remains.

**Founder correction direction (2026-08-11):** Keep the current work limited
to Schema and APPIR; DBIR observations belong to the later DBIR batch. Retain
the single `property-default-type-type-attributes` Orthogonal Set rather than
introducing a second type/type-attributes set. Document and apply the agreed
Representative Value policy.

**Correction evidence:** The coupled set now contains 102 values, including all
11 finite Property types, all three datetime timezone values, both explicit
enum storage formats, the omitted enum-storage default path, semantic enum
cases, explicit-null default composition, and representative structural and
cross-attribute failures. Schema-derived primitive members add one incompatible
JSON type. APPIR preserves duplicate Property occurrences and separate pytest
suite classes cover duplicate Object name, Property ID, and Property name.
Cross-attribute range/length/precision rules and enum semantics are validated
without introducing DBIR behavior. Verification passed 2,081 Schema scenarios
and 583 APPIR product-suite scenarios.

The follow-up maintainability refinement centralizes closed Schema/APPIR
vocabularies in typed constants and verifies their agreement with the JSON
Schema contracts. The cumulative APPIR/framework/unit gate now passes 859
tests. Persisted JSON values remain unchanged because the constants are
string-valued enums.

**Scalar omission and nullability correction (2026-08-11):** Representative
Values now carry first-class `PRESENT`/`OMITTED` state. Schema requiredness
determines whether an omitted scalar is valid; composition removes omitted
paths while preserving explicit present nulls; normalization, Scenario
identity, planning, and persisted `_case.json` evidence retain presence.
`isNullable` has moved into the existing coupled
`property-default-type-type-attributes` set rather than remaining an
independent Scenario Space. The set now has 106 values covering omission and
default-true behavior, explicit true/false, wrong type, and nullable versus
non-nullable explicit-null defaults. APPIR uses a separate default-projection
Expectation to assert the resulting default values and the `has_default`
distinction. Verification passed 2,293 Schema scenarios, 671 APPIR product
scenarios, and 881 combined APPIR/framework/unit tests.

**APPIR default convergence correction (2026-08-11):** Every Object/Property
Schema default is now explicit APPIR state. The builder already materialized
top-level Boolean defaults and now also materializes enum
`storageFormat=integer` and datetime `timezone=naive`. Omitted and explicitly
defaulted Schema inputs therefore produce the same APPIR artifact content ID;
explicit `default: null` remains different from omission through
`has_default`. Before a child Layer executes, case-distinct parent Observables
with equal target-content identity converge to one production invocation.
Per-case attempts, Expectations, route outcomes, and provenance remain intact
over the shared Observation. The focused APPIR gate passes 677 tests and the
cumulative framework plus all APPIR unit/product tests pass 963 tests.

**Legacy test archive correction (2026-08-11):** The seven pre-existing APPIR
unit-test modules and their `sample_schema` fixture now live under
`tests/app_model_old`. Pytest excludes `*_old` directories from normal
discovery, consistent with the repository archive convention. Active
`tests/app_model` contains the six pytest-native Object/Property suites,
current APPIR semantic/default/convergence contract tests, and shared scenario
support only. Active collection and execution pass 713 APPIR tests; the
cumulative active APPIR/framework gate passes 924 tests.

**Provider-routing correction (2026-08-11):** The direct parametrized
`test_app_ir_default_validation.py` semantic matrix has been removed. The
coupled Manual Provider now contains the two schema-valid cases that were
previously unique to it: a future-only datetime default in the past and a
past-only datetime default in the future. All default compatibility and
cross-attribute semantic behavior now reaches APPIR through Schema admission,
complete input composition, `AppIRBuilder`, `AppIRValidator`, and the Property
APPIR suite's case-derived Expectations. The coupled set has 108 values. Active
APPIR collection passes 698 tests and the cumulative active APPIR/framework
gate passes 909 tests.

**Founder decision (2026-08-11):** Accepted. The final review confirmed that
APPIR uses every Object/Property Orthogonal Set while filtering each Scenario
Space to Schema-valid representatives before recomputing pairwise coverage.
The 698-item APPIR collection therefore correctly differs from the 2,329-item
Schema collection; Schema-invalid rejection cases do not propagate. The
Founder authorized progress to WI-0014.

**Resolution:** WI-0013 is completed and accepted. WI-0014 DBIR and DBIR diff
is activated.

**Status:** Closed.

### RD-044 - Pytest-Native Schema Proof and WI-0019 Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0019 and WI-0029 through WI-0032 |
| Referenced Section | Pytest-native authoring, qualified planning/evidence, adapter, and Object/Property Schema migration |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-10 |
| Status | Closed - Accepted through D-157 |
| Comment | The approved Architecture v3.1 correction is implemented and the Schema consumer proof is resubmitted without transitional framework TestSuite/Test authoring. |

**Assessment:** Product developers now maintain two direct pytest suite classes:
`TestObjectSchemaValidation` and `TestPropertySchemaValidation`. Each declares
the Schema Layer, its Orthogonal Sets, one explicit pairwise strategy, and one
parameterized method that returns a case-specific `ExpectedOutcome`. Compilation
occurs before production; all parameters in a suite report exact evidence from
one lazy shared run. The engine remains the only production executor and only
admitted TARGET Observables can propagate.

The existing pairwise implementation was found to enumerate the Cartesian
product before selection. It now constructs deterministic pair coverage
incrementally, allowing the eleven-space Property Input Space to plan without
exponential materialization while preserving complete pair coverage.

**Verification:** 1,117 focused Object/Property parameters passed; 1,314
cumulative initiative tests passed; Python compilation, focused pytester
adapter tests, deterministic pair-coverage tests, removed transitional-contract
scan, and diff hygiene passed. The only warning is the existing sandbox cache
write restriction.

**Founder decision:** Accepted. The Founder confirmed the completed proof looks
great and proceeded to the next developer-experience enhancement.

**Resolution:** WI-0032 and WI-0019 are accepted. WI-0013 APPIR implementation
is unblocked. D-158 subsequently adds inspectable persisted input projections
without reopening the accepted execution boundary.

**Status:** Closed.

### RD-043 - Milestone Plan v2.9 Review

| Field | Value |
|---|---|
| Referenced Artifact | `milestone-plan.md` v2.9.0; WI-0029 through WI-0032 |
| Referenced Section | Pytest-native correction sequence, dependencies, acceptance criteria, and verification |
| Author | Project Planner / Orchestrator |
| Date | 2026-08-10 |
| Status | Closed - Approved under D-147 Founder direction |
| Comment | The plan decomposes approved Architecture v3.1 into four dependency-ordered work items and then resumes the existing APPIR-to-PostgreSQL product proof. |

**Assessment:** The sequence isolates authoring models, qualified planning and
runtime evidence, pytest integration, and product migration. The surfaces
overlap and therefore remain sequential. Each item has focused verification;
WI-0032 retains the cumulative Schema/WI-0019 gate. No deferred xdist or new
product-Layer scope is introduced.

**Founder decision:** D-147 authorizes the remaining reasonable in-scope
planning decisions and direct progress toward the necessary output.

**Resolution:** Milestone Plan v2.9 and WI-0029 through WI-0032 are approved.
Advance to Milestone Execution beginning with WI-0029.

**Status:** Closed.

### RD-042 - Architecture Specification v3.1 Review

| Field | Value |
|---|---|
| Referenced Artifact | `architecture.md` v3.1.0 |
| Referenced Section | Pytest authoring descriptors, compiled declarations, planning/execution, pytest adapter, class responsibility summary, and migration |
| Author | Software Architect / Orchestrator |
| Date | 2026-08-10 |
| Status | Open - Founder review requested |
| Comment | Architecture v3.1 defines the class boundaries that implement approved Requirements v1.3 while retaining framework-authoritative execution and evidence. |

**Assessment:** Product suite classes are ordinary pytest-recognizable classes,
including separate `TestObjectSchemaValidation` and
`TestPropertySchemaValidation` suites that both reference `SchemaLayer`.
Orthogonal Sets and the suite's Scenario-Space composition strategy are declared
directly by each suite; authoring descriptors, `ScenarioTestCase`, and
`ExpectedOutcome` form the public authoring boundary. `AuthoringCompiler`,
`SuiteDeclaration`, `TestDeclaration`, `QualifiedTestCompiler`, and
`QualifiedTestDeclaration` form the internal compilation/planning boundary.
`ScenarioPytestPlugin`, `ScenarioRunSession`, and
`ScenarioPytestItem` isolate pytest discovery and evidence reporting. The
existing engine alone executes production, evaluates compiled assertions, and
propagates successful targets.

**Founder question (2026-08-10):** How will Scenarios be partitioned?

**Assessment:** They should not be publicly or post-generation partitioned.
Each declared Orthogonal Set already produces one Scenario Space containing its
configured valid and invalid Representative Values. Direct Orthogonal Sets and
explicit composition groups are independent suite inputs with union semantics.
The planner derives internal input-source declarations solely for provenance
and Test qualification. Layer-specific test methods interpret Scenario metadata
when building ExpectedOutcomes.

**Founder direction (2026-08-10):** Proceed with this simplification.

**Architecture revision:** Removed public `InputPartition`; suites now declare
Orthogonal Sets directly. Requirements v1.2 and Architecture v3.1 use internal
input-source identity and preserve validity as Scenario metadata rather than a
suite/input type.

**Founder class review - product Test Suite (2026-08-10):** Approved. A
pytest-recognizable product class owns one coherent concern, one Layer, its
direct Orthogonal Sets/explicit composition groups, and its test methods.
Multiple product suite classes may reference the same Layer. The attached
`SuiteAuthoringDescriptor` is framework metadata and is not a separately
maintained product class.

**Founder class review - pytest test method (2026-08-10):** Approved. A
decorated pytest method is the product-facing Test. It receives one immutable
qualified-case context per parameter, returns exactly one declarative
`ExpectedOutcome`, and never invokes production or reads a live Observation.
The engine performs the authoritative assertion and downstream gating; product
authors do not construct a separate public framework `Test` object.

**Founder class review - test parameter projection (2026-08-10):** Approved
with rename. `QualifiedCaseContext` is renamed `ScenarioTestCase` to express its
developer-facing role: one immutable pytest parameter projecting an exact
Scenario/composition provenance path and the canonical complete input it
produced. It is a read-only view over authoritative planning models, not another
source of identity or execution state.

**Founder class review - pytest discovery flow (2026-08-10):** Approved. Suite
and test decorators attach immutable metadata directly to their Python class and
method without a process-global registry. The pytest plugin claims decorated
suites during collection, compiles one ExpectedOutcome per ScenarioTestCase,
creates custom scenario items, and later reports evidence from one selected
shared engine run; product modules never register with or call the planner or
engine manually.

**Founder class review - ExpectedOutcome (2026-08-10):** Approved.
`ExpectedOutcome` is the immutable assertion declaration returned per
`ScenarioTestCase`. Its factory API declares expected target, rejection, or
no-target plus zero or one root Expectation. It contains no actual result or
propagation behavior; `ERROR` cannot be expected, and only the engine compares
it with the shared Observation and gates the actual target.

**Founder class review - product Expectation (2026-08-10):** Approved. The
pytest test method decides the expected result and selects an optional focused
Expectation. Product Expectations remain immutable reusable evidence assessors:
they inspect only the already-captured Observation/context, return structured
assessment evidence, and neither execute production nor control propagation.

**Founder class review - compilation responsibility (2026-08-10):** Approved.
`AuthoringCompiler` only validates decorated pytest metadata and emits immutable
Suite/InputSource/Test declarations. After `ExecutionPlanner` generates and
deduplicates cases, a separate `QualifiedTestCompiler` creates
`ScenarioTestCase` projections, invokes expectation-builder methods, validates
ExpectedOutcomes, and emits `QualifiedTestDeclaration` values. Neither compiler
executes a product Layer.

**Founder class review - SuiteDeclaration (2026-08-10):** Approved. The
immutable internal declaration is the pytest-independent replacement for the
current framework TestSuite model. It binds one suite ID to one Layer, ordered
input-source and Test IDs, and non-semantic authoring provenance; it contains no
pytest class object, Scenario, result, or execution behavior and is never
constructed directly by product authors.

**Founder terminology clarification (2026-08-10):** One Orthogonal Set produces
one Scenario Space, and a Test Suite's multiple Scenario Spaces produce its
Input Space. Retain these established terms.

**Assessment:** Confirmed by the existing `InputSpace` contract. The suite
declares its Scenario-Space composition strategy once; `SuiteDeclaration`
carries it and `ExecutionPlanner` passes it to `InputSpace.derive(...)`. One
Scenario Space forbids a strategy; multiple Scenario Spaces require explicit
Cartesian or pairwise composition. `InputSourceDeclaration` and separate
composition groups are unnecessary.

**Founder execution clarification (2026-08-10):** Scenario/Input-Space
derivation applies at the first Layer only; after that, Layers consume
Observables.

**Assessment:** Confirmed. Planning derives Scenario Spaces, one Input Space per
suite, complete inputs, and canonical Execution Cases. Every case enters runtime
at the root Layer. Each child receives only its parent's admitted TARGET
Observable; it never regenerates Scenarios, rebuilds Input Space, or recomposes
the original input. Every attempt still records an Observation, distinct from
the Observable admitted across an edge.

**Architecture revision:** Requirements v1.3 and Architecture v3.1 supersede the
intermediate internal input-source wording recorded above. `SuiteDeclaration`
now directly owns Orthogonal Set IDs and the optional/required Scenario-Space
composition strategy, and the root-to-Observable execution boundary is explicit.

**Founder class review - TestDeclaration (2026-08-10):** Approved. This is a
transient immutable compilation model created from one decorated pytest method.
It carries stable Test/suite identity, source provenance, and the
`ScenarioTestCase -> ExpectedOutcome` builder reference. Callable identity is
never canonical. `QualifiedTestCompiler` consumes it, and only concrete
QualifiedTestDeclarations enter the final Execution Plan.

**Founder class review - QualifiedTestDeclaration (2026-08-10):** Approved.
This is one final immutable parameterized assertion in the Execution Plan. It
binds Layer/suite/Test, ScenarioTestCase, canonical Execution Case, original
ScenarioRequest IDs, one concrete ExpectedOutcome, and authoring provenance.
Distinct qualified Scenario groups may retain separate declarations and pytest
items while sharing one canonical Layer attempt; conflicting outcomes for the
same Layer/suite/Test/case fail planning.

**Founder class review - QualifiedTestCompiler (2026-08-10):** Approved. The
stateless compiler receives suite/Test declarations and planned Scenario-group
case sources, creates ScenarioTestCase projections, invokes builders, validates
exactly one ExpectedOutcome per qualification, rejects conflicts after case
deduplication, and emits deterministic QualifiedTestDeclarations. It performs
no Scenario generation, input composition, product execution, Expectation
evaluation, or pytest item construction.

**Founder execution direction (2026-08-10):** Stop pausing for each remaining
class and make reasonable in-scope decisions required to deliver the necessary
output.

**Resolution assessment:** The remaining adapter/runtime boundaries introduce
no new product scope. `ScenarioPytestPlugin` remains a thin collection adapter;
`ScenarioRunSession` owns one selected lazy engine run and immutable Run Record;
`ScenarioPytestItem` only maps exact QualifiedTest evidence to pytest pass/fail.
The planner retains one Input Space per suite and root case derivation, the
engine retains once-per-case/Layer execution and Observable propagation, and
the Run Record gains compiled authoring/qualified pytest provenance. Unsupported
multi-worker scenario execution fails explicitly.

**Requested decision:** Review and approve Architecture Specification v3.1, or
request class-level changes. Approval advances the initiative to Milestone
Planning for v2.9; it does not authorize implementation.

**Founder decision (2026-08-10):** Approved with authority to complete the
remaining reasonable in-scope architecture decisions without further
class-by-class pauses.

**Resolution:** Architecture Specification v3.1 is authoritative. Advance to
Milestone Planning v2.9; implementation remains governed by that plan.

**Status:** Closed.

### RD-041 - Requirements Specification v1.1 Review

| Field | Value |
|---|---|
| Referenced Artifact | `requirements.md` v1.1.0 |
| Referenced Section | Core Principles; FR 11, 13, 20-21, 26-33, 37, and 41-45; assumptions, risks, constraints, and success criteria |
| Author | Requirements Analyst / Orchestrator |
| Date | 2026-08-10 |
| Status | Open - Founder review requested |
| Comment | Requirements v1.1 translates the approved RD-040 direction into a pytest-native product authoring contract without allowing pytest tests to become a stateful execution pipeline. |

**Assessment:** A suite class owns one product concern, one Layer, and one or
more named input partitions. Partitions union by default and compose only when
explicit. Test methods apply to every qualified case by default, may narrow only
by named partitions, and build one immutable expected outcome per applicable
case. The engine retains production execution, assertion evaluation, target
admission, and downstream propagation; the pytest adapter exposes stable
parameterized evidence from the shared Run Record. Exact decorator/plugin names
remain architecture decisions. No critical requirement unknown remains.

**Founder clarification (2026-08-10):** Confirm that Schema validation has
multiple product Test Suites, including separate Object Schema Validation and
Property Schema Validation suites.

**Assessment:** Confirmed. The cardinality is many Test Suites to one Layer:
each suite references exactly one Layer, while multiple suites may reference the
same Layer. Requirements v1.1 now states this explicitly and identifies validity
as an input partition rather than a suite boundary.

**Requested decision:** Approve Requirements Specification v1.1 and authorize
Architecture Discovery for Architecture v3.1, or request requirement changes.
Implementation remains frozen.

**Founder decision:** Pending.

**Founder decision (2026-08-10):** Approved.

**Resolution:** Artifact Revision. Requirements v1.1 is authoritative. Advance
to Architecture Discovery to prepare Architecture v3.1. Implementation remains
frozen.

**Status:** Closed.

### RD-040 - Pytest-Native Authoring Architecture Evolution Review

| Field | Value |
|---|---|
| Referenced Artifact | `architecture-evolution-m7-pytest-authoring.md` v0.1.0 |
| Referenced Section | Entire proposal; especially authoring, compilation, execution ownership, and migration |
| Author | Software Architect / Orchestrator |
| Date | 2026-08-10 |
| Status | Open - Founder review requested |
| Comment | The RD-039 discussion demonstrated that the current public `TestSuite(...)` and `Test(...)` construction model is not the intended developer experience. The proposal makes pytest modules/classes and test methods the authoring surface while retaining immutable compiled declarations inside the framework. |

**Assessment:** A framework Test Suite should represent one coherent product
verification concern, such as Object Schema Validation. Its declared input
partitions contribute qualified cases by union unless composition is explicit.
A pytest test method defines an independent assertion and builds one structured
expected outcome per qualified case. The execution engine, not pytest tests,
continues to own shared production execution, target admission, downstream
routing, and the authoritative Run Record. A dedicated pytest adapter projects
that evidence into stable parameterized pytest items.

**Requested decision:** Approve the pytest-native authoring direction and
authorize preparation of Requirements v1.1, Architecture v3.1, Milestone Plan
v2.9, and independently reviewed implementation Work Items; or request changes
to the proposal. RD-039 implementation acceptance and APPIR work remain paused
until this Architecture Evolution is resolved.

**Founder decision (2026-08-10):** Approved.

**Resolution:** Artifact Revision. The pytest-native direction is accepted.
Return to Requirement Discovery to revise the Founder-owned Requirements
Specification before Architecture v3.1 and Milestone Plan v2.9 are prepared.
Implementation remains frozen.

**Status:** Closed.

### RD-039 - WI-0019 Schema-Completion Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0019, Schema Layer definition/transition/expectation, Object and Property Schema suites |
| Referenced Section | Final Schema result routing, suite declarations, and downstream-admission proof |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-10 |
| Status | Open - Founder review requested |
| Comment | This separately bounded batch completes Schema before APPIR production behavior changes begin. |

**Implementation evidence:**

- `SchemaValidationTransition` invokes the production `SchemaValidator` for
  every document in each complete input. It returns `TARGET` with the unchanged
  complete input only when no Schema diagnostics exist and returns `REJECTION`
  with no target when any document has a Schema issue.
- Schema product configuration declares explicit valid-only or valid/invalid
  spaces per Object/Property Orthogonal Set. The effective Bindings set
  `valid=True` or `valid=False`, so providers finalize already-filtered Scenario
  Spaces before planning.
- Each filtered suite declares the matching expected transition kind:
  `EXPECT_TARGET` for valid inputs and `EXPECT_REJECTION` for invalid inputs.
  The reusable `SchemaValidityExpectation` still requires no diagnostics for a
  valid Scenario and the established `schema_validation_error` diagnostic for
  an invalid Scenario.
- Schema Expectation metadata derives every actual document schema ID from the
  authoritative attempted complete input; it does not contain a fixed
  Object-schema assumption.
- `string-default-exceeds-max-length` is now Schema-valid and proceeds to the
  APPIR boundary. WI-0013 retains the general default/type/type-attribute
  semantic validation obligation and this regression case.
- Object and Property tests contain no per-Orthogonal-Set or per-value expected
  result branches. Every declared provider-filtered space is evaluated against
  its configured result contract.
- The mixed Schema-to-APPIR-probe graph proves every Schema case executes once,
  valid targets are admitted and execute downstream once, expected rejections
  terminate without a target, and rejected cases do not prevent unrelated valid
  cases from continuing.
- Focused Schema verification passes with 9 tests. Cumulative I1-I7 plus Schema
  verification passes with 196 tests. Python compilation and diff hygiene pass;
  scans find no Schema-test reference to the APPIR-specific regression ID and no
  per-value/per-set result branching.

**Requested decision:** Accept the WI-0019 Schema-completion batch, mark WI-0019
Completed, and authorize the separately bounded complete APPIR
building/validation batch; or request Schema-limited corrections.

**Class-wise review checkpoint - `SchemaValidationTransition` (2026-08-10):**
The Founder reviewed the complete-input validation loop, all-document diagnostic
collection, rejection-without-target behavior, and unchanged complete-input
target handoff. The class is accepted as designed. Resolution: No Action.

**Class-wise review checkpoint - `SchemaValidityExpectation` (2026-08-10):**
The Founder reviewed Scenario-provenance validity derivation, exact
`schema_validation_error` matching for invalid inputs, no-diagnostic matching
for valid inputs, attempted-document schema-ID derivation, and structured
mismatch evidence. The class is accepted as designed. Resolution: No Action.

**Class-wise review checkpoint - `SchemaValidationDiagnostic` (2026-08-10):**
The Founder reviewed retention of the native production issue, document-qualified
stable projections, deterministic diagnostic identity, and reliance on the
authoritative attempt for the complete document and schema ID. The unchanged
class is accepted as designed. Resolution: No Action.

**Founder review comment - Schema Test Suite ownership and pytest mapping
(2026-08-10):** The inline Test Suite declarations in `create_schema_layer` are
not the intended maintainability boundary. The Founder expected separate
classes for the Schema Test Suites and expected the framework Test Suite
structure to map clearly to the pytest test-suite structure. Implementation is
paused pending discussion of the correct relationship; no suite refactor is
authorized yet.

**Initial assessment:** Dedicated product-owned Schema Test Suite declaration
classes can improve ownership, naming, reuse, and class-wise review. A single
class serving simultaneously as the runtime framework declaration and as a
pytest collection class would conflate two lifecycles: framework suites require
resolved engineering declarations and participate in execution planning, while
pytest classes are collection containers with pytest-controlled construction.
The recommended direction is an explicit one-to-one review/test mapping between
separate framework suite declarations and pytest modules or collection classes,
without making the same class own both responsibilities. Final resolution
remains under Founder discussion.

**Founder resolution (2026-08-10):** Proceed with separate
`SchemaValidTestSuite` and `SchemaInvalidTestSuite` framework declaration
classes and paired `TestSchemaValidTestSuite` and
`TestSchemaInvalidTestSuite` pytest collection classes. The mapping is at the
suite-type level; framework declarations and pytest collection remain separate
runtime responsibilities. Remove misleading bare suite-ID constants, replace
the generic Boolean validity tuple with explicit suite-class configuration, and
retain the one-public-class-per-file convention. Resolution: Artifact Revision.

**Suite-class correction evidence (2026-08-10):**

- `SchemaValidTestSuite` and `SchemaInvalidTestSuite` now occupy dedicated
  modules and own their suite identity, provider-filtered Orthogonal Set,
  expected transition kind, declarative Test, and Schema Expectation.
- `create_schema_layer` now accepts explicit Schema Test Suite instances only;
  inline validity-driven suite construction and the misleading bare suite-ID
  constants are removed.
- Object/Property configuration selects explicit suite classes per Orthogonal
  Set rather than passing a generic Boolean validity tuple.
- `TestSchemaValidTestSuite` and `TestSchemaInvalidTestSuite` occupy matching
  pytest modules and verify each framework suite type across every applicable
  declared Orthogonal Set. They are separate pytest-controlled classes and do
  not inherit the runtime framework declaration types.
- Focused Schema verification passes with 10 tests; cumulative initiative
  verification passes with 197 tests. Python compilation and diff hygiene pass.

The suite-class correction is resubmitted for continued class-wise RD-039
review. No APPIR implementation has begun.

**Founder mapping clarification (2026-08-10):** The intended suite boundary is
the product pytest suite represented by modules such as
`tests/schema/object/test_schema_validation.py`, not the valid/invalid Scenario
partition. The current `SchemaValidTestSuite` / `SchemaInvalidTestSuite` type
mapping therefore does not represent the desired maintainability boundary.
Further implementation is paused while the Object/Property suite model is
confirmed.

**Assessment:** The Object Schema Validation and Property Schema Validation
pytest modules each exercise several independent Orthogonal Set spaces. Valid
and invalid provider selections are input partitions with different expected
results inside those product suites; they are not independently meaningful
product-suite types. Because the framework `TestSuite` contract derives one
Input Space and multiple Orthogonal Sets imply composition rather than union,
one aggregate runtime `TestSuite` cannot directly represent every independent
space in a pytest module. The recommended mapping is one product-owned suite
class type per pytest module, instantiated once per independent Orthogonal Set
and expected validity partition. Final resolution remains under Founder review.

**Founder model discussion - pytest-native developer experience (2026-08-10):**
Revisit the framework `TestSuite` and `Test` model itself. The desired developer
experience maps a Test Suite to a pytest suite: it declares an Orthogonal Set
and Layer. A Test maps to a parameterized pytest test over qualified Scenarios,
builds the applicable Expectation, asserts the observed result, and participates
in passing successful Layer results downstream. Simplicity and direct pytest
recognition are primary design goals. No implementation is authorized while
the model is being assessed.

**Initial architectural assessment:** Suite-to-pytest-suite and
Test-to-parameterized-pytest-item mappings are coherent. Directly returning or
passing values between pytest tests is not: pytest owns collection and isolated
item execution, does not use test return values as dependencies, may reorder or
parallelize items, and cannot by itself preserve once-per-case/Layer execution,
route gating, or the authoritative Run Record. A promising boundary is to keep
planning/execution authoritative, let a Test build a deterministic declarative
Expectation for each qualified Scenario/case, let the engine evaluate it and
gate the Layer target, and expose each resulting Test evidence item to pytest as
a parameterized report/assertion. This would preserve a pytest-native mental
model without using pytest items as a stateful pipeline. The proposal changes
the approved Test declaration and execution contracts and therefore requires
architecture-level resolution before further Schema correction work.

**Founder model question - suite/test cardinality (2026-08-10):** In the
pytest-native model, determine whether each Layer normally owns one Test Suite
and one parameterized Test, with additional verification coverage arising by
splitting the Test Suite's input Scenario space.

**Assessment:** Input selection and assertions are orthogonal. A Test Suite
defines which qualified cases participate; Scenario/partition declarations
parameterize those cases. Tests define which independent claims are evaluated
over the one shared Layer Observation. One Test may be sufficient when one
cohesive expected-outcome tree expresses the whole contract, but multiple Tests
remain useful when independent pytest outcomes, diagnostics, or reuse are
desired. Multiple Tests must not repeat the Layer transition. Multiple Test
Suites are needed only for genuinely different verification intents or input
spaces, and overlapping canonical cases must still deduplicate to one Layer
attempt.

**Founder model question - necessity of framework TestSuite/Test models
(2026-08-10):** If Test Suites map to pytest modules/classes and Tests map to
parameterized pytest items, determine whether explicit `TestSuite` and `Test`
models remain necessary in the framework.

**Assessment:** The framework still requires stable internal suite/test
declarations for planning, ScenarioRequest qualification, applicability,
deduplication, deterministic identity, structured evidence, downstream gating,
and reporting. Developers may not need to construct those models directly.
Pytest-facing decorators/classes/functions could be compiled into immutable
internal suite/test declarations before planning. Removing the internal models
and relying on ordinary pytest assertions would make pytest item execution the
stateful pipeline, prevent reliable pre-execution planning and result routing,
and weaken canonical evidence. The architectural choice is therefore whether
`TestSuite`/`Test` remain public authoring models or become internal compiled
models behind a pytest-native authoring API.

### RD-038 - WI-0020/WI-0021 Correction-Closure Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0020, WI-0021, WI-0022 through WI-0028, Requirements v1.0, Architecture v3.0 |
| Referenced Section | M7 complete-input, planning, transition, evidence, and Expectation correction closure |
| Author | Orchestrator / Technical Reviewer |
| Date | 2026-08-10 |
| Status | Closed - correction closure complete |
| Comment | RD-036 acceptance authorized the historical closure review before WI-0019 resumption. |

**Assessment:** Close WI-0020 and WI-0021. Their original implementations were
superseded deliberately by the seven independently reviewed correction batches,
and the accepted I1-I7 result now conforms to the current Requirements v1.0 and
Architecture v3.0 contracts assigned to those work items.

**Closure evidence:**

- WI-0022 through WI-0028 are all Completed and accepted.
- I1-I4 cover structural Dimensions/Bindings, entity catalogs, candidate
  selection, entity-owned bases, explicit placement, complete-input
  composition, Scenario Spaces, ScenarioRequests, case deduplication, and route
  planning.
- I5-I7 cover typed product transitions, once-per-case/Layer execution,
  Test-gated admission, authoritative evidence, deterministic reporting,
  declarative Expectations, and consumer migration.
- The focused cumulative initiative command completed with 196 tests passing on
  2026-08-10.
- The authoritative source scan contains no retired `LegacyObservable`,
  `PipelineLayer`, `ObservationQuery`, `TestDisposition`, `ExpectationTest`, or
  `DeclaredTransitionTest` class/import surface.

**Resolution:** No additional rework is required within WI-0020 or WI-0021.
Mark both Closed and unblock WI-0019 for the separately bounded Schema-completion
batch. Product-Layer completion remains governed by WI-0019 and the later M7
work items.

### RD-037 - Entity-Driven Root Cardinality Correction Review

| Field | Value |
|---|---|
| Referenced Artifact | `CompleteApplicationInput`, `ProductInputComposer`, `ApplicationInputBaseFactory`, `ExecutionPlanner`, Schema validation consumer |
| Referenced Section | Post-I7 input-cardinality correction implementation and verification |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-09 |
| Status | Closed - accepted |
| Comment | The Founder accepted the entity-driven input-cardinality batch and authorized the separately bounded APPIR duplicate-preservation batch to resume on 2026-08-10. |

**Implementation evidence:**

- `CompleteApplicationInput` no longer owns a singular `base_id`; entity-level
  base ownership remains in each canonical placement.
- `ApplicationInputBaseFactory` creates a deterministic entity-specific root
  document, and `ProductInputComposer` creates one fresh base for every root
  Entity in the merged Catalog.
- Children are materialized only under their declared parent root. Duplicate
  document names fail explicitly, and all final documents remain immutable and
  saved on the complete input.
- Planner case/source identity no longer assumes an input-level base. Content
  deduplication and composition provenance remain unchanged.
- `SchemaValidationTransition` invokes the production Schema validator for
  every saved document using that document's schema ID. Each diagnostic now
  identifies its source document.
- Duplicate Object ID APPIR behavior is deliberately not implemented here.
  Production `AppIRBuilder` duplicate preservation and the APPIR Layer remain a
  separately reviewed batch.
- Focused verification passed with 31 tests; cumulative initiative verification
  passed with 196 tests. Python compilation and diff hygiene passed.

**Decision:** Accepted. Root Entity declarations now authoritatively determine
product document cardinality. APPIR duplicate-preservation and APPIR Layer work
remain the next separate batch.

### RD-036 - WI-0028 Correction Batch I7 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0028, Test, ExpectationContext, Atomic/Composite Expectations, ExpectationResult, Schema validation consumer |
| Referenced Section | Correction Batch I7 implementation and verification |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-09 |
| Status | Closed - accepted |
| Comment | Revised after the Founder-requested Schema expectation, class-per-file, and Observation-boundary simplifications; submit only Batch I7 before correction closure and WI-0019 resumption. |

**Implementation evidence:**

- Final immutable Tests declare expected result plus at most one root
  Expectation. Transition mismatch records the root as blocked; matching results
  evaluate it once over the existing attempt, Observation, case, and qualified
  ScenarioRequests.
- Abstract Atomic Expectations expose typed assessments rather than callable
  predicates. Composite `ALL`/`ANY` evaluates every unique ordered child,
  promotes any error, and preserves failed alternatives under successful
  `ANY` without top-level failure diagnostics.
- Results retain deterministic identity/type, outcome, stable diagnostics,
  canonical metadata, and complete ordered children. Evaluation exceptions are
  structured errors without raw exception evidence.
- Conflicting same-ID declarations fail planning before generation. Test,
  graph, evidence, Run Record, and report projections retain complete evaluated
  or blocked Expectation identity and context.
- Schema verification is now planned from resolved Orthogonal Sets through
  `ExecutionPlanner` and one production validation transition over each
  canonical complete input. The product Expectation reads the Observation's
  captured diagnostics only; production remains once per case/Layer. Valid
  Scenarios expect no issues, while invalid Scenarios require the established
  `schema_validation_error` code; no additional code metadata or composite
  Expectation is introduced.
- Immutable product documents remain on the exact attempted complete input;
  native Schema issues and canonical diagnostic projections remain on the
  Observation. The redundant Schema-specific evidence copy and non-produced
  Schema artifacts are absent.
- `LayerObservation` stores only result, produced artifacts, and diagnostics.
  `ExpectationContext.observation`, `LayerExecutionEvidence.inputs`, and
  `LayerExecutionEvidence.layer_observations` are derived from their existing
  authoritative attempt references instead of stored again.
- The three public Schema diagnostic, transition, and expectation classes each
  occupy a dedicated module. The former multi-class `testing.py` module remains
  absent.
- Scenario-direct Schema materialization, executable Schema Tests, callable
  Expectations, and every retired runtime import are absent. Real provider enum
  categories now canonicalize correctly in ScenarioRequest identity.
- Initial verification passed with 53 focused I7 tests and 193 cumulative
  tests. Post-review correction verification passed with all 8 focused Schema
  consumer tests and 194 cumulative I1-I7 tests. Observation-boundary
  correction verification passed with 46 focused and 194 cumulative tests;
  Python compilation and diff hygiene passed.
- A full-repository diagnostic stops on four pre-existing collection errors
  outside the initiative: missing migration-intent `ColumnValue`, the excluded
  `scenarios_old` fixture, and obsolete `core.validate_schema` import.

**Requested decision:** Accept WI-0028 and authorize correction closure review
for WI-0020/WI-0021 followed by WI-0019 resumption; or request corrections
limited to Batch I7.

**Founder resolution (2026-08-10):** Accepted. Mark WI-0028 Completed,
perform the WI-0020/WI-0021 correction-closure review using the accepted I1-I7
evidence, and then resume the bounded WI-0019 Schema-completion work.

### RD-035 - WI-0027 Correction Batch I6 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0027, canonical identities, ExecutionRunRecord, RouteOutcome, ExecutionReport, legacy runtime retirement |
| Referenced Section | Correction Batch I6 implementation and verification |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-09 |
| Status | Closed - accepted |
| Comment | Submit only Batch I6 for review before any Batch I7 implementation begins. |

**Implementation evidence:**

- One immutable `ExecutionRunRecord` retains the actual graph and canonical plan
  plus every original ScenarioRequest path, composed-input/deduplication source,
  route, attempt, typed Observation, Test evidence, admitted Observable,
  artifact, diagnostic, missing output, and final outcome.
- Strict finite-JSON SHA-256 services provide canonical identities across the
  planning, execution-evidence, outcome, run, and report hierarchy. The run ID
  derives from platform version, graph identity, and canonical plan identity;
  no timing, UUID, encounter ordinal, memory identity, or `repr` participates.
- Every route obligation has exactly one final accepted-target,
  expected-rejection, expected-no-target, failed-Test, product-error, or
  missing-required-output outcome. Overall success and all statistics are
  deterministic evidence projections.
- Native product artifacts carry an explicit canonical projection, product and
  Test diagnostics are typed/content-addressed, and wall timing is absent from
  canonical evidence.
- Reports keep only the Run Record and deterministic selectors, then project
  whole-run, suite, ScenarioRequest, case, Layer, Test, and Expectation views.
  They do not own a parallel evidence copy.
- `PipelineLayer`, direct Layer execution, runtime category/validity filters,
  Test-emitted Observables, propagation-eligibility state, legacy
  aggregation/deduplication, compatibility exports, and legacy framework tests
  are removed.
- Verification passed: 33 focused I6 tests, 180 cumulative I1-I6 initiative
  tests, Python compile validation, deterministic/removed-symbol scans, and
  diff hygiene.
- The obsolete Schema consumers intentionally remain a WI-0028 migration
  boundary; I6 did not restore a second runtime to keep them executable.

**Requested decision:** Accept WI-0027, mark it Completed, and make WI-0028
Ready; or request corrections within Batch I6. WI-0028 remains blocked until
this review closes.

**Founder resolution (2026-08-09):** Accepted after class-wise review. Mark
WI-0027 Completed and make WI-0028 Ready. Batch I7 implementation remains
unstarted pending the next Founder instruction.

### RD-034 - WI-0026 Correction Batch I5 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0026, TransitionResult, LayerObservation, TransitionAttempt, declarative Test evidence, Observable, TransitionLayer, ExecutionEngine |
| Referenced Section | Correction Batch I5 implementation and verification |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-09 |
| Status | Closed - accepted |
| Comment | Submit only Batch I5 for review before any Batch I6 implementation begins. |

**Implementation evidence:**

- Product transitions return one immutable typed `LayerObservation` containing
  an exact result plus native artifacts, diagnostics, and optional evidence.
  Exceptions become stable `ERROR` Observations without escaping the case.
- One immutable attempt envelope retains case, Layer, predecessor, exact input,
  and the shared Observation. Each routed `(case, Layer)` invokes production
  once and every applicable Test retains that same Observation object.
- Test applicability comes exclusively from Batch I4 `ScenarioRequest`
  provenance. Test Suite/Test uniqueness and non-empty requesting suites fail
  before authoritative execution.
- Test evidence remains independent from product results and has only passed or
  failed outcomes. `ERROR` can never be expected successfully.
- Expected rejection/no-target succeeds terminally without an Observable.
  Target propagation requires a child route and all applicable Tests passing;
  absence of local requests is vacuous only for transit.
- Failure or error blocks only its case. Every immediately broken child route
  receives explicit missing-output evidence while other cases continue.
- The admitted framework `Observable` replaces `CanonicalTarget` and derives
  identity from explicit target content, case, Layer, and predecessor lineage.
  No `repr`, memory identity, or mutable target content participates.
- Direct `TransitionLayer` execution is prohibited. The old Test-emitted type
  is visibly isolated as `LegacyObservable` pending the WI-0027 legacy-runtime
  deletion and is never admitted by planned execution.
- Verification passed: 93 focused I1-I5 tests, 183 cumulative initiative tests,
  Python compile validation, transitional-symbol scan, and diff hygiene.
- The legacy-inclusive diagnostic has 184 passes and the same six expected
  Scenario-direct Schema failures; WI-0027/WI-0028 own retirement and final
  product consumer migration.

**Requested decision:** Accept WI-0026, mark it Completed, and make WI-0027
Ready; or request corrections within Batch I5. WI-0027 remains blocked until
this review closes.

**Founder resolution (2026-08-09):** Accepted after class-wise review. Mark
WI-0026 Completed and proceed only with WI-0027 Correction Batch I6.

### RD-033 - WI-0025 Correction Batch I4 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0025, ScenarioSpace, TestSuite declarations, derived InputSpace, ScenarioRequest, ExecutionPlanner |
| Referenced Section | Correction Batch I4 implementation and verification |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-09 |
| Status | Closed - accepted |
| Comment | Submit only Batch I4 for review before any Batch I5 implementation begins. |

**Implementation evidence:**

- Each resolved Orthogonal Set generates one immutable finalized Scenario Space
  per plan; reusable sets are cached plan-locally and provider filtering is not
  repeated by Scenario Space.
- Test Suites declare Orthogonal Sets instead of Input Spaces. Multiple sets
  require exactly one approved Cartesian or pairwise composition strategy and
  form one derived Input Space with no base ownership.
- Merged Entity Catalogs validate before composition. Normalized target
  addresses remain exact and case-sensitive; exact/prefix overlaps and one
  Entity resolving to multiple targets fail.
- Every `ScenarioRequest` retains qualified Layer/Suite identity, Orthogonal Set,
  Scenario Space, and the exact original Scenario object and identity.
- Complete product inputs deduplicate globally by canonical document content.
  Every requesting suite/source path and complete ancestor route remains
  attached to the canonical case.
- Final input documents remain available in `ExecutionCase.complete_input`.
  Each source also retains its `composed_input`, preserving the exact documents,
  base/placement provenance, and composition identity that existed before
  content deduplication.
- Verification passed: 79 focused I1-I4 tests, 175 cumulative initiative tests,
  Python compile validation, removed-contract scan, and diff hygiene.
- The legacy-inclusive diagnostic has 176 passes and six expected failures in
  the obsolete Scenario-direct Schema materializer. WI-0026/WI-0027 own its
  planned Layer migration and retirement; I4 adds no inferred compatibility
  path.

**Requested decision:** Accept WI-0025, mark it Completed, and make WI-0026
Ready; or request corrections within Batch I4. WI-0026 remains blocked until
this review closes.

**Founder resolution (2026-08-09):** Accepted after class-wise review. Mark
WI-0025 Completed and proceed only with WI-0026 Correction Batch I5.

### RD-032 - WI-0024 Correction Batch I3 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0024, product input models, root/candidate factories, composition registry and composer |
| Referenced Section | Correction Batch I3 implementation and verification |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-09 |
| Status | Closed - accepted |
| Comment | Submit only Batch I3 for review before any Batch I4 implementation begins. |

**Implementation evidence:**

- Entity declarations select both root and child bases; factories apply only
  the configured identity and return fresh product-shaped data.
- Root location is supplied by an explicit base document/path anchor. Child
  locations come from registry-owned owner targets, owner-relative paths, and
  cardinalities; schemas are evidence, not placement inference inputs.
- The composer receives the Entity Catalog explicitly, groups assignments by
  configured Entity ID, and materializes catalog entries parent-first.
- Target ownership, scalar placement conflicts, and exact/prefix assignment
  path conflicts are rejected before a complete input is emitted.
- Multi-member omission removes baseline data, explicit `null` remains, and
  undeclared keys fail. Invalid, removed, or duplicate resulting IDs/names are
  retained for production validation rather than prevalidated by composition.
- Placement evidence is anchored by configured Entity/parent identity and the
  final document/path, so it remains complete when product identity fields are
  invalid or absent.
- Canonical document serialization provides deterministic content identity;
  canonical structured placement evidence provides deterministic composition
  identity without `repr` fallback.
- Verification passed: 70 focused I1-I3 tests, 168 cumulative initiative tests,
  Python compile validation, and diff hygiene.
- A separate legacy-inclusive diagnostic produced 168 passes and seven expected
  failures in `tests/schema`: that old Scenario-direct materializer constructs
  `ProductInputComposer` without an Entity Catalog. No fallback was added,
  because reconstructing entity metadata from a Scenario would violate the
  approved explicit-catalog contract. WI-0025 through WI-0027 own migration to
  planned complete inputs and retirement of this parallel runtime.

**Requested decision:** Accept WI-0024, mark it Completed, and make WI-0025
Ready; or request corrections within Batch I3. WI-0025 remains blocked until
this review closes.

**Founder resolution (2026-08-09):** Accepted. The canonical input documents
remain retained in `CompleteApplicationInput` for reference. Mark WI-0024
Completed and proceed only with WI-0025 Correction Batch I4.

### RD-031 - WI-0023 Correction Batch I2 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0023, candidate generator, Representative Value normalizer, list Combination contracts |
| Referenced Section | Correction Batch I2 implementation and verification |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-09 |
| Status | Closed - accepted |
| Comment | Submit only Batch I2 for review before any Batch I3 implementation begins. |

**Implementation evidence:**

- The candidate pipeline is provider filtering, deterministic normalization,
  shape/Combination processing, then exact Member-value filtering.
- Scalar and object values pass atomically after shape validation. Multi-member
  values are complete atomic objects; omitted declared keys and explicit
  `null` remain distinct, present Member shapes are validated, and undeclared
  keys fail configuration.
- `CompleteListCombination` validates complete list values and passes the
  normalized Values unchanged.
- `SubsetCombination` supports all non-empty cardinalities when unbounded,
  bounded `nC1..nCk`, optional `nCn`, and optional `nC0`, with canonical source,
  category, and validity evidence and no duplicate full-set candidate.
- Bindings accept only the two approved list Combination implementations.
  `BoundedCombination`, `ExhaustiveCombination`, generic custom strategies,
  source wrappers, provider fallback, and cross-Member composition are absent.
- Representative Value normalization accepts canonical JSON data only and no
  longer derives identities through `repr` fallback.
- Verification passed: 33 focused I1-I2 tests, 160 cumulative initiative tests,
  Python compile validation, removed-contract scan, and diff hygiene.

**Requested decision:** Accept WI-0023, mark it Completed, and make WI-0024
Ready; or request corrections within Batch I2. WI-0024 remains blocked until
this review closes.

**Founder resolution (2026-08-09):** Accepted. Mark WI-0023 Completed and
proceed only with WI-0024 Correction Batch I3.

### RD-030 - WI-0022 Correction Batch I1 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | WI-0022, structural Dimension/Binding contracts, Entity Catalog, Orthogonal Set resolver |
| Referenced Section | Correction Batch I1 implementation and verification |
| Author | Implementation Engineer / Orchestrator |
| Date | 2026-08-09 |
| Status | Closed - accepted |
| Comment | Submit only Batch I1 for review before any Batch I2 implementation begins. |

**Implementation evidence:**

- Dimension requires at least one immutable structural Member and one mandatory
  shared composition target.
- Dimension Binding owns `entity_id`, one explicit provider, optional
  single-list Combination, category/validity selection, and exact Member-value
  filters with construction-time invariants.
- `EntityReference`, provider/source wrappers, Orthogonal Set provider fallback,
  and Member-composition contracts are absent from active framework and proof
  code.
- Immutable Entity Declarations own stable ID, unique name, optional parent ID,
  and entity-level base ID. Entity Catalogs validate local uniqueness, parent
  closure, cycles, deterministic parent-first order, identical inherited reuse,
  conflicts, and Binding entity closure.
- Existing generator and product-proof consumers received only the structural
  adaptations necessary to consume the new declarations. I2 shape/list
  candidate behavior and later base/composer/planner/runtime redesigns were not
  implemented.
- Verification passed: 29 focused I1 tests, 149 cumulative initiative tests,
  Python compile validation, active-symbol removal scan, and diff hygiene.

**Requested decision:** Accept WI-0022, mark it Completed, and make WI-0023
Ready; or request corrections within Batch I1. WI-0023 remains blocked until
this review closes.

**Founder resolution (2026-08-09):** Accepted. Mark WI-0022 Completed and
proceed only with WI-0023 Correction Batch I2.

### RD-029 - Consolidated Artifact and Batched Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | `requirements.md` v1.0, `architecture.md` v3.0, `architecture-evolution-m7-input-planning.md` v2.0, `milestone-plan.md` v2.8, WI-0019 through WI-0028 |
| Referenced Section | Consolidation of RD-027/RD-028 and sequential correction implementation |
| Author | Requirements Analyst / Software Architect / Project Planner / Orchestrator |
| Date | 2026-08-09 |
| Status | Closed - approved |
| Comment | Convert the approved conceptual decisions into coherent governed artifacts and execute their implementation in reviewable batches rather than one shot. |

**Completed consolidation:**

- Requirements v1.0 replaces conflicting v0.9 contracts with the approved
  structural, generation, entity-base, planning, transition, evidence,
  reporting, and Expectation requirements.
- Architecture v3.0 defines one authoritative model from provider-filtered
  Scenario Spaces through canonical cases, typed product execution, pure
  Expectations, Observables, and deterministic Run Records/reports.
- Architecture Evolution v2.0 records why WI-0020/WI-0021 require correction
  and why the correction must be staged.
- Milestone Plan v2.8 introduces seven sequential correction batches with a
  mandatory verification and Founder review gate after each.
- WI-0020/WI-0021 remain open historical Work Items. WI-0019 remains blocked.
  WI-0022 through WI-0028 implement the corrections in dependency order.

**Implementation batches:**

1. WI-0022 - structural Dimensions, Bindings, and Entity Catalogs.
2. WI-0023 - provider candidate generation and list Combination.
3. WI-0024 - entity-owned bases and product composition.
4. WI-0025 - Scenario Spaces, ScenarioRequests, suite Input Space, cases/routes.
5. WI-0026 - typed transitions, Tests, Observables, and propagation.
6. WI-0027 - authoritative evidence, identities, reports, and legacy retirement.
7. WI-0028 - declarative Expectations and consumer migration.

Each batch stops after focused and cumulative verification. The next batch does
not begin until the Founder accepts the current batch.

**Requested decision:** Approve the consolidated artifacts and seven-batch
implementation plan, then return to M7 Milestone Execution with WI-0022 Ready;
or request consistency revisions.

**Founder resolution (2026-08-09):** Approved. Requirements v1.0, Architecture
v3.0, Architecture Evolution v2.0, Milestone Plan v2.8, and the seven sequential
implementation batches are accepted. Return to M7 Milestone Execution and begin
only WI-0022.

### RD-028 - Expectation Model Review

| Field | Value |
|---|---|
| Referenced Artifact | `test_framework/execution/expectations.py`, Test contracts, typed Layer Observations, Test evidence, and Execution Reports |
| Referenced Section | Atomic/Composite Expectations, evaluation context, structured results, diagnostics, identity, and Test integration |
| Author | Orchestrator / Founder |
| Date | 2026-08-09 |
| Status | Closed - approved |
| Comment | Review the Expectation model after RD-027 Batches 1 through 6 are frozen and before implementing their corrections. |

**Assessment:** Callable predicates and the legacy Test-emits-Observable adapter
cannot provide typed evaluation, canonical identity, deterministic diagnostics,
or coherent integration with the approved planned-execution model. Expectations
must be declarative, immutable, typed, pure, and retained as structured Test
evidence.

**Founder-approved resolution:**

- A Test is an immutable declaration of ID, expected `TARGET`, `REJECTION`, or
  `NO_TARGET` result, and zero or one root Expectation. Multiple conditions use
  an explicit Composite Expectation.
- Expectations evaluate an immutable typed context containing the Layer
  attempt, typed Observation, execution case, applicable `ScenarioRequest`
  values, and qualified Test Suite/Test identity.
- `AtomicExpectation` is an abstract reusable contract. Concrete product
  Expectations live beside their product Layer adapters; arbitrary callable
  predicates and lambdas are not authoritative configuration.
- Expectations are pure and side-effect-free. They inspect captured evidence
  and never invoke or repeat production code.
- Composite Expectations support `ALL` and `ANY`, require a non-empty ordered
  set of uniquely identified children, and evaluate every child without short
  circuiting. Additional operators remain deferred.
- Expectation outcomes are `PASSED`, `FAILED`, or `ERROR`. Any child `ERROR`
  makes its Composite result `ERROR`, so an evaluator defect cannot be hidden
  by a passing alternative.
- The framework validates expected versus actual product result before
  evaluating the root Expectation. A mismatch fails the Test and explicitly
  records that Expectation evaluation was blocked; a matching kind with no root
  Expectation is a result-kind-only Test.
- `ExpectationResult` retains deterministic identity/type, outcome, stable
  diagnostics, canonical evidence metadata, and ordered child results.
- Failed alternatives inside a successful `ANY` remain visible as child
  evidence but are not promoted as top-level failure diagnostics.
- Diagnostics use stable codes and deterministic messages/metadata. Evaluation
  exceptions become structured `ERROR` diagnostics; raw exception objects and
  noncanonical values are excluded.
- Expectation identity derives from type, ID, canonical configuration, and
  child identities. Reusing an ID with a conflicting declaration in one plan
  is a configuration error.
- Test Suites compose reusable immutable Expectations by referencing them from
  Tests. There is no hidden suite-level execution or bespoke executable Test
  class.
- A Test passes only when its transition kind matches and its root Expectation,
  when present, passes. Expectation failure/error participates in per-case
  propagation gating.
- The legacy `ExpectationTest`, executable `Test.execute()`,
  `TestExecutionContext.emit()`, and Test-generated Observables are retired.
- Reports retain the complete Expectation tree and project it deterministically
  by Expectation, Test, suite, Scenario, case, or Layer.

**Decision:** Approved by Founder on 2026-08-09.

**Resolution:** The conceptual review is complete. Consolidate RD-027 Batches 1
through 6 and RD-028 into the governed Requirements, Architecture, Milestone
Plan, and Work Items; submit the revised artifacts for consistency approval
before implementation.

### RD-027 - WI-0020/WI-0021 Identity and Placement Correction Review

| Field | Value |
|---|---|
| Referenced Artifact | `work-items/WI-0020.md`, `work-items/WI-0021.md`, `tests/framework/input/`, ZotCode Orthogonal Set declarations, and framework planning identity contracts |
| Referenced Section | Owning-Object bindings, composition targets, generated entity identities, stable anchors, and execution planning |
| Author | Implementation Engineer |
| Date | 2026-08-07 |
| Status | Current-change review complete after Batch 6 - Expectation review pending |
| Comment | The original resubmission is being reviewed class-by-class; accepted corrections are frozen below and will be implemented after the remaining checkpoints. |

ZotCode Orthogonal Set declarations now bind every Object and child-entity
Dimension to the deterministic base Object ID. Dimension Members carry an
explicit product composition target, allowing shared schemas such as ID and
name to resolve Object versus Property placement without following schema
references or placing an entity-kind token in the binding.

The Base Factory and candidate identity factory generate deterministic UUIDv5
entity IDs. Generated names include owning Object context, entity kind, and
ordinal. Composition evidence separately retains the stable internal anchor,
owning Object ID, and materialized entity ID/name. Consequently, a dedicated
ID Scenario may replace the materialized ID while the anchor remains stable.
Scenario binding identities and planning target addresses include the explicit
composition target so equal member names on Object and Property cannot collide.

**Verification:**
`python -m pytest test_framework/tests tests/framework/tests tests/schema -q -p no:cacheprovider`
completed with 151 passing tests. `python -m compileall -q test_framework
tests/framework` completed successfully. `git diff --check` reported no
whitespace errors; only repository line-ending notices were emitted.

**Requested decision:** Accept the corrected WI-0020 and WI-0021, then resume
WI-0019 as the next work item.

#### Interactive Review Decisions - Frozen Checkpoints

The following Founder decisions supersede conflicting details in the original
RD-027 submission. They are recorded now so subsequent checkpoints do not need
to revisit them.

**Checkpoint 1 - Dimension and Binding ownership**

- `Dimension` owns `id`, ordered Members, and one mandatory
  `composition_target` shared by every Member.
- `DimensionMember` is structural: schema identity/path and scalar, object, or
  list value shape. It does not own a provider or composition strategy.
- Provider and strategy policies resolve from `DimensionBinding` with
  Orthogonal Set defaults where declared.
- `DimensionBinding` owns category, validity, and exact member-value filters.
  It does not own Representative Values or Representative Value ID filters.
- Scenario identity includes the exact configured entity reference and the
  Dimension identity; the Dimension carries the composition target.
- `composition_key` is removed. `composition_target` is the only term.

**Checkpoint 2 - Candidate construction hierarchy**

- `DimensionValueSource` means one provider returns complete representative
  Dimension values. Coupled `default`/`type`/`typeAttributes` uses this mode and
  bypasses list combination and composition between Members.
- `MemberValueSource` means each Member has a value source; list-valued Members
  may apply a Combination Strategy, after which a Member Composition Strategy
  combines Member spaces into Dimension values.
- Providers apply category and validity selection. Post-provider candidate
  selection applies only exact member-value filters.
- Scalar, object, and provider-supplied complete-list values pass through
  unchanged; no `DirectMemberComposition` class is required.
- Remove `ExplicitMemberComposition` until a demonstrated use case requires it.
- A bounded list Combination Strategy emits `nC1` through `nCk` and optionally
  `nCn`. An Exhaustive Combination Strategy emits the full configured list
  combination space. Cardinality belongs only to list-value combination.
- Strategy levels are: Combination within one list-valued Member; Member
  Composition between Members; Dimension Composition between Dimensions in an
  Orthogonal Set; and Orthogonal Set Composition between sets in an Input
  Space. Initial latter strategies remain Cartesian and explicit pairwise as
  applicable.

**Checkpoint 3 - Product entities, bases, and placement**

- IDs, names, parent relationships, and stable entity reference keys are
  declared in Orthogonal Set configuration. No UUID, timestamp, identity stamp,
  or materialized ID is generated by a factory.
- Bindings refer to a declared entity reference. The reference identifies the
  exact candidate and resolves its configured materialized `id`, `name`, and
  parent reference.
- Composition groups assignments by entity reference, not materialized ID.
  Distinct references with duplicate materialized IDs remain distinct entities
  so production APPIR validation can report the duplicate.
- `Dimension.composition_target` resolves through the product registry to the
  owner, physical path, cardinality, and entity schema. Schema traversal is not
  used to infer placement.
- The candidate factory always supplies a minimally valid product entity and
  then Scenario values overwrite it. A complete Dimension value may remove an
  omitted optional baseline member.
- The base factory uses the configured root entity identity and returns a fresh
  complete production-shaped input. It does not validate product ID uniqueness.
- Cross-set planning retains original Scenarios; no synthetic Scenario is
  created. Entity references, rather than a Candidate Group abstraction,
  determine whether assignments describe the same or different entities.

**Checkpoint 4 - Scenario Spaces and suite-driven planning**

- Every Test Suite declares its Input Spaces. Planning accumulates and
  normalizes all selected suites at the top level; there is no leaf Test Suite
  concept.
- Every planned case is annotated with the Test Suites that requested it.
  Input selection executes once during planning and is not reapplied at every
  suite. Required transit Layers still perform their production transitions.
- `ScenarioSpace` is the reusable specialization layer between Orthogonal Set
  and Input Space. It references an Orthogonal Set and produces effective
  bindings for a particular selection without duplicating the set.
- Category and validity filters remain fields of effective
  `DimensionBinding`; providers receive and apply them. Scenario Space does not
  independently evaluate category or validity.
- Exact member-value selection remains binding selection applied after provider
  output. Exact Scenario identity selection is removed; Scenario identity is
  retained only for determinism, provenance, deduplication, and diagnostics.
- An Input Space names one base and one or more Scenario Spaces. Multiple spaces
  require an explicit Cartesian, pairwise, or future Scenario Space composition
  strategy.
- Effective normalized targets use entity reference, Dimension composition
  target, and Member path. Any intersection between Scenario Spaces combined
  in one Input Space is an assertion failure; no overlap-resolution strategy is
  implemented until a real case requires one.

**Checkpoint 5 - Transition results, evidence, and propagation**

- Production transition result and Test outcome are independent. `TARGET`,
  `REJECTION`, `NO_TARGET`, and `ERROR` describe what product code did;
  Expectations determine passed or failed Test evidence and never rewrite the
  production result.
- `NO_TARGET` is a successful product transition with no applicable downstream
  artifact; it is not the generic result for invalid input. Invalid input is
  commonly an expected `REJECTION` at the responsible Layer.
- Remove Observation Query contracts and query-driven skipped evidence.
  Scenario Space input selection and planned suite annotations determine every
  case a suite evaluates.
- Remove `TestDisposition`. Evidence retains expected and actual transition,
  pass/fail outcome, Expectation results, diagnostics, and artifacts.
- Propagation is evaluated independently for each `(execution_case_id,
  layer_id)`: a planned downstream route continues only when product code
  produced a target and every applicable Test for that case at that Layer
  passed. With no applicable local Tests, the all-passed condition is vacuously
  true for transit cases.
- A failed Test blocks only that execution case at that Layer. Other execution
  cases continue. All downstream obligations sharing the same failed case are
  reported unsatisfied because they share its rejected product output.
- Expected rejection and expected no-target are successful terminal outcomes.
  Product exceptions are `ERROR`, produce failure evidence, and terminate only
  the affected execution case.

#### Resumed Batch Review - Frozen Decisions

These decisions supersede conflicting Checkpoint 1 through 3 details above.

**Batch 1 - Structural declarations and binding ownership (approved)**

- `DimensionMember` remains structural: schema identity/path and scalar,
  object, or list shape. `Dimension` requires at least one Member and owns one
  mandatory shared `composition_target`.
- Remove `DimensionMemberBinding`, `DimensionValueSource`,
  `MemberValueSourceEntry`, and `MemberValueSource`.
- `DimensionBinding` owns `entity_id`, one explicit provider, an optional list
  Combination Strategy, category/validity filters, and exact member-value
  filters.
- A single scalar/object Member requires a provider and forbids Combination.
  A single list Member requires both a provider and a Combination Strategy.
- A multi-member Dimension requires one provider returning complete curated
  object values and forbids Combination, including when a curated record
  contains a list Member. No composition occurs between its Members.
- Remove Orthogonal Set provider fallback. Every Binding provider and required
  strategy is explicit.
- An Orthogonal Set owns an entity collection. Each entity declares its actual
  stable `id`, unique `name`, and optional `parent` entity ID. Bindings retain
  only `entity_id`; there is no separate configuration key or materialized
  ID/name model.
- Effective entity catalogs require unique IDs/names, existing parents,
  acyclic parent relationships, and identical declarations when an entity ID
  is shared through inheritance or combined Scenario Spaces. ID/name Tests
  overwrite the composed JSON field, not the configured entity declaration.

**Batch 2 - Candidate generation and list Combination (approved)**

- Providers apply category and validity filters. Representative Values are
  normalized before shape/Combination handling. Exact member-value filters
  apply afterward.
- Single scalar/object candidates pass through after shape validation. A
  multi-member candidate is one complete curated object and passes through
  atomically. Cartesian behavior exists between Dimension candidate spaces in
  the Orthogonal Set Scenario Generator, not between Members.
- `CompleteListCombination` accepts curated provider values whose data is
  already a complete list, validates list shape, and passes identity,
  categories, validity, and provenance through unchanged.
- `SubsetCombination` is the only item-combination algorithm. Its
  `maximum_cardinality=None` mode generates every non-empty cardinality;
  `include_full_set` adds only `nCn` to a bounded selection; and
  `include_empty` adds `nC0`. It replaces separate bounded and exhaustive
  implementations and never emits duplicate full-set candidates.
- Multi-member curated records may omit declared keys, including all keys, so
  optional absence and deliberately invalid inputs remain expressible. An
  omitted key is removed/not materialized from the candidate baseline; an
  explicit `null` remains materialized. Undeclared keys are configuration
  errors. An exact filter on an omitted Member does not match.

**Batch 3 - Entity catalog, Base Factory, and Product Composer (approved)**

- `EntityDeclaration` contains the actual stable `id`, a unique `name`, and an
  optional `parent_id`. There is no separate entity key and no nested
  `EntityReference` object.
- Each Orthogonal Set owns an entity catalog. Resolution and combined Scenario
  Space planning merge catalogs: identical declarations are tolerated, while
  duplicate IDs or names, conflicting declarations, missing parents, parent
  cycles, and bindings to undeclared entities are configuration errors.
- `DimensionBinding` retains only `entity_id`, and Scenario identity uses that
  ID. The Execution Planner passes the merged entity catalog explicitly to the
  Product Input Composer; the composer does not recover entity metadata from
  Scenarios.
- The Base Factory receives the selected base ID and root declaration and
  returns a fresh complete production-shaped base with an explicit root
  document/path anchor. Root placement is not hard-coded in the composer.
- Composition-descriptor paths are relative to their declared owner. The Base
  Factory locates the root; the Entity Composition Registry declares child
  ownership, placement, schema, and cardinality.
- The Candidate Factory remains a separate product-owned responsibility. It
  creates minimally valid child candidates using configured IDs and names and
  never generates identities.
- Product composition groups assignments by configured entity ID and processes
  entities deterministically, parent before child. It rejects conflicting
  composition targets, overlapping write paths, and invalid ownership while
  leaving product semantic validation to Schema and APPIR production code.
- Multi-member composition preserves the Batch 2 rules: omitted declared
  members remove baseline values, explicit `null` remains materialized, and
  undeclared members are configuration errors.
- Scenarios may overwrite or remove a composed entity `id` or `name`, including
  creating duplicates for negative tests. The catalog identity remains stable
  and distinct from the resulting JSON value; composition does not validate
  product identity uniqueness.
- Placement evidence records configured entity ID, parent ID, final
  document/path, Scenario identities, and representative source IDs. It does
  not require a valid resulting `id` or `name`, and its ordering is canonical.
- Tests that declare duplicate catalog IDs are invalid. Duplicate-output tests
  overwrite one composed entity ID through a Scenario instead.

**Batch 4 - Scenario Spaces and suite-driven planning (approved)**

**Founder observations (2026-08-09):**

1. Category and validity filtering occurs at the Value Provider boundary; a
   Scenario Space already contains only the filtered Scenarios.
2. A base belongs to an entity rather than an Input Space.
3. Multiple Input Spaces are not currently required. Each Orthogonal Set
   produces one Scenario Space; the Orthogonal Sets declared by one Test Suite
   produce multiple Scenario Spaces that combine into that suite's one Input
   Space.
4. The planning model must identify where the Test Suite-to-Scenario
   annotation is retained.

**Orchestrator assessment:** The observations are consistent with the frozen
responsibility boundaries and simplify the planning model. They remove
Scenario-Space binding filters and declarative Input Spaces from Test Suites,
move base selection into `EntityDeclaration`, and make Input Space a derived
planning artifact. The current implementation annotates only the resulting
Execution Case and Route Obligation; it does not retain the direct Test
Suite-to-Scenario provenance edge. Batch 4 therefore requires an explicit
plan-level Scenario selection annotation while keeping the reusable Scenario
itself independent of Test Suite consumers.

**Founder-approved resolution (2026-08-09):**

- Category and validity filtering occurs at the Binding's Value Provider
  boundary. Exact member-value filtering follows provider output. Each resolved
  Orthogonal Set produces one Scenario Space containing only finalized,
  already-filtered Scenarios; Scenario Space owns no binding-filter model.
- Every `EntityDeclaration` owns its base reference. A root entity's base
  selects the complete application base and a child entity's base selects its
  minimally valid candidate prototype. Input Space owns no base.
- Each Test Suite declares one or more Orthogonal Sets and, when more than one
  is declared, an explicit Cartesian or pairwise Scenario-Space composition
  strategy. The resolved Orthogonal Sets produce Scenario Spaces that combine
  into exactly one derived Input Space for that Test Suite. Multiple Input
  Spaces are deferred until a demonstrated use case exists.
- The Execution Plan retains an explicit `ScenarioRequest` provenance edge
  from qualified Test Suite identity `(layer_id, suite_id)` through Orthogonal
  Set and Scenario Space to the original Scenario identity and value. Scenario
  remains immutable and independent of its Test Suite consumers.
- Distinct effective Orthogonal Sets generate their Scenario Spaces once per
  plan. Reused Scenarios receive multiple request edges rather than being
  regenerated or copied.
- Selected entity catalogs merge before composition. Exact, case-sensitive
  `(entity_id, composition_target, relative_member_path)` addresses must be
  disjoint, and one entity ID cannot resolve to multiple composition targets.
- The planner derives each suite's Input Space, composes complete product
  inputs, and globally deduplicates them by canonical content identity. Entity
  base references and all Scenario/Test Suite paths remain provenance and do
  not force duplicate execution.
- Within one execution run, one canonical complete product input creates one
  Execution Case. Each required Layer executes its production transition once
  for that case, regardless of how many Orthogonal Sets, Scenarios, or Test
  Suites requested it. Every applicable Test evaluates the shared transition
  result once. Execution at different Layers remains distinct by definition.
- Route obligations aggregate every requesting suite for each `(case, target
  Layer)` and retain complete ancestor transit routes. Ordering of Scenarios,
  requests, cases, sources, and routes is canonical.
- Persistent caching, multiple Input Spaces, budgets, and sampling remain
  deferred.

**Batch 5 - Product transitions, Test evidence, and propagation (approved)**

- Each concrete product Layer invokes the real production API and returns one
  immutable typed Layer Observation. The Layer adapter does not recreate
  production behavior.
- Product results are `TARGET`, `REJECTION`, `NO_TARGET`, or `ERROR`.
  `TARGET` carries one downstream artifact; the other results carry no target.
- An immutable execution-attempt envelope links the typed Observation to the
  execution case, Layer, predecessor identity, input evidence, diagnostics,
  artifacts, and timing.
- Within one execution run, each `(canonical execution case, Layer)` executes
  its production transition exactly once. Every applicable Test Suite and Test
  evaluates that shared typed Observation; Tests never initiate or repeat the
  Layer's production transition.
- Applicable Test Suites come only from the Batch 4 `ScenarioRequest`
  provenance. Suite IDs are unique within a Layer, Test IDs are unique within a
  suite, and a requesting Test Suite contains at least one Test.
- Test evidence is independent of the product Observation and records expected
  result, actual result, pass/fail outcome, diagnostics, and Expectation
  results. There is no skipped outcome, Observation Query, Test disposition,
  or Test-owned propagation flag.
- Tests may expect `TARGET`, `REJECTION`, or `NO_TARGET`. `ERROR` is never an
  expected successful result and always contributes failure evidence.
- A downstream Observable is created only when a child route requires it,
  production returned `TARGET`, and every applicable Test passed. No applicable
  Tests is a vacuous pass only for a transit case with no local requesting
  suite.
- A failed Test or `ERROR` blocks only its execution case at that Layer. Other
  cases continue, and each immediate downstream obligation requiring the
  missing target is retained as explicit failure evidence.
- Expected rejection and expected no-target are successful terminal evidence.
  If another Test Suite requires the same canonical case downstream, that
  route remains unsatisfied because no target exists.
- The admitted downstream artifact is the framework `Observable`. The legacy
  outcome-bearing Observable and the transitional `CanonicalTarget` do not
  remain as competing concepts.
- Observable identity is deterministic and includes explicit target content
  identity, execution case, Layer, and predecessor lineage. It never depends
  on `repr`, memory identity, or mutable target state. Initial output
  cardinality is zero-or-one; one-to-many output is deferred.
- Unexpected exceptions are captured as `ERROR` with stable type/message
  diagnostics, terminate only the affected case, and count as failures even at
  transit Layers.
- Planned execution is the single authoritative runtime path. The legacy
  Scenario-direct execution path is retired after valid expectation, evidence,
  and reporting capabilities are migrated. Expectation internals remain for
  the later dedicated review.

**Batch 6 - Execution evidence, identities, and reporting (approved)**

- `ExecutionRunRecord` is the single authoritative execution-evidence source;
  reports are immutable projections and never competing evidence stores.
- The run record retains execution graph/configuration identity, entity
  catalogs and bases, Orthogonal Sets, generated Scenario Spaces, original
  Scenarios, `ScenarioRequest` edges, derived Input Spaces, canonical cases and
  all deduplicated sources, route obligations and outcomes, Layer attempts,
  typed Observations, Test evidence, admitted Observables, diagnostics,
  artifacts, missing outputs, and statistics.
- Planned execution never discards the original Scenarios or their requesting
  provenance paths.
- Run, case, request, attempt, Observation, Test-evidence, artifact, and route
  identities are deterministic and content-addressed. They never use
  timestamps, UUIDs, encounter-order ordinals, `repr`, memory identity, or
  mutable state.
- Deterministic run identity derives from platform version, execution-graph
  identity, and canonical plan identity. Equivalent configuration and inputs
  produce equivalent evidence identities.
- Authoritative evidence contains immutable snapshots or explicitly immutable
  domain values. Native artifacts and diagnostics remain typed but require
  stable canonical projections and content identities.
- Failure evidence traces through Layer, execution case, requesting Test
  Suite, Scenario, Assignment, Representative Value, and source ID.
- Every route obligation has an explicit final outcome: accepted target,
  successful expected rejection, successful expected no-target, failed Test,
  product error, or missing required output.
- Overall success requires every route obligation to resolve successfully, all
  applicable Tests to pass, no product `ERROR`, and no missing required output.
- Deterministic statistics count generated Scenarios, requests, composed
  inputs, deduplicated cases, Layer attempts, passed/failed Tests, Observables,
  and missing outputs. Legacy skipped/filter/discard accounting is removed.
- Wall-clock timing is excluded from canonical verification evidence and
  deterministic reports. Optional operational timing is separate,
  non-authoritative telemetry.
- `ExecutionReport` provides deterministic whole-run, Test Suite, Scenario,
  case, and Layer projections without changing or omitting underlying evidence.
- Case deduplication remains visible: one canonical case records every
  ScenarioRequest and composition path that produced it, and reports distinguish
  unique executions from requesting source paths.
- Missing-output evidence is recorded at the first broken immediate route edge
  with its responsible attempt/Observation and affected requesting suites.
  Descendant impact remains traceable through route obligations without
  inventing transition attempts.
- The legacy `PipelineLayer`, Scenario-direct engine path, outcome-bearing
  Observable, category/validity runtime filters, Test-emitted Observables,
  propagation flags, and Observable deduplicator are retired after valid
  Expectation and reporting capabilities migrate.
- Persistent storage, cross-run caching, and operational telemetry remain
  deferred.

**Review pause:** Batch 1 through Batch 6 are frozen and persisted. No
associated implementation changes have been applied during this resumed
review. The current-change review is complete; proceed next to the separate
Expectation-model review before implementing the frozen corrections.

**Pending checkpoints:** Expectation-model review; implementation and
verification of all frozen corrections.

### RD-026 - WI-0021 Leaf Planning and Test Transition Review

| Field | Value |
|---|---|
| Referenced Artifact | `work-items/WI-0021.md`, `test_framework/planning/`, candidate strategy modules, and planned-transition execution modules |
| Referenced Section | Refined candidate hierarchy, Input Spaces, Execution Planner, routes, and typed Test transitions |
| Author | Implementation Engineer |
| Date | 2026-08-07 |
| Status | Changes addressed - superseded by RD-027 resubmission |
| Comment | WI-0021 implements the approved Requirements v0.7 and Architecture v2.3 planning and execution contracts. |

**Evidence:** Dimension Bindings now distinguish exact member values such as
`"string"` from `ValueCategory` filters. Dimension Members support scalar,
object, and list values; `nCk` is a replaceable list composition strategy;
Dimension and Orthogonal Set construction retain separate strategy boundaries;
and one Input Space may explicitly combine disjoint Orthogonal Sets by Cartesian
or pairwise coverage. Cross-set assignments are composed into one entity
candidate, including one Property when multiple disjoint Property sets
participate.

Leaf planning creates complete immutable inputs through WI-0020, unions and
deduplicates equivalent cases, and records exact ancestor routes. Planned
execution invokes each case/Layer transition once, retains typed attempts and
canonical targets separately from Test evidence, applies non-destructive
Observation Queries, derives Test outcomes and continue/terminal disposition
from target/rejection/no-target expectations, and reports missing downstream
targets by execution-case identity.

**Verification:**
`python -m pytest test_framework/tests tests/framework/tests tests/schema -q -p no:cacheprovider`
completed with 149 passing tests. Compile verification completed successfully,
and `git diff --check` found no whitespace errors. The repository-wide pytest
command encounters unrelated pre-existing collection failures for missing
`ColumnValue`, `core.validate_schema`, and the protocol-excluded
`tests/scenarios_old` tree; no out-of-scope changes were made for those errors.

**Requested decision:** Accept WI-0021 and resume WI-0019, or request changes.

**Founder review (2026-08-07):** Revise before acceptance. ZotCode shall use
the owning Object ID as `DimensionBinding.entity`; every materialized entity
shall have its own stable unique ID and name derived from that context; and
scenario placement shall resolve from an explicit member schema/composition
target registry rather than an entity-kind token stored in the binding.

**Resolution:** WI-0020 and WI-0021 were aligned to the owning-Object binding,
explicit composition-target, stable-anchor, and generated entity-identity
model. See RD-027 for verification and the combined resubmission.

### RD-025 - Candidate Construction and Multi-Set Input Space Refinement

| Field | Value |
|---|---|
| Referenced Artifact | `architecture-evolution-m7-input-planning.md` v1.1, `requirements.md` v0.7, and `architecture.md` v2.3 |
| Referenced Section | Candidate hierarchy, binding filters, and Test Suite Input Spaces |
| Author | Software Architect / Founder |
| Date | 2026-08-07 |
| Status | Closed |
| Comment | Revisit the frozen planning model to make every provider and combination algorithm replaceable, preserve the Dimension Member -> Dimension -> Orthogonal Set hierarchy, and allow deliberate combination of multiple Orthogonal Sets. |

**Assessment:** Value production and combination are separate responsibilities.
Dimension Members accept scalar, object, or list data; member collection,
Dimension, Orthogonal Set, and cross-set composition use explicit strategies.
Multiple Orthogonal Sets may participate in one Input Space only when their
normalized targets are disjoint and a Cartesian or pairwise strategy is
declared. Multiple independent Input Spaces retain union semantics.

Filtering terminology is also corrected. `"string"` is a Dimension-member
value. Representative-value category filtering uses only the existing
`ValueCategory` members `TYPICAL`, `BOUNDARY`, `DEFAULT`, and `EXAMPLE` at the
Dimension Binding. There is no Dimension category or Scenario category.

**Founder decision (2026-08-07):** Approved. Update the documents and proceed
with the next steps.

**Resolution:** Requirements v0.7, Architecture v2.3, the M7 input-planning
evolution v1.1, and Milestone Plan v2.5 supersede the corresponding v0.6/v2.2/
v1.0/v2.4 wording. Accept WI-0020 and execute the refined WI-0021.

### RD-024 - WI-0020 Complete Input Composition Review

| Field | Value |
|---|---|
| Referenced Artifact | `work-items/WI-0020.md`, `tests/framework/input/`, and `tests/framework/layer/schema/materializer.py` |
| Referenced Section | Complete input model, Base Factory, entity placement, and Product Input Composer |
| Author | Implementation Engineer |
| Date | 2026-08-07 |
| Status | Closed - accepted |
| Comment | WI-0020 replaces hard-coded Object/Property fragment materialization with immutable complete application inputs and explicit product-owned composition. |

**Evidence:** `base-object` returns fresh production-shaped inputs; Object and
Property Scenarios preserve stable non-ID identities and source provenance;
Properties are placed under their owning Object; multiple candidates receive
deterministic placement-slot identities; Association and Index placements are
declared; equivalent compositions have equivalent content/composition IDs; and
the production `AppIRBuilder` consumes the resulting named-document mapping.

**Verification:**
`python -m pytest test_framework/tests tests/framework/tests tests/schema -q -p no:cacheprovider`
completed with 136 passing tests.

**Founder decision (2026-08-07):** Accepted while approving the refined
candidate-construction hierarchy. WI-0020's base and product-composition
boundary remains valid; execute the strategy and selection changes in WI-0021.

### RD-023 - M7 Complete Input Planning Architecture Evolution

| Field | Value |
|---|---|
| Referenced Artifact | `architecture-evolution-m7-input-planning.md`, `requirements.md` v0.6, and `architecture.md` v2.2 |
| Referenced Section | Complete inputs, leaf planning, Test Suite Input Spaces, and Test transition disposition |
| Author | Software Architect / Founder |
| Date | 2026-08-07 |
| Status | Closed |
| Comment | M7 review established that Scenarios are moving input parts rather than complete product inputs and that leaf verification targets must declare exact input spaces before Schema execution. |

**Assessment:** Complete bases, explicit entity placement, deterministic
control selection and `nCk` composition, route manifests, and derived Test
transition dispositions resolve the observed Schema-to-APPIR-to-DBIR planning
gaps without introducing product concepts into framework core.

**Founder decision (2026-08-07):** Approved. Freeze this evolution, defer
caching until measured cost justifies it, update the documents, and replan M7
with two prerequisite Work Items before WI-0019.

**Resolution:** Requirements v0.6 and Architecture v2.2 are approved. Return
to Milestone Planning, create the complete-input composition and leaf-driven
execution-planning Work Items, then resume Milestone Execution.

### RD-022 - M7 Layer Consumer Contract Architecture Evolution Review

| Field | Value |
|---|---|
| Referenced Artifact | `architecture-evolution-m7.md`, `architecture.md` v2.1, and `milestone-plan.md` v2.2 |
| Referenced Section | Layer Consumer Contract and WI-0019 |
| Author | Software Architect / Project Planner |
| Date | 2026-08-06 |
| Status | Open — Founder review requested |
| Comment | M7's preliminary Schema adapter has demonstrated the need for a formal external consumer contract: every named product Layer owns a Layer class, immutable typed Observation, and reusable product Expectations. Generic `PipelineLayer`, `Observable`, `Expectation`, execution, and reporting remain framework-owned. |

**Assessment:** The evolution preserves the domain-agnostic framework while making Schema, APPIR, DBIR, DBIR-diff, and PostgreSQL Layer semantics explicit. Object and Property Orthogonal Sets remain independent complete Scenario streams; no merge strategy is introduced.

**Requested decision:** Approve Architecture v2.1 and Milestone Plan v2.2, then execute WI-0019 before APPIR implementation; or request revisions.

**Founder decision (2026-08-06):** Approved.

**Resolution:** Architecture v2.1 and Milestone Plan v2.2 are accepted. Return
to M7 Milestone Execution; execute WI-0019 before WI-0013.

**Founder sequencing correction (2026-08-07):** WI-0017 does not block
WI-0019. Execute WI-0019 first; remove WI-0017 from this Initiative and plan
its Layer-orchestration refactor as a separate small Initiative.

**Status:** Closed.

### RD-001 - Requirements Specification Review

| Field | Value |
|---|---|
| Referenced Artifact | `requirements.md` |
| Referenced Section | Entire document; especially RQ-02 through RQ-05 |
| Author | Orchestrator |
| Date | 2026-08-05 |
| Status | Revised - resubmitted for Founder approval |
| Comment | Founder approved the recovery in principle and requested revision before formal approval: strengthen the enduring objective; add Core Principles; explicitly define scenario origin, generic execution graph, Layers, Test Suites, Tests, and Observables; establish filtering semantics; strengthen reusable expectations; and move implementation findings to a dedicated Engineering Assessment. |

**Assessment:** Agree. Requirements v0.2 adopted the requested enduring principles and execution semantics. `engineering-assessment.md` contains the implementation baseline, test result, architectural drift, and recovered milestone position.

**Founder decision (2026-08-05):** RQ-02 through RQ-05 resolved. Requirements v0.3 records separate Scenario and Observable identities; Scenario Generation responsibility for compatibility; the object/property modelling initial verification space using curated manual values; and full valid/invalid scenario generation with Observable-based downstream filtering.

**Final refinement request (2026-08-05):** Keep requirements independent of Architecture directives; specify first-Layer Scenario input and later-Layer Observable input; make success criteria outcome-oriented; rename resolved questions; and state top-level models as the Scenario Generation source of truth.

**Assessment:** Agree. Requirements v0.4 incorporates these refinements without adding architectural implementation decisions.

**Founder decision (2026-08-05):** Requirements Specification v0.4 approved.

**Resolution:** Artifact Revision complete. Advance Initiative State to Architecture Discovery / Ready.

**Status:** Closed.

### RD-021 - M6 Milestone Review

| Field | Value |
|---|---|
| Referenced Artifact | `milestone-review-m6.md` |
| Referenced Section | Entire document |
| Author | Technical Reviewer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | M6 completes the authoritative immutable execution record and read-only deterministic report projections. |

**Assessment:** M6 meets all acceptance criteria with 114 passing framework tests. No Architecture Evolution is recommended.

**Requested decision:** Approve M6 and advance to M7 — Object/Property Pipeline Proof, or request changes.

**Founder decision (2026-08-06):** Approved.

**Resolution:** M6 acceptance gate complete. Advance Initiative State to Milestone Execution / Ready for M7.

**Status:** Closed.

### RD-020 - WI-0011 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | `work-items/WI-0011.md` and `test_framework/execution/reporting.py` |
| Referenced Section | Deterministic report projection |
| Author | Implementation Engineer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | WI-0011 adds immutable ExecutionReport projections over authoritative ExecutionRunRecord evidence. |

**Evidence:** `pytest test_framework/tests -q -p no:cacheprovider` completed with 114 passing tests. Focused tests verify equivalent projections compare equal and report construction cannot alter the source record.

**Requested decision:** Accept WI-0011 and submit M6 for Milestone Review, or request changes.

### RD-019 - M5 Milestone Review

| Field | Value |
|---|---|
| Referenced Artifact | `milestone-review-m5.md` |
| Referenced Section | Entire document |
| Author | Technical Reviewer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | M5 adds reusable atomic and explicit composite expectations, preserving complete structured child evidence and integrating results with TestSuite/Test Observable diagnostics. |

**Assessment:** M5 meets all acceptance criteria with 111 passing framework tests. No Architecture Evolution is recommended.

**Requested decision:** Approve M5 and advance to M6 — Execution Evidence and Reporting, or request changes.

**Founder decision (2026-08-06):** Approved.

**Resolution:** M5 acceptance gate complete. Advance Initiative State to Milestone Execution / In Progress for M6.

**Status:** Closed.

### RD-018 - WI-0009 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | `work-items/WI-0009.md` and `test_framework/execution/expectations.py` |
| Referenced Section | Reusable expectation contracts and Test adapter |
| Author | Implementation Engineer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | WI-0009 implements reusable Atomic and explicit ALL/ANY Composite Expectations with immutable child results and structured diagnostics. ExpectationTest adapts any Expectation into a reusable Test that retains its result in the emitted Observable. |

**Evidence:** `pytest test_framework/tests -q -p no:cacheprovider` completed with 111 passing tests. Focused tests cover atomic failure diagnostics, deterministic ALL/ANY composition, complete child evidence, empty composition rejection, and TestSuite integration.

**Requested decision:** Accept WI-0009 and submit M5 for Milestone Review, or request changes.

### RD-017 - M4 Milestone Review

| Field | Value |
|---|---|
| Referenced Artifact | `milestone-review-m4.md` |
| Referenced Section | Entire document |
| Author | Technical Reviewer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | M4 implements the generic Layer pipeline and verifies progressive refinement while retaining all filtering and deduplication evidence. |

**Assessment:** M4 meets all acceptance criteria with 106 passing framework tests. No Architecture Evolution is recommended.

**Requested decision:** Approve M4 and advance to M5 — Reusable Expectations, or request changes.

**Founder decision (2026-08-06):** Approved.

**Resolution:** M4 acceptance gate complete. Advance Initiative State to Milestone Execution / Ready for M5.

**Status:** Closed.

### RD-016 - WI-0008 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | `work-items/WI-0008.md` and `test_framework/tests/execution/test_progressive_execution.py` |
| Referenced Section | Progressive execution verification |
| Author | Implementation Engineer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | WI-0008 verifies root Scenario input, child admitted-Observable input, correctly handled invalid-input retention without propagation, ordered provenance extension, and one-time Scenario-stream materialization. |

**Evidence:** `pytest test_framework/tests -q -p no:cacheprovider` completed with 106 passing tests.

**Requested decision:** Accept WI-0008 and submit M4 for Milestone Review, or request changes.

### RD-015 - WI-0007 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | `work-items/WI-0007.md` and `test_framework/execution/` |
| Referenced Section | Generic Layer pipeline contracts |
| Author | Implementation Engineer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | WI-0007 adds PipelineLayer, category/validity filters, TestSuite/Test execution contexts, declared-order aggregation, identity-based Observable deduplication, and explicit retained propagation decisions. |

**Evidence:** `pytest test_framework/tests -q -p no:cacheprovider` completed with 104 passing tests. Focused tests cover input rejection, suite/test order, output propagation rejection, retained filter evidence, and deduplication decisions.

**Requested decision:** Accept WI-0007 and begin WI-0008, or request changes.

**Founder decision (2026-08-06):** Accepted.

**Resolution:** WI-0007 is accepted. Begin WI-0008 progressive-execution verification.

**Status:** Closed.

### RD-014 - M3 Milestone Review

| Field | Value |
|---|---|
| Referenced Artifact | `milestone-review-m3.md` |
| Referenced Section | Entire document |
| Author | Technical Reviewer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | M3 completes canonical representative-value normalization, direct Assignment provenance, immutable Observable evidence, validated deterministic ExecutionGraph construction, and exactly-once execution traversal. |

**Assessment:** All M3 acceptance criteria are met with 100 passing framework tests. TestSuite/Test abstractions are correctly scheduled for M4; a global Layer registry is not currently justified because Layer configuration is intentionally explicit and per run.

**Requested decision:** Approve M3 and advance to M4 — Generic Layer Pipeline, or request changes.

**Founder decision (2026-08-06):** Approved.

**Resolution:** M3 acceptance gate complete. Advance Initiative State to Milestone Execution / Ready for M4.

**Status:** Closed.

### RD-013 - M3 Execution-Core Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | `work-items/WI-0005.md`, `work-items/WI-0006.md`, and `test_framework/execution/` |
| Referenced Section | Observable/evidence contracts and ExecutionGraph/Engine contracts |
| Author | Implementation Engineer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | M3 now supplies immutable Observable and run-evidence models, a validated deterministic ExecutionGraph, and an ExecutionEngine that performs exactly-once traversal with the required root/child input contracts. |

**Evidence:** `pytest test_framework/tests -q -p no:cacheprovider` completed with 100 passing tests. Focused tests cover independent Observable identity, derived provenance extension, immutability, deterministic graph order, duplicate identifiers, missing parents, root-count violations, cycles, and root/child input handoff.

**Boundary:** The `Layer` protocol is deliberately minimal in M3. M4 will add its approved pipeline stages without changing the graph or engine traversal contract.

**Requested decision:** Accept WI-0005 and WI-0006 and advance M3 to Milestone Review, or request changes.

**Founder decision (2026-08-06):** Approved.

**Resolution:** WI-0005 and WI-0006 are accepted. M3 implementation is complete and ready for Milestone Review.

**Status:** Closed.

### RD-012 - WI-0018 Implementation Review

| Field | Value |
|---|---|
| Referenced Artifact | `work-items/WI-0018.md` |
| Referenced Section | Outputs and Acceptance Criteria |
| Author | Implementation Engineer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | WI-0018 implements canonical RepresentativeValue normalization at the DimensionCandidateGenerator boundary and removes duplicate Scenario provenance wrappers. |

**Evidence:** `pytest test_framework/tests -q -p no:cacheprovider` completed with 91 passing tests. Focused coverage verifies equal normalized data with equal validity merges categories and source IDs, while equal data with different validity remains separate. Scenario tests now verify direct Assignment access to Dimension members and the representative value.

**Requested decision:** Accept WI-0018 and unblock WI-0005 and WI-0006, or request changes.

**Founder decision (2026-08-06):** Approved.

**Resolution:** WI-0018 is accepted. Its canonical RepresentativeValue and direct Assignment provenance contracts are now the M3 baseline; WI-0005 and WI-0006 are unblocked.

**Status:** Closed.

### RD-007 - M1 Milestone Review

| Field | Value |
|---|---|
| Referenced Artifact | milestone-review.md |
| Referenced Section | Entire document; especially Architecture Assessment and M1-TD-001 |
| Author | Technical Reviewer |
| Date | 2026-08-05 |
| Status | Open - Founder review requested |
| Comment | M1 completed with 86 passing framework tests. The review recommends a provider-owned schema source refinement before M2: remove schema_nodes from ValueGenerationContext and construct SchemaValueProvider with one resolved SchemaNode. |

**Assessment:** The refinement separates provider source configuration from multi-member Dimension construction and provenance. It must be addressed through Architecture Evolution before M2.

**Founder decision (2026-08-05):** M1 Milestone Review approved. Proceed to Architecture Evolution for the provider-owned schema source refinement.

**Resolution:** Milestone Review approval gate complete. Advance Initiative State to Architecture Evolution / Ready.

**Status:** Closed.

### RD-011 - M3 Milestone Plan Amendment Review

| Field | Value |
|---|---|
| Referenced Artifact | `milestone-plan.md` v2.1 and `work-items/WI-0018.md` |
| Referenced Section | M3, Dependency Map, and WI-0018 |
| Author | Project Planner |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | The plan adds WI-0018 as the required M3 prerequisite. It implements Architecture v2.0's canonical RepresentativeValue source-ID normalization and removes duplicate provenance wrappers before Observable and ExecutionGraph work begins. |

**Assessment:** WI-0018 has a narrow, verified contract boundary: it normalizes equivalent values before Scenario construction, preserves merged origins through `source_ids`, and makes Assignment the single direct provenance link. WI-0005 and WI-0006 remain independent after this shared correction is complete.

**Requested decision:** Approve Milestone Plan v2.1 to enter Milestone Execution with WI-0018, or request revisions.

**Founder decision (2026-08-06):** Approved.

**Resolution:** Milestone Plan v2.1 approval gate complete. Advance Initiative State to Milestone Execution / In Progress and begin WI-0018.

**Status:** Closed.

### RD-006 - Milestone Plan v2.0 Review

| Field | Value |
|---|---|
| Referenced Artifact | milestone-plan.md |
| Referenced Section | Entire document and WI-0001 through WI-0015 |
| Author | Project Planner |
| Date | 2026-08-05 |
| Status | Open - Founder review requested |
| Comment | Milestone Plan v2.0 replaces the superseded plan with seven milestones and 17 Work Items. M7 provides the binding completion proof: three Orthogonal Sets execute through Schema, APPIR, DBIR, DBIR diff, and PostgreSQL provider Layers, with schema/code discovery and main.py orchestration extraction preceding concrete Layer implementation. |

**Assessment:** The plan preserves the generic framework build sequence and explicitly reserves concrete consumer configuration and end-to-end verification for M7.

**Founder decision:** Pending.

### RD-010 - M2 Architecture Evolution Review

| Field | Value |
|---|---|
| Referenced Artifact | architecture.md and architecture-evolution-m2.md |
| Referenced Section | RepresentativeValue normalization, Assignment provenance, and ADR-015 |
| Author | Software Architect |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | Architecture v2.0 makes RepresentativeValue the canonical value/provenance model. source_ids are preserved across deterministic normalization, while Assignment directly links the binding and canonical value. |

**Assessment:** Duplicate provenance wrappers are removed; multiple Dimension members remain available for multiple JSON nodes during Scenario construction and provenance.

**Founder decision (2026-08-06):** Architecture v2.0 and the M2 Architecture Evolution Report approved.

**Resolution:** Architecture Evolution approval gate complete. Advance Initiative State to Milestone Planning / Ready for the required M3 plan amendment.

**Status:** Closed.

### RD-009 - M2 Milestone Review

| Field | Value |
|---|---|
| Referenced Artifact | milestone-review-m2.md |
| Referenced Section | Entire document; especially Architecture Assessment and M2-TD-001 |
| Author | Technical Reviewer |
| Date | 2026-08-06 |
| Status | Open - Founder review requested |
| Comment | M2 completed with 88 passing framework tests. The review recommends replacing duplicate provenance wrappers with Assignment and canonical RepresentativeValue source IDs before M3. |

**Assessment:** The refinement preserves multiple Dimension members for multiple JSON nodes while making RepresentativeValue the single value/provenance model.

**Founder decision (2026-08-06):** M2 Milestone Review approved. Proceed to Architecture Evolution for canonical RepresentativeValue source IDs and provenance simplification.

**Resolution:** Milestone Review approval gate complete. Advance Initiative State to Architecture Evolution / Ready.

**Status:** Closed.

### RD-008 - Architecture Evolution Review

| Field | Value |
|---|---|
| Referenced Artifact | architecture.md and architecture-evolution.md |
| Referenced Section | Provider source configuration, ValueGenerationContext, coupled multi-member Dimensions, and ADR-014 |
| Author | Software Architect |
| Date | 2026-08-05 |
| Status | Open - Founder review requested |
| Comment | Architecture v1.9 makes Value Provider sources constructor-owned: ManualValueProvider receives value_set_id, SchemaValueProvider receives one SchemaNode, and ValueGenerationContext carries only Binding categories and validity selection. |

**Assessment:** Multiple Dimension members remain to support multiple JSON nodes within one Dimension during Scenario construction and provenance. They are not provider context.

**Founder decision (2026-08-05):** Architecture v1.9 and the Architecture Evolution Report approved.

**Resolution:** Architecture Evolution approval gate complete. Return Initiative State to Milestone Execution / Ready.

**Status:** Closed.

**Founder decision (2026-08-05):** Milestone Plan v2.0 approved.

**Resolution:** Milestone Planning approval gate complete. Advance Initiative State to Milestone Execution / Ready.

**Status:** Closed.

### RD-005 - Architecture Specification v1.8 Review

| Field | Value |
|---|---|
| Referenced Artifact | architecture.md |
| Referenced Section | Initial Object/Property Verification Pipeline and ADR-013 |
| Author | Software Architect |
| Date | 2026-08-05 |
| Status | Open - Founder review requested |
| Comment | Architecture v1.8 defines Object, Property, and coupled Type/Type Attributes Orthogonal Sets as separate verification spaces. Each executes through Schema validation, APPIR generation/validation, DBIR generation/validation, DBIR diff generation/validation, and PostgreSQL provider Layers. |

**Assessment:** The concrete pipeline is external consumer configuration. It proves the generic framework without coupling framework-core models to ZotCode-specific transformation or provider concepts.

**Founder decision:** Pending.

**Founder decision (2026-08-05):** Architecture Specification v1.8 approved.

**Resolution:** Architecture approval gate complete. Advance Initiative State to Milestone Planning / Ready.

**Status:** Closed.

### RD-003 - Milestone Plan Review

| Field | Value |
|---|---|
| Referenced Artifact | `milestone-plan.md` |
| Referenced Section | Entire document and the Work Item repository |
| Author | Project Planner |
| Date | 2026-08-05 |
| Status | Open - Founder review requested |
| Comment | Milestone Plan v1.0 defines six sequential milestones and 18 independently executable Work Items. It preserves the recovered implementation as evidence, makes M1 contract alignment the first executable milestone, and records the permitted within-milestone parallelism. |

**Assessment:** The plan traces all remaining work to the approved requirements and Architecture v1.7. It intentionally excludes unapproved optimization, persistence, caching, parallel execution, and cross-space Scenario aggregation.

**Founder decision:** Pending.

**Founder decision (2026-08-05):** Requirements Specification v0.5 approved.

**Resolution:** Requirements approval gate complete. Advance Initiative State to Architecture Discovery / Ready.

**Status:** Closed.

**Resolution:** Superseded by the Founder-requested requirements revision recorded in RD-004. Replanning will occur after revised requirements and architecture are approved.

**Status:** Superseded.

### RD-004 - Requirements Specification v0.5 Review

| Field | Value |
|---|---|
| Referenced Artifact | `requirements.md` |
| Referenced Section | Current Execution Scope, FR 25-28, non-functional constraints, and Success Criteria |
| Author | Requirements Analyst |
| Date | 2026-08-05 |
| Status | Open - Founder review requested |
| Comment | The revision makes the initial object/property Orthogonal Sets and the concrete Schema, APPIR, DBIR, DBIR diff, and PostgreSQL provider verification Layers the required proof of framework completion. |

**Assessment:** The named pipeline is specified as consumer configuration, preserving the framework core's generic execution contracts. Architecture and planning must be revised after this requirements approval.

**Founder decision:** Pending.

### RD-002 - Architecture Specification Review

| Field | Value |
|---|---|
| Referenced Artifact | `architecture.md` |
| Referenced Section | Entire document; especially identity, execution, and coupled Type/Type Attributes contracts |
| Author | Software Architect |
| Date | 2026-08-05 |
| Status | Open - Founder review requested |
| Comment | Architecture Specification v1.0 completes the recovered design against approved requirements. It proposes explicit runtime configuration, Scenario Generation orchestration and identity, a generic Observable-based execution graph, first-Layer Scenario input and later-Layer Observable input, filtering, reusable expectations, reporting, and the initial coupled Type/Type Attributes model. |

**Assessment:** The architecture satisfies all approved functional requirements and preserves the framework's domain-agnostic boundary. The significant change is isolated to `test_framework/`; product-specific object/property suites remain configuration consumers.

**Founder guidance (2026-08-05):** Do not introduce a separate Compatibility Resolver without a demonstrated responsibility conflict. Keep compatibility inside Scenario Generation. Reframe Framework Runtime Configuration as shared framework resources, separate from execution configuration and state.

**Assessment:** Agree. Architecture v1.1 removes the Compatibility Resolver and makes `FrameworkContext` the shared infrastructure boundary only. `ExecutionGraph` configuration and `ExecutionRunRecord` state remain separate.

**Founder observation (2026-08-05):** A Layer pipeline shall explicitly model input filtering, Test Suite execution, Layer Aggregation, framework-level Observable Deduplication, and output filtering. Aggregation only collects; deduplication creates a deterministic Observable set; filtering alone governs downstream propagation.

**Assessment:** Agree. Architecture v1.2 introduces separate `LayerAggregator`, `ObservableDeduplicator`, `InputFilter`, and `OutputFilter` contracts. Every Layer records aggregation, deduplication, and filtering decisions, while only admitted deduplicated Observables propagate.

**Founder observation (2026-08-05):** ExecutionGraph shall be derived from Layer parent declarations, validate parent references, duplicate Layer identities, and cycles, and define deterministic topology. Introduce an Execution Engine responsible for traversal so every Layer executes once per Execution Run.

**Assessment:** Agree. Architecture v1.3 defines ExecutionGraph as an immutable DAG derived from Layer definitions and adds Execution Engine as the separate traversal responsibility.

**Founder observation (2026-08-05):** Failure and diagnostic outcomes must trace from the top-level JSON model and member path through Dimension/Binding, exact Representative Value metadata, Scenario identity, Layer/TestSuite/Test path, Observable provenance, diagnostics, and artifacts.

**Assessment:** Agree. Architecture v1.4 makes complete failure provenance an explicit reporting invariant and adds immutable source-member and representative-value provenance to Scenario and Execution Run Record models.

**Founder observation (2026-08-05):** The need for a standalone Scenario Aggregator is uncertain.

**Assessment:** The approved requirements require deterministic aggregation and deduplication behavior when multiple Orthogonal Sets contribute Scenarios, but they do not require a separate component. Architecture v1.5 folds that behavior into a Scenario Generation Coordinator. A one-set configuration does not incur a separate aggregation stage.

**Founder guidance (2026-08-05):** Do not introduce abstractions before their responsibility appears or is sufficiently certain. Scenario aggregation is not currently demonstrated: one resolved Orthogonal Set produces Scenarios, while Layer execution produces and aggregates Observables. Layer Aggregation is real and may have multiple strategies; implement one initially.

**Assessment:** Agree. Architecture v1.6 removes Scenario Generation aggregation and the Scenario Generation Coordinator. It retains Layer Aggregation as an explicit stage with one deterministic declared-order strategy and a bounded extension point. The approved Requirements Specification's cross-Orthogonal-Set aggregation statement now requires Founder revision before Architecture approval.

**Founder observation (2026-08-05):** ExecutionRunRecord shall retain the complete immutable provenance graph. ExecutionReport shall be a deterministic projection of that graph and may expose consumer-specific views without changing execution state.

**Assessment:** Agree. Architecture v1.7 makes the authority boundary explicit: run records own evidence and provenance; reports are read-only deterministic projections.

**Founder decision (2026-08-05):** Architecture Specification v1.7 approved. Proceed to Milestone Planning; implementation remains prohibited until the Milestone Plan is approved.

**Resolution:** Architecture approval gate complete. Advance Initiative State to Milestone Planning / Ready.

**Status:** Closed.

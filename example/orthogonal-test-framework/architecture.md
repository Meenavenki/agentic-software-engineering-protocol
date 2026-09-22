# Architecture Specification

## Document Information

| Field | Value |
|---|---|
| Document | Architecture Specification |
| Initiative | Orthogonal Test Framework |
| Version | 3.1.11 |
| Status | Approved |
| Owner | Founder |
| Updated By | Software Architect / Implementation Engineer |
| Last Updated | 2026-08-12 |
| Current Stage | Milestone Execution |
| Related Artifacts | `requirements.md` v1.3.5, `architecture-evolution-m7-pytest-authoring.md` v0.1.0, `review-discussions.md` RD-040 through RD-047, `decision-log.md` D-122 through D-198 |

## Architecture Overview

The Orthogonal Test Framework is a domain-agnostic Scenario Verification
subsystem with a pytest-native product authoring adapter. Product developers
declare coherent verification suites as pytest classes and assertions as pytest
test methods. The framework compiles those declarations into immutable internal
models, generates representative Scenarios, constructs complete production
inputs, globally deduplicates equivalent inputs, executes each canonical case
once per required Layer, evaluates every qualified Test against a shared typed
Observation, and retains a deterministic evidence graph.

The architecture has one authoritative path:

```text
Top-level models + explicit Value Providers
                    |
                    v
 pytest suite/test authoring declarations
                    |
                    v
        resolved Orthogonal Sets
                    |
                    v
       one Scenario Space per set
                    |
                    v
 suite Scenario Spaces + explicit composition
                    |
                    v
 exactly one derived Input Space per suite
                    |
                    v
 entity-owned bases + product composition
                    |
                    v
 globally deduplicated Execution Cases
                    |
                    v
 route plan through required product Layers
                    |
                    v
 qualified ExpectedOutcomes in immutable Execution Plan
                    |
                    v
 one shared typed Observation -> Test/Expectation evidence
                    |
                    v
 admitted downstream Observable or terminal evidence
                    |
                    v
 authoritative ExecutionRunRecord
                    |
                    v
 report projections + parameterized pytest items
```

Scenario Generation and expectation compilation never execute product code.
Product Layers never generate Scenarios. Pytest items, Tests, and Expectations
never independently execute production transitions or pass pipeline state to
one another.

## Design Goals

- Generate every distinct effective Orthogonal Set once per plan.
- Preserve every Test Suite-to-Scenario path without duplicating product work.
- Provide one maintainable pytest suite class per product verification concern.
- Allow multiple Test Suites to reference the same Layer without validity-based
  suite proliferation.
- Derive exactly one Input Space per suite and require an explicit composition
  strategy when multiple Scenario Spaces participate.
- Compile case-specific expected outcomes before production execution.
- Make entity identity, base selection, placement, and product identity explicit.
- Execute one production transition per run, canonical case, and Layer.
- Separate product Observation, Test evidence, and admitted Observable.
- Make every identity and report deterministic and content-addressed.
- Retain complete failure and terminal-success provenance.
- Keep product concepts in external adapters rather than framework core.
- Keep pytest discovery/reporting outside the framework execution core.

## Framework-Core Components

### Input Model Registry

Resolves top-level model nodes referenced by structural Dimension Members. It is
the authoritative model source for Scenario Generation.

### Representative Value Provider

Produces ordered Representative Values for one Binding. The provider receives
category and validity selection, preserves source IDs and scalar presence, and
does not determine cross-Dimension compatibility. Presence is one of `PRESENT`
or `OMITTED`; an explicit present `null` is not omission. A schema-backed
provider derives omission validity from the enclosing property's `required`
declaration.

### Dimension Member

An immutable structural declaration of schema identity, schema path, and value
shape (`SCALAR`, `OBJECT`, or `LIST`). It owns no provider or strategy.

### Dimension

An immutable declaration containing ID, one or more ordered Members, and one
mandatory shared composition target.

### Dimension Binding

Associates one Dimension with a configured `entity_id`, one explicit provider,
an optional list Combination strategy, category/validity selection, and exact
member-value filters.

Binding construction invariants are:

- one scalar/object Member: provider required, Combination forbidden;
- one list Member: provider and Combination required;
- multiple Members: one provider returning a complete object, Combination
  forbidden.

### Entity Declaration and Entity Catalog

`EntityDeclaration` contains stable `id`, unique `name`, optional `parent_id`,
and an entity-level base reference. An immutable Entity Catalog validates unique
IDs/names, parent existence, acyclicity, and deterministic parent-first order.

Orthogonal Set inheritance and cross-space planning merge catalogs. Identical
declarations are reusable; conflicting declarations fail before generation.

### Combination Strategies

`CompleteListCombination` validates and passes complete provider-supplied list
values unchanged. `SubsetCombination` creates deterministic item subsets using
unbounded, bounded, optional-full-set, and optional-empty cardinality.

Dimension candidate streams are combined by the Orthogonal Set's Dimension
composition strategy, initially exhaustive Cartesian. A Test Suite's Scenario
Spaces are combined into its one Input Space by an explicit Cartesian or
pairwise strategy when multiple spaces participate.

### Orthogonal Set and Resolver

An Orthogonal Set owns Bindings, Entity Declarations, parent sets, and one
Dimension composition strategy. The resolver produces one immutable effective
set, validates entity/binding consistency, and rejects inheritance cycles and
conflicts.

### Scenario Generator and Scenario Space

The Scenario Generator obtains normalized provider values, applies exact
member-value filters, validates shape, applies list Combination, establishes
compatibility, and combines Dimension spaces.

Normalization and Scenario identity retain Representative Value presence, so
an omitted scalar and an explicit present `null` never merge even though both
use `None` in the internal data projection.

One resolved Orthogonal Set produces exactly one immutable `ScenarioSpace`:

```text
ScenarioSpace
    id
    orthogonal_set_id
    entity_catalog
    scenarios
```

Scenario Space contains finalized Scenarios and owns no filter declaration.
Duplicate Scenario identities are invariant failures.

### Test Suite Input Space

Product authors declare Orthogonal Sets directly on the suite. Each Orthogonal
Set produces exactly one finalized `ScenarioSpace`. The suite's ordered Scenario
Spaces produce exactly one derived `InputSpace`.

One Scenario Space needs no composition strategy. Multiple Scenario Spaces
require one explicit immutable `CartesianScenarioSpaceComposition` or
`PairwiseScenarioSpaceComposition` declared on the suite. There is no implicit
default and no second grouping or public partition abstraction.

`InputSpace.combine()` returns ordered Scenario groups. Each group is composed
once into a complete product input and then globally deduplicated by canonical
content. Validity and categories remain Representative Value/Scenario metadata;
a Layer-specific test method interprets that metadata when building its
`ExpectedOutcome`.

### Pytest Suite and Test Authoring Descriptors

`SuiteAuthoringDescriptor` is immutable metadata attached to one pytest class by
`@scenario_suite`. It owns:

```text
SuiteAuthoringDescriptor
    id
    layer_id
    orthogonal_set_ids
    scenario_space_composition?
    source_provenance
```

Each suite references exactly one Layer. Multiple suite descriptors may
reference the same Layer. The first product proof therefore has separate
`TestObjectSchemaValidation` and `TestPropertySchemaValidation` pytest classes,
both referencing `SchemaLayer`.

`TestAuthoringDescriptor` is immutable metadata attached to one pytest method
by `@scenario_test`. It owns stable Test ID, the expectation-builder reference,
and source provenance. Every Test applies to all qualified Scenario groups from
the suite's one Input Space. The builder's only dynamic input is one immutable
`ScenarioTestCase`.

These descriptors are authoring inputs, not execution models. Product authors
do not construct internal `TestSuite(...)` or `Test(...)` objects.

The intended product authoring experience is:

```python
@scenario_suite(
    id="object-schema-validation",
    layer=SCHEMA_LAYER,
    orthogonal_sets=(
        object_id,
        object_name,
        object_version,
        object_description,
        object_category,
    ),
    scenario_space_composition=PairwiseScenarioSpaceComposition(),
)
class TestObjectSchemaValidation:

    @scenario_test(id="schema-result")
    def test_schema_validation(self, case: ScenarioTestCase):
        if case.all_representative_values_valid:
            return ExpectedOutcome(TARGET, NoSchemaIssues())
        return ExpectedOutcome(
            REJECTION,
            HasSchemaIssue("schema_validation_error"),
        )
```

The method is parameterized across every qualified Scenario group produced by
the suite Input Space. Valid and invalid values stay in their originating
Scenario Spaces. The method constructs the assertion, while the engine evaluates
it against the shared Observation and the pytest item reports the resulting
evidence.

### Scenario Test Case and Expected Outcome

`ScenarioTestCase` is the immutable read-only projection supplied as one pytest
method parameter. It represents why one product input is being tested by
connecting the exact Scenario-group composition path to its canonical
Execution Case. It exposes qualification identity, canonical case identity,
complete-input snapshot, requesting Scenario provenance,
Representative Value metadata, and a stable pytest parameter label. It does not
own those authoritative models and does not expose a live Layer, mutable run
state, an Observation, or production invocation capability.

An authored test method returns exactly one immutable `ExpectedOutcome`:

```text
ExpectedOutcome
    expected_result_kind
    root_expectation?
```

The public API exposes `ExpectedOutcome.target(...)`,
`ExpectedOutcome.rejection(...)`, and `ExpectedOutcome.no_target(...)` factories
so product tests do not construct an expected-result enum wrapper manually.
Each factory accepts zero or one immutable root Expectation. `ERROR` has no
factory and is rejected as expected success.

The return value declares what the engine must assert for that qualified case.
It is never a Layer target or state passed to another pytest item.

### Compiled Suite and Test Declarations

`AuthoringCompiler` validates pytest-facing descriptors and produces the
framework-internal declarations that planning consumes:

```text
SuiteDeclaration
    id
    layer_id
    orthogonal_set_ids
    scenario_space_composition?
    test_ids
    authoring_provenance

TestDeclaration
    id
    suite_id
    expectation_builder
    authoring_provenance

QualifiedTestDeclaration
    layer_id
    suite_id
    test_id
    scenario_test_case_id
    execution_case_id
    scenario_request_ids
    expected_outcome
    authoring_provenance
```

`AuthoringCompiler` owns only declaration validation and conversion. It does
not generate Scenarios, compose inputs, invoke test methods, or execute Layers.
`TestDeclaration` is a transient immutable compilation model. Its builder is a
callable reference implementing the `ScenarioTestCase -> ExpectedOutcome`
protocol; callable object identity is excluded from canonical identity and
evidence. `QualifiedTestCompiler` consumes the declaration, after which the
final Execution Plan retains only concrete QualifiedTestDeclarations.

After complete-input composition and canonical case deduplication,
`QualifiedTestCompiler` receives Test declarations plus qualified Scenario-group
composition paths. It constructs one `ScenarioTestCase` per applicable path,
invokes the authored test method, validates its returned `ExpectedOutcome`, and
produces immutable
`QualifiedTestDeclaration` values before production execution. Missing,
multiple, malformed, exceptional, or conflicting outcomes are planning
failures.

Each QualifiedTestDeclaration is one final parameterized assertion in the
Execution Plan and maps one-to-one to a ScenarioPytestItem. Different Scenario
groups that deduplicate to the same canonical Execution Case retain separate
declarations and provenance while sharing one Layer attempt. Conflicting
ExpectedOutcomes for the same `(layer, suite, Test, canonical case)` are planning
errors.

Semantic identity uses explicit suite, Test, qualification, case, and canonical
ExpectedOutcome identities. File paths, line numbers, and pytest node IDs are
retained as authoring provenance but do not redefine execution identity.

### Scenario Request and Derived Input Space

`ScenarioRequest` is the immutable provenance edge:

```text
(layer_id, suite_id)
    -> orthogonal_set_id
    -> scenario_space_id
    -> scenario identity and value
```

The planner derives exactly one Input Space from the suite's ordered Scenario
Spaces and declared composition strategy. Original Scenarios remain separate;
no synthetic Scenario is created.

### Execution Planner

Planning has three phases:

1. `AuthoringCompiler` collects and validates Layer references, suite/test
   descriptors, Orthogonal Sets, composition strategies, Entity Catalogs, and
   source identities.
2. Generate each distinct Scenario Space once, create suite-qualified
   ScenarioRequests, derive one Input Space per suite, compose complete inputs,
   deduplicate cases, and construct route obligations from the root Layer.
3. `QualifiedTestCompiler` builds every applicable `ScenarioTestCase`, compiles
   its ExpectedOutcome, validates compatible outcomes after deduplication, and
   returns QualifiedTestDeclarations for the immutable Execution Plan.

Normalized target addresses are exact and case-sensitive:

```text
(entity_id, composition_target, relative_member_path)
```

Exact and prefix overlap within or between combined spaces fails planning. One
entity cannot resolve to multiple composition targets.

Scenario Spaces, the suite Input Space, complete-input composition, and
canonical case deduplication exist only in planning. Every canonical Execution
Case enters runtime at the graph's root Layer, even when its requesting suite
targets a descendant Layer. The route carries its original ScenarioRequest
provenance to that target.

### Execution Case and Route Obligation

An Execution Case is one canonical complete product input plus every source
ScenarioRequest and composition path that produced it. Equivalent complete
inputs deduplicate by canonical content identity, independent of entity base
provenance.

A Route Obligation binds one case to a target Layer, its full ancestor path, and
all requesting suites. The planner aggregates equivalent
`(case, target Layer)` obligations.

### Execution Graph

The graph contains one root Layer, unique Layer IDs, valid parent references,
and no cycles. Each Layer has at most one parent in the initial architecture;
branching children share their parent's admitted Observable.

### Execution Engine

The engine consumes only an approved Execution Plan. The root Layer invokes
production once per canonical Execution Case. At a child Layer, admitted
parent Observables first converge by canonical `target_content_id`; production
is invoked once per distinct target content. Each originating case retains a
separate Transition Attempt, qualified Test evaluation, route outcome, and
provenance edge over the shared typed Observation.

A successful transition may additionally declare an explicit
`routing_equivalence_id` when the child Layer's approved semantics intentionally
normalize part of the exact target content. The Observable retains both the
exact `target_content_id` and that routing identity. Child invocation
convergence and `product_invocation_id` use the routing identity when present;
attempt, Test, route, and source provenance remain case-distinct. This is an
explicit Layer-boundary contract and is never inferred by the framework.

For each declaration the engine compares actual and expected result kinds,
evaluates the optional root Expectation, records structured Test evidence, and
contributes pass/fail to target admission. The engine alone creates and passes a
successful downstream Observable.

The root Layer transition receives the complete Execution Case input. Every
child Layer transition receives the complete admitted `Observable` envelope of
its parent, not an implicitly unwrapped native value. The concrete child adapter
validates the expected parent Layer and extracts `Observable.value` as its
product input. Downstream Layers never regenerate Scenario Spaces, rebuild an
Input Space, or recompose the original product input. Each Layer still records
its complete Observation; Observation is execution evidence, while Observable
is the admitted value and provenance envelope that crosses a Layer edge.

The legacy Scenario-direct execution path is removed.

## Product-Adapter Components

### Entity Base Factories

Each Entity Declaration selects a base reference. A root base factory returns a
fresh complete production-shaped input plus an explicit root document/path
anchor. A child candidate factory returns a fresh minimally valid entity.

Factories apply configured IDs/names but never generate identities or validate
product semantic uniqueness.

### Entity Composition Registry

Maps a composition target to item schema, owner target, owner-relative path, and
cardinality. Root placement is supplied by the selected root base. Placement is
never inferred from schema references.

### Product Input Composer

The composer receives selected Scenarios and the merged Entity Catalog. It
groups assignments by configured entity ID, processes parent before child,
creates bases, validates target ownership/path conflicts, and applies values.

For a scalar value, `OMITTED` removes the target member from the product input
and `PRESENT` writes its value, including explicit `null`. For complete
multi-member values, missing declared keys express omission and explicit
`null` remains present. Undeclared keys fail configuration.
Scenario-overwritten IDs/names may be invalid or duplicated and are left for
production validation.

The output is an immutable complete product input with canonical content ID and
placement/source provenance.

### Concrete Product Layer

Each named product Layer invokes its real production API and returns one
immutable typed Observation. Initial Layers are Schema, APPIR, DBIR, DBIR diff,
and PostgreSQL.

The provider leaf in this Initiative is specifically PostgreSQL v16. MySQL,
MSSQL, SQLite, and other provider adapters remain outside this architecture's
concrete M7 proof and will be handled by separate initiatives.

PostgreSQL SQL syntax assurance is provider-owned and non-executing. The v16
adapter uses the PostgreSQL-16 parser exposed by `pglast` 6.x and rejects a
missing or mismatched parser as unavailable infrastructure; it does not fall
back to a generic SQL dialect parser. PL/pgSQL bodies are passed through
`pglast.parse_plpgsql` after the containing statement is parsed, so generated
PL/pgSQL receives complete non-executing syntax assurance. Bodies in other
procedural languages are explicitly marked as partial assurance rather than
overstating parser coverage.

Syntax assurance is not generation-correctness assurance. For each successful
PostgreSQL leaf case, a provider-owned projector extracts immutable table,
column, type, nullability, default, identity, check, primary-key, and unique
semantics from the parsed PostgreSQL AST. The pytest Test independently derives
the expected semantic model from its qualified product input and compares the
two. Formatting, whitespace, and statement layout are deliberately excluded;
large per-case SQL snapshot collections are not part of the contract.

Bootstrap output exposes the full-schema semantic projection. Incremental
old/current output retains the same frozen output envelope and parsed phase SQL,
but its authoritative semantic evidence is the provider-owned AST projection of
migration operations (for example, rename, add/drop/alter column, constraint,
identity/default/nullability, and data-copy operations); a missing full-schema
`semantics` value in that mode is intentional, not a skipped validation.

At the DBIR-diff-to-PostgreSQL boundary, exact ChangeSet content remains the
DBIR-diff artifact and target identity. A separate PostgreSQL-routing identity
normalizes only DBIR-owned logical/physical table, column, and derived SQL
identifier choices under `metadata.db`. All change kinds, entity identities,
versions, structure, data types, defaults, constraints, dispositions,
destructiveness, dependency context, and non-SQL metadata remain semantic.
PostgreSQL semantic comparison applies the corresponding identifier-normalized
projection while retaining its exact AST projection as evidence. Thus one
representative provider invocation serves name-only variants without weakening
the exact DBIR name assertions or losing originating provenance.

A Layer adapter translates production outcomes; it does not recreate product
validation or transformation behavior.

### Product Expectations

Domain-specific Atomic Expectations live beside their product Layer adapters.
They evaluate immutable typed contexts and never invoke production code.

## Transition and Evidence Model

### Product Result

| Kind | Meaning | Target |
|---|---|---|
| `TARGET` | Production created the Layer's downstream artifact. | Required |
| `REJECTION` | Production deliberately rejected the input. | Forbidden |
| `NO_TARGET` | Production succeeded but no downstream artifact applies. | Forbidden |
| `ERROR` | Production failed unexpectedly. | Forbidden |

Initial output cardinality is zero-or-one target.

### Typed Layer Observation

A typed Observation contains the product result, typed target when present,
native artifacts, native diagnostics, and product-specific immutable evidence.
An execution-attempt envelope adds deterministic attempt ID, case ID, Layer ID,
predecessor identity, immutable input evidence, and canonical projections.

### Qualified Test and Expectation

The execution model receives a `QualifiedTestDeclaration` whose
`ExpectedOutcome` was compiled for one suite, Test, qualified Scenario group,
and canonical
case. The framework first compares expected and actual product result. Mismatch
fails the Test and records blocked Expectation evaluation. A matching kind
evaluates the optional root Expectation; no root means result-kind-only
verification.

`AtomicExpectation` is an abstract typed immutable contract. A
`CompositeExpectation` has explicit `ALL` or `ANY`, a non-empty ordered child
set, and deterministic identity. All children evaluate without short circuiting.

Expectation outcomes are `PASSED`, `FAILED`, or `ERROR`; any child error makes
the Composite result an error. Child evidence is always retained, while a
successful `ANY` does not promote failed-alternative diagnostics to top-level
failure diagnostics.

### Test Evidence

Test evidence retains suite/test identity, attempt and case identity,
Scenario-group and authoring provenance, expected/actual product result, pass/fail,
Expectation evaluation state, complete Expectation result tree, and
diagnostics. There is no skipped outcome, query, disposition, or Test-owned
propagation flag.

### Observable and Propagation

The framework Observable is the admitted downstream target. It exists only when
a child route requires the case, production returned `TARGET`, and every
applicable Test passed. No applicable Test is a vacuous pass only for transit.

Observable identity includes explicit target content identity, case, Layer, and
predecessor lineage. It never uses `repr` or mutable object identity. Multiple
case Observables may therefore remain as provenance records while their equal
target content converges to one child product invocation.

Expected rejection/no-target is successful terminal evidence. A failure or
error blocks only the affected case. Missing output is recorded at the first
broken immediate route edge for every affected requesting suite.

## Authoritative Run Record

`ExecutionRunRecord` is an immutable, self-contained evidence graph containing:

- platform, graph, configuration, plan, and run identities;
- entity catalogs/bases, Orthogonal Sets, Scenario Spaces, original Scenarios,
  and ScenarioRequests;
- derived Input Spaces, compositions, canonical cases, and deduplication paths;
- compiled Suite/Test/QualifiedTest declarations, ScenarioTestCase projections,
  and pytest authoring/node provenance;
- route obligations and explicit final route outcomes;
- Layer attempts, typed Observations, Test/Expectation evidence, and Observables;
- native/canonical diagnostics and artifacts;
- deterministic statistics and overall outcome.

Overall success requires every route obligation to resolve successfully, all
applicable Tests to pass, no product error, and no missing required output.

All canonical evidence is immutable and content-addressed. Wall-clock timing is
excluded. Optional telemetry, persistence, and cross-run caching remain outside
the authoritative model.

## Reporting

`ExecutionReport` is an immutable deterministic projection over one Run Record.
It supports whole-run, suite, Input Space, Scenario, case, Layer, Test,
qualified pytest-item, and Expectation views without mutating or omitting the
authoritative evidence.

Statistics distinguish requesting source paths from unique Execution Cases and
Layer attempts, making deduplication explicit.

`LayerReportPublisher` serializes one JSON-safe `ExecutionReport.for_layer(...)`
projection per configured Layer after the shared run completes. Native product
values are not serialized; reports retain their content identities, attempts,
distinct product-invocation identities, results, artifacts, diagnostics, Test
evidence, admitted Observables, route outcomes, and missing outputs. A run
manifest summarizes all Layers and `LATEST.txt` identifies the current run.
Product artifacts may additionally expose immutable named text attachments for
human inspection. Attachment content has a stable content identity, while its
persisted path remains non-canonical. The publisher writes each attachment
under `artifacts/<layer>/<suite>/<test>/<parameter-id>/` and the manifest maps
it back to the artifact, transition attempt, execution case, qualified Test,
ScenarioTestCase, and pytest parameter. Provider Layers own attachment content;
the framework owns only safe persistence and provenance indexing.
The publisher operates only within a dedicated directory named `test-reports`,
removes prior report artifacts, and preserves its freshly written `test-inputs`
child. Thus the report catalog cannot accumulate and cleanup cannot target a
broader path.

Each publication uses a non-canonical identifier of the form
`run-<UTC timestamp>-<canonical run digest>`. The UTC timestamp uses microsecond
precision without filesystem-unsafe punctuation. The manifest retains this as
`reportRunId`/`publishedAt` while retaining the deterministic `execution-run-*`
value as `runId`. Layer report envelopes carry the same publication metadata.
Before writing, the publisher removes every prior report-run directory and
pointer, preserves only `test-inputs`, and writes a new `LATEST.txt` pointer.

The manifest derives infrastructure assurance separately from product/Test
success. Route assurance is grouped by requested target Layer. For every target
it reconciles planned case IDs, the admitted Observable and child attempt at
each edge in the target path, target attempts, and final route outcomes. This
works for multiple simultaneous targets and branching because each target uses
only its own obligation case set. Case attempts, not converged product
invocations, are the reconciliation unit.

Diagnostic assurance is calculated per Layer attempt. It identifies rejections
and product errors without diagnostics, reconciles rejections to successful
expected-rejection outcomes, and groups diagnostic occurrences by result kind,
severity, and code. Aggregate diagnostic counts remain evidence-volume metrics,
not a substitute for per-attempt coverage. The manifest's `verified` flag
requires both authoritative run success and complete infrastructure assurance.

`ScenarioRunTelemetry` retains non-canonical monotonic-clock measurements for
pytest collection, the final selected-plan construction within collection,
input persistence, execution, individual Layer execution, and report
publication. At `pytest_sessionfinish`, the publisher updates only the
non-canonical manifest telemetry with complete pytest-session duration and the
remaining pytest/item-reporting duration not covered by the measured framework
phases. Telemetry is added only to persisted report envelopes and console
summaries. It is excluded from `ExecutionRunRecord`, `ExecutionStatistics`,
`runId`, `reportId`, and every canonical identity.

## Pytest Adapter Components

### Scenario Pytest Plugin

`ScenarioPytestPlugin` is the only pytest-dependent architectural component. It
discovers classes decorated with `@scenario_suite` and methods decorated with
`@scenario_test`, passes their descriptors to `AuthoringCompiler`, and
parameterizes the decorated pytest method once per `QualifiedTestDeclaration`.

The plugin is a thin orchestrating adapter. It owns no generation, composition,
expectation, execution, or assertion rules; it delegates those responsibilities
to the compilers, planner, engine, Run Record, and item renderer.

It preserves pytest module/class/test selection and supported marks where those
do not alter product semantics. The initial contract does not inject arbitrary
pytest fixtures into expectation builders; the only builder input is
`ScenarioTestCase`.

### Authoring Discovery and Compilation Flow

Product tests require no manual framework registration:

1. Pytest imports the product test module normally.
2. `@scenario_suite` attaches one immutable `SuiteAuthoringDescriptor` to the
   Python class; `@scenario_test` attaches one immutable
   `TestAuthoringDescriptor` to each selected method. Decorators do not mutate a
   process-global registry.
3. `ScenarioPytestPlugin` recognizes those attached descriptors during pytest
   collection, passes them to `AuthoringCompiler`, and owns parametrization so
   the decorated method has exactly one ordinary pytest `Function` item per
   qualified case without duplicate collection.
4. `ExecutionPlanner` resolves the referenced Layer/Orthogonal Sets, generates
   Scenario Spaces, and composes/deduplicates complete cases.
5. `QualifiedTestCompiler` constructs one `ScenarioTestCase` per qualified
   source path and invokes the corresponding test method to compile its
   `ExpectedOutcome`.
6. The plugin creates one pytest parameter per resulting
   `QualifiedTestDeclaration`; `ScenarioPytestItem` is the framework-owned
   evidence renderer used by that ordinary pytest item.
7. After ordinary pytest selection/deselection, `ScenarioRunSession` executes
   the selected immutable framework plan once. Each collected item reads and
   reports its exact Test evidence.

The suite's declared Layer reference is therefore the entry point into the
framework execution graph. Product test modules do not call the planner or
engine directly.

### Scenario Pytest Item

Each parametrized pytest item has one stable node ID projected from authoring
provenance and canonical qualified-case identity:

```text
tests/schema/object/test_schema_validation.py
  ::TestObjectSchemaValidation
  ::test_schema_validation[qualified-case-label]
```

`ScenarioPytestItem` owns only the exact evidence-to-assertion projection used
by that parameter. It never invokes a product transition or returns a Layer
result.

### Scenario Run Session

`ScenarioRunSession` is a pytest-session-scoped adapter service. After pytest
deselection, it receives all selected scenario-item keys, derives the selected
immutable plan, invokes the Execution Engine once lazily before the first
selected scenario item reports, and caches the resulting immutable Run Record.
All remaining items read their evidence from that record. If no scenario item
is selected, production is not invoked.

The session service is shared infrastructure, not cross-test state: pytest
items neither produce nor consume one another's return values. Ordinary pytest
tests may coexist with scenario items.

After execution, the session delegates the immutable Run Record to
`LayerReportPublisher`. Normal captured pytest runs remain quiet. When pytest
capture is explicitly disabled through `-s` or `--capture=no`, the publisher
also prints one concise summary line per Layer and the persisted JSON location.

Distributed `xdist` execution is rejected explicitly in the initial adapter
unless only one worker owns the scenario run. Coordinated cross-worker execution
requires a separately approved design.

### Persisted Input Inspection

Before the selected shared run executes, `ScenarioRunSession` delegates its
selected immutable plan to `ScenarioInputWriter`. The writer creates one
content-derived plan directory under `output/test-reports/test-inputs`. Its
directory shape
mirrors pytest identity as `class/method/parameter-id`, so a node such as
`TestPropertySchemaValidation::test_schema_validation[case-id]` resolves
directly to its input directory. Each case retains pretty-printed native product
documents plus `_case.json` metadata describing the full pytest node ID, exact
Representative Value selections including scalar presence, and compiled
expected result. A plan manifest,
`pytest-node-map.json`, and `LATEST.txt` pointer make the output browsable.
These files are a non-authoritative human projection: their paths and formatting
never enter canonical identity or Run Record evidence, and collection-only runs
do not write them. Before an executed run writes its catalog, the writer removes
the prior dedicated `test-inputs` directory; cleanup refuses any output root not
explicitly named `test-inputs`. Thus only the latest run remains. Failed pytest
assertions include the persisted input path.

### Persisted Layer Reports

After an executed scenario run, the pytest adapter writes
`output/test-reports/run-<content-id>/manifest.json` and one
`layers/<layer-id>.json` projection per configured Layer. `LATEST.txt` points to
that run. Attempt counts retain case evidence while product-invocation counts
show convergence by input content. As with persisted inputs, these files are
non-authoritative human projections and the prior dedicated catalog is removed
before publication. Each run manifest links to the colocated current input plan
through a path such as `../test-inputs/plan-<content-id>`.

### Incremental DBIR State Boundary

DBIR diff accepts either the established bootstrap `DatabaseDBIR` target or an
frozen-envelope `DBIRStatePair` containing complete old/current databases and their
source/target versions. Diff output is a `DBIRDiffOutput` containing both that
pair and the validated semantic `ChangeSet`. The exact target/artifact identity
includes both states and the changes. Bootstrap retains the name-normalized
ChangeSet routing identity accepted through D-196; incremental routing also
includes the normalized old/current state envelope because that context can
affect provider planning and generation.

PostgreSQL receives the whole diff output. It validates the current DBIR,
instantiates migration generation against the old DBIR, and builds dependency
topology from the union of old/current objects and association edges. Bootstrap
generation retains its existing current-state provider context. Generated SQL
is parsed and projected into provider-owned migration operations such as table,
column, constraint, identity/default/nullability, and data-copy actions. Tests
compare these AST-derived operations rather than formatting or per-scenario SQL
snapshots.

Incremental Object/Property coverage is deliberately bounded to 18 standalone
change units and seven dependent/supersession groups. It executes every unit,
all 300 unordered pairs across the 25 units, and one all-standalone-changes case
for 326 migration cases. Each unit occupies an independent object when combined,
while group cases share one entity where precedence or co-operation is the
behavior under test. Expanding the same matrix across all 43 currently visible
entity change classes would create 903 pairs before groups; association, unique,
index, check, and sequence initiatives therefore own separately reviewed
matrices rather than inheriting this cross-product implicitly.

## Deterministic Identity Hierarchy

| Identity | Canonical inputs |
|---|---|
| Representative Value | normalized data, presence, validity, source identity |
| Scenario | ordered Binding/value assignment identities |
| Scenario Request | qualified Layer, suite, set, space, Scenario identity |
| Complete Input | canonical named-document content |
| Execution Case | complete-input content identity |
| Route | case, target Layer, requesting suites, ancestor path |
| Attempt | case and Layer |
| Product invocation | Layer and exact input-content identity, or an explicitly declared routing-equivalence identity |
| Typed Observation | attempt and canonical product result evidence |
| Observable | case, Layer, predecessor, target content identity |
| Expectation | type, ID, canonical configuration, child identities |
| Expected Outcome | expected result kind and optional root Expectation identity |
| Qualified Test | suite, Test, Scenario-group qualification, case, Expected Outcome |
| Test Evidence | attempt, qualified suite/test/Scenario-group/case, result/Expectation evidence |
| Run | platform version, graph identity, canonical plan identity |

No identity uses timestamps, UUIDs, encounter ordinals, memory addresses, raw
`repr`, or generated entity values.

Pytest node IDs and source locations are deterministic report projections. They
do not replace canonical framework identities.

## Class Responsibility Summary

| Class/component | Boundary | Responsibility |
|---|---|---|
| Product pytest suite class | Product authoring | Groups one verification concern, Layer reference, Orthogonal Sets, one Scenario-Space composition strategy, and test methods. |
| `SuiteAuthoringDescriptor` | Public authoring metadata | Captures suite ID, Layer, Orthogonal Sets, optional required composition strategy, and source provenance. |
| `TestAuthoringDescriptor` | Public authoring metadata | Captures Test ID, builder, and source provenance. |
| `ScenarioTestCase` | Public immutable builder input | Projects one qualified Scenario/composition path and its canonical complete input into a pytest parameter. |
| `ExpectedOutcome` | Public immutable builder output | Declares expected product result and optional root Expectation. |
| `AuthoringCompiler` | Framework declaration compilation | Validates pytest-facing metadata and emits suite/Test declarations only. |
| `SuiteDeclaration` | Internal plan model | Represents one compiled product suite bound to one Layer. |
| `TestDeclaration` | Transient internal compilation model | Carries one authored ScenarioTestCase-to-ExpectedOutcome builder until qualified Tests are compiled. |
| `QualifiedTestCompiler` | Framework qualified compilation | Builds ScenarioTestCases and compiles one ExpectedOutcome per applicable source path after case planning. |
| `QualifiedTestDeclaration` | Final internal plan model | Binds one authored Test/ScenarioTestCase and concrete ExpectedOutcome to one canonical case and Layer. |
| `ExecutionPlanner` | Framework planning | Generates spaces, composes/deduplicates cases, routes them, and freezes the plan. |
| `ExecutionEngine` | Framework execution | Executes production once, evaluates compiled Tests, and propagates targets. |
| `ScenarioPytestPlugin` | Pytest adapter | Discovers authoring and parameterizes stable ordinary pytest items. |
| `ScenarioRunSession` | Pytest adapter | Executes one selected shared plan and owns the immutable session Run Record. |
| `ScenarioPytestItem` | Pytest adapter/reporting | Maps one qualified Test evidence record to pytest pass/fail. |

## Initial Product Configuration

The external ZotCode verification consumer declares Object and Property entity
catalogs/bases, Orthogonal Sets, curated values, Scenario-Space composition,
adapters, concrete Layers, pytest suite/test authoring, Expectations, and report
views.

The Schema proof uses this source organization:

```text
tests/schema/object/test_schema_validation.py
    TestObjectSchemaValidation -> SchemaLayer

tests/schema/property/test_schema_validation.py
    TestPropertySchemaValidation -> SchemaLayer
```

Both are independent Test Suites referencing the same Layer. Each declares its
Orthogonal Sets directly and may contain multiple test methods. No public
`SchemaValidTestSuite` or `SchemaInvalidTestSuite` remains after migration.

The required Layer order is:

```text
Schema -> APPIR -> DBIR -> DBIR diff -> PostgreSQL
```

Every Layer consumes the prior admitted Observable. Root production runs once
per canonical case; child production runs once per distinct admitted parent
target content, with case-specific evidence fan-out.

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Cartesian growth | Explicit strategies; defer optimization until measured. |
| Duplicate product execution | Global complete-input case deduplication plus child-layer convergence by parent target-content identity. |
| Lost source provenance | Explicit ScenarioRequest and composition-source edges. |
| Product identity tests corrupt grouping | Group by stable catalog entity ID; treat output ID/name as product data. |
| Ambiguous placement | Mandatory composition target and explicit owner-relative registry. |
| One Test repeats product work | Layer invokes production once; Tests share typed Observation. |
| Pytest collection repeats product work per item | `ScenarioRunSession` executes one selected plan; items only project evidence. |
| Multiple Scenario Spaces compose unintentionally | More than one space requires an explicit Cartesian or pairwise strategy; no default is inferred. |
| Case-specific builders become runtime predicates | Immutable context, declarative `ExpectedOutcome`, and pre-execution compilation. |
| Multiple suites targeting one Layer duplicate attempts | Global canonical case/Layer deduplication with qualified Test evidence fan-out. |
| Pytest node IDs drift into semantic identity | Treat node IDs as source/report projections only. |
| Builder fixtures introduce mutable state | Initial builders accept only `ScenarioTestCase`; arbitrary fixtures are unsupported. |
| Parallel workers create competing Run Records | Explicitly reject unsupported `xdist` execution. |
| Mutable or nondeterministic evidence | Canonical immutable projections and content identities. |
| Expectation evaluator defects are hidden | Explicit `ERROR` outcome with error dominance in composites. |
| Runtime timing breaks reproducibility | Keep telemetry outside canonical verification evidence. |
| Parallel legacy semantics survive | Remove the Scenario-direct/legacy Observable pipeline during correction batches. |

## Architectural Assumptions and Unknowns

### Assumptions

- Product verification suite classes have no constructor-dependent state; all
  semantic configuration is immutable decorator/descriptor data.
- Expectation builders are deterministic functions of `ScenarioTestCase`.
- Pytest deselection defines the selected verification plan for that session.
- Framework unit tests may construct compiled internal models directly, while
  product consumers use pytest-native authoring.

### Classified Unknowns

| Unknown | Importance | Resolution | Architecture treatment |
|---|---|---|---|
| Final decorator package/module names | Important | Resolved in planning API work item | Preserve the `scenario_suite` / `scenario_test` conceptual interfaces; naming may receive a class-wise API review before implementation. |
| Exact pytest hook implementation | Important | Resolved in WI-0031 | Standard `pytest_generate_tests` parametrization preserves native pytest class/method selection; framework `ScenarioPytestItem` projects evidence without subclassing pytest's item type. |
| Mixed ordering with ordinary pytest items | Important | Assumed | Lazy session execution on the first selected scenario item avoids imposing global item order. |
| `xdist` coordination | Optional | Deferred | Reject unsupported distributed scenario execution in the initial release. |

No critical architectural unknown remains.

## Implementation Boundaries and Migration

1. Add public authoring values/descriptors, declaration compilation, and
   qualified-Test compilation models without changing production Layer behavior.
2. Extend ScenarioRequest, planning, identities, and evidence with pytest-authored
   suite/Test and qualified Scenario-group provenance.
3. Compile `ExpectedOutcome` per qualified canonical case before execution.
4. Add the isolated pytest plugin/item/session adapter.
5. Migrate Object and Property Schema pytest modules into separate product suite
   classes referencing the shared Schema Layer.
6. Remove transitional valid/invalid suite classes and direct public product
   construction of low-level Test Suite/Test models.
7. Verify one transition per canonical case/Layer, independent Test evidence,
   downstream routing, stable pytest selection, and report determinism.
8. Stop for review before resuming APPIR.

Implementation must be split into separately reviewed Work Items by Milestone
Plan v2.9. Architecture approval alone does not authorize source changes.

## Supersession and Approval

Architecture v1.7 through v2.5 records the discovery history through the initial
M7 implementation. RD-027 Batches 1 through 6 and RD-028 supersede conflicting
contracts in those revisions.

Architecture v3.0 was approved by the Founder on 2026-08-09 through RD-029.

Architecture v3.1 incorporates Requirements v1.3 and the RD-040 pytest-native
authoring correction. RD-042 retains the established Orthogonal Set -> Scenario
Space -> Test Suite Input Space terminology, removes the unnecessary internal
input-source abstraction, and makes root-only complete-input entry followed by
Observable-only propagation explicit. The Founder authorized reasonable
remaining in-scope decisions and approved Architecture v3.1 on 2026-08-10
through RD-042.

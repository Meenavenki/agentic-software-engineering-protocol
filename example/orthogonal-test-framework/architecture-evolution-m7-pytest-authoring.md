# Architecture Evolution Report - Pytest-Native Scenario Verification Authoring

## Document Information

| Field | Value |
|---|---|
| Document | Architecture Evolution Report |
| Initiative | Orthogonal Test Framework |
| Version | 0.1.0 |
| Status | Approved |
| Owner | Founder |
| Updated By | Software Architect |
| Last Updated | 2026-08-10 |
| Current Stage | Architecture Evolution |
| Related Artifacts | `requirements.md` v1.0, `architecture.md` v3.0, `milestone-plan.md` v2.8, RD-039/RD-040, D-120 through D-124 |

## Trigger

RD-039 class-wise Schema review established that the current public
`TestSuite(...)` and `Test(...)` construction model does not provide the
intended developer experience. The desired authoring model maps naturally to
pytest:

- a product Test Suite maps to a pytest module or class;
- a framework Test maps to a pytest test function/method;
- qualified Scenario/case inputs map to pytest parameters;
- the Test declares the expected outcome for each qualified case; and
- successful Layer targets continue through the product pipeline.

The first attempted correction separated valid and invalid Schema suite classes.
Founder review clarified that validity is an input partition, not the product
suite boundary. Object Schema Validation and Property Schema Validation are the
coherent suite boundaries represented by the existing pytest modules.

## Existing Evidence

- The repository has no Orthogonal Test Framework pytest plugin or collection
  adapter.
- `tests/test_validation.py` contains an unrelated legacy
  `pytest_generate_tests` hook over `manifest.json`; it is not usable as the
  framework architecture and currently belongs to the wider pre-existing
  collection-failure surface.
- The framework planner currently requires explicit immutable `TestSuite` and
  `Test` instances before Scenario generation and execution.
- `TestSuite` owns one derived Input Space. Multiple Orthogonal Sets within one
  suite compose; they do not represent independent union inputs.
- `Test` currently owns one static expected transition kind and at most one
  static root Expectation.
- The engine invokes each canonical case/Layer transition once, evaluates all
  applicable Tests over the shared Observation, and alone admits successful
  targets downstream.
- The Run Record and reports require stable suite/test/case identities and
  structured evidence independent of pytest process state.

## Architectural Classification

This is a significant architectural correction to the authoring, planning, and
pytest-reporting boundaries. It is not a Schema-only refactor.

The approved execution semantics remain valid and shall not be weakened.

## Architectural Principles

### Pytest-Native Authoring

Developers author verification using pytest-recognizable classes and test
methods. Low-level internal suite/test constructors are not the primary product
API.

### Compiled Internal Models

Pytest-facing declarations compile into immutable internal engineering models
before production execution. Planning, execution, evidence, and reporting
consume only the compiled models.

### Framework-Authoritative Execution

Pytest items never pass values to other pytest items. They do not invoke a
Layer transition independently and do not own pipeline state.

The framework engine remains responsible for:

- once-per-run canonical case/Layer execution;
- Test evaluation;
- target admission;
- downstream routing;
- route outcomes; and
- the authoritative Run Record.

### Structured Assertions

Ordinary Python `assert` statements and arbitrary predicates shall not become
the authoritative Test configuration. A Test authoring method builds one
immutable expected-outcome declaration for its qualified case. The engine
evaluates that declaration against the shared Observation and produces
structured evidence. The pytest adapter reports that evidence as pass/fail.

### Deterministic Compilation

Equivalent authoring declarations, qualified inputs, platform version, and
source version shall compile to equivalent internal declarations and identities.
Expectation builders receive only immutable qualified-case context and cannot
invoke production.

## Proposed Developer Experience

The exact names remain subject to API review. The intended shape is:

```python
@scenario_suite(
    id="object-schema-validation",
    layer=object_schema_layer,
    inputs=object_schema_partitions,
)
class TestObjectSchemaValidation:

    @scenario_test
    def test_schema_validation(self, case):
        if case.expected_valid:
            return case.expect(
                result=TARGET,
                expectation=NoSchemaIssues(),
            )
        return case.expect(
            result=REJECTION,
            expectation=HasSchemaIssue("schema_validation_error"),
        )
```

The method is pytest-recognizable authoring syntax. Its return value is a
declarative `ExpectedOutcome`, not a Layer target and not cross-test state.

The pytest adapter presents one stable item per compiled
`(suite, test, qualified case)`:

```text
tests/schema/object/test_schema_validation.py
  ::TestObjectSchemaValidation
  ::test_schema_validation[qualified-case-id]
```

## Authoring Model

### Scenario Suite Declaration

A suite declaration owns:

- stable suite ID;
- one Layer declaration/reference;
- one or more independent input partitions;
- zero or more explicit composition groups;
- ordered scenario-test declarations; and
- pytest source/module/class provenance.

Object and Property Schema validation remain separate authoring suites even
though they reference the same Schema Layer.

### Input Partition

An input partition owns:

- one Orthogonal Set reference or one explicit composition group;
- provider filters such as validity/category;
- stable partition ID; and
- optional human-readable pytest parameter labels.

Independent partitions have union semantics. Composition occurs only inside an
explicit composition group. This prevents a pytest suite containing many
Orthogonal Sets from accidentally creating a Cartesian product.

### Scenario Test Declaration

A scenario-test declaration owns:

- stable test ID derived from explicit configuration and source provenance;
- an expectation-builder reference;
- pytest function/method provenance; and
- optional marks/metadata that do not alter product semantics.

The builder accepts immutable qualified-case context and returns exactly one
`ExpectedOutcome` containing:

- expected `TARGET`, `REJECTION`, or `NO_TARGET` result; and
- zero or one immutable root Expectation.

The builder cannot access the live Layer implementation or invoke production.
Builder exceptions and missing/multiple declarations are planning errors.

## Compiled Internal Model

The public authoring surface compiles into internal models. Names are proposed
for clarity and may replace or internalize the existing classes:

```text
SuiteDeclaration
    id
    layer_id
    input_partitions
    tests
    source_provenance

TestDeclaration
    id
    expectation_builder_id
    source_provenance

QualifiedTestDeclaration
    suite_id
    test_id
    execution_case_id
    scenario_requests
    expected_outcome
```

Compilation occurs after Scenario generation and canonical case composition but
before production execution, because the expected outcome may depend on the
qualified Scenario/case.

Equivalent qualified sources deduplicated to one canonical case shall compile
to one compatible expected outcome per qualified suite/test/case. Conflicting
outcomes for the same qualified suite/test/case are planning errors and shall
not reach execution.

The existing `TestSuite` and `Test` semantics may be reused internally during
migration, but application authors shall not construct them directly once the
pytest-native API is established.

## Planning Flow

```text
pytest suite/test discovery
        |
        v
authoring declaration validation
        |
        v
Orthogonal Set resolution and Scenario generation
        |
        v
independent partition/composition planning
        |
        v
complete-input composition and case deduplication
        |
        v
qualified expectation compilation
        |
        v
immutable Execution Plan
```

Every Scenario remains qualified by Layer, suite, partition/set/space, and
source identity. Pytest parameter IDs are projections of this authoritative
identity rather than new execution identities.

## Execution and Result Propagation

The execution engine consumes the compiled plan and invokes each routed
canonical case/Layer once.

For every applicable `QualifiedTestDeclaration`, the engine:

1. compares the actual product result with the compiled expected result;
2. evaluates the compiled root Expectation when applicable;
3. records structured Test/Expectation evidence; and
4. contributes pass/fail to target admission.

Only the engine passes a successful Layer target downstream. A pytest test
return value never becomes a Layer result.

Expected rejection/no-target remains successful terminal evidence. A target is
admitted only when downstream is required and every applicable compiled Test
passes.

## Pytest Adapter

A dedicated adapter/plugin shall:

- discover decorated scenario-suite classes and scenario-test methods;
- compile stable pytest items from qualified test declarations;
- execute or obtain one shared framework Run Record for the selected plan;
- map each pytest item to its exact structured Test evidence;
- render stable failure diagnostics and child Expectation evidence;
- preserve native pytest selection by module/class/test where practical; and
- never invoke production once per pytest item.

Initial adapter scope excludes distributed `xdist` coordination. Parallel
workers may be rejected explicitly until one authoritative cross-worker run can
be guaranteed. Ordinary repeated reporting within one process shall reuse the
same immutable Run Record.

## Reporting

The Run Record remains authoritative. Pytest outcomes are report projections.

Reports shall retain both:

- authoring provenance: pytest module, class, method, suite, Test, parameter ID;
- execution provenance: ScenarioRequests, canonical case, Layer attempt,
  Observation, expected outcome, Expectation tree, and route result.

## Validation Rules

Before execution, validation shall reject:

- duplicate suite/test/partition IDs;
- suites without a Layer, input partition, or Test;
- empty generated partitions;
- implicit composition of independent partitions;
- expectation builders that return no or multiple outcomes;
- non-`ExpectedOutcome` builder results;
- builder attempts to access production execution;
- conflicting expected outcomes after canonical case deduplication; and
- pytest item identities that cannot map uniquely to Test evidence.

## Migration

Migration shall be incremental and reviewable:

1. Freeze current Schema implementation at RD-039.
2. Introduce authoring descriptors and immutable compiled declaration models.
3. Extend planning to compile per-qualified-case expected outcomes.
4. Introduce the pytest adapter and stable evidence-to-item mapping.
5. Migrate Object Schema and Property Schema pytest modules as the first
   consumer proof.
6. Remove the transitional `SchemaValidTestSuite` and
   `SchemaInvalidTestSuite` public classes.
7. Re-run focused and cumulative verification and stop for review.
8. Resume APPIR only after the pytest-native Schema proof is accepted.

No compatibility layer for direct public `TestSuite(...)`/`Test(...)`
construction is required unless explicitly approved. Framework unit tests may
construct internal models directly when testing the internal contracts.

## Required Requirement Revisions

Requirements v1.0 remains authoritative until revision approval. A proposed
v1.1 shall clarify:

- pytest-native suite/test authoring and compiled internal declarations;
- independent input partitions within one authoring suite;
- per-qualified-case expected-outcome compilation;
- framework-authoritative Layer execution and propagation;
- pytest as a deterministic evidence-reporting adapter; and
- preservation of once-per-case/Layer execution and structured evidence.

FR 26 through FR 33 require wording changes. Their semantic guarantees remain;
the static public `Test` declaration boundary changes.

## Required Architecture Revisions

Architecture v3.1 shall replace the public inline Test Suite/Test authoring
sections with:

- pytest-native authoring components;
- authoring compiler;
- independent input partitions;
- qualified Test declarations;
- pytest adapter/report projection; and
- explicit engine ownership of result propagation.

## Required Planning Revisions

After architecture approval, Milestone Plan v2.9 should introduce separate
reviewed work items for:

1. authoring and compilation models;
2. qualified-case Test planning/execution;
3. pytest adapter and stable reporting;
4. Object/Property Schema migration and transitional class removal; and
5. focused/cumulative verification and RD-039 resubmission.

APPIR remains blocked until those corrections are accepted.

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Pytest becomes a stateful pipeline | Engine alone owns execution and propagation. |
| One pytest item repeats production | Items project shared Run Record evidence. |
| Authoring callback becomes arbitrary predicate | Callback only compiles immutable ExpectedOutcome from immutable qualified context. |
| Dynamic expectations become nondeterministic | Canonical compiled outputs, declaration validation, and deterministic replay verification. |
| Independent spaces accidentally compose | Explicit partition union; composition requires a declared group. |
| Case dedup hides conflicting expectations | Reject conflicts during qualified Test compilation. |
| Pytest IDs redefine evidence identity | IDs are projections of canonical framework identities. |
| Parallel pytest workers duplicate the run | Explicitly defer/reject xdist until coordinated execution exists. |
| API simplification leaks pytest into core | Adapter/compiler boundary keeps planner, engine, evidence, and reports pytest-independent. |

## Technical Debt Assessment

- The current public `TestSuite`/`Test` construction model is superseded in
  principle but remains active until approved migration completes.
- The RD-039 `SchemaValidTestSuite` / `SchemaInvalidTestSuite` correction is
  transitional and shall not progress to acceptance before this evolution is
  resolved.
- The unrelated legacy `tests/test_validation.py` dynamic manifest hook is not
  reused and remains outside this evolution.
- Distributed pytest execution remains deferred.

## Recommendation

Approve the pytest-native authoring direction and authorize preparation of:

- Requirements v1.1;
- Architecture v3.1;
- Milestone Plan v2.9; and
- independently reviewed implementation Work Items.

Implementation shall remain frozen until those governed artifacts are approved.

## Founder Review

Approved by the Founder on 2026-08-10 through RD-040. The approval authorizes
preparation of Requirements v1.1, Architecture v3.1, Milestone Plan v2.9, and
replacement Work Items; implementation remains subject to those approval gates.

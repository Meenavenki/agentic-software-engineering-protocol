# Requirements Specification

## Document Information

| Field | Value |
|---|---|
| Document | Requirements Specification |
| Initiative | Orthogonal Test Framework |
| Version | 1.3.5 |
| Status | Approved |
| Owner | Founder |
| Updated By | Requirements Analyst |
| Last Updated | 2026-08-11 |
| Current Stage | Milestone Execution |
| Related Artifacts | `architecture-evolution-m7-pytest-authoring.md` v0.1.0, `review-discussions.md` RD-040 through RD-045, `decision-log.md` D-122 through D-174 |

## Initiative Objective

Provide a systematic, scalable, maintainable, deterministic, and domain-agnostic
framework for validating software transformation pipelines. Top-level input
models are the single source of truth for Scenario Generation. The framework
generates representative Scenarios once, composes them into complete production
inputs, executes each distinct canonical Layer input once, evaluates shared
typed Observations, and reports reproducible verification evidence across
arbitrary architectural boundaries. Equivalent outputs converge before the
next Layer without losing their originating case provenance.

## Background

ZotCode establishes confidence in platform correctness through Scenario
Verification. The Orthogonal Test Framework supplies the reusable verification
capability needed to test transformations, validators, generators, and providers
without coupling the framework core to a product domain.

The existing implementation is recovery evidence. Requirements v1.0 captured
the accepted generation, planning, execution, evidence, and Expectation
corrections. RD-040 subsequently approved a public authoring correction after
Schema review showed that direct `TestSuite(...)` and `Test(...)` construction
did not provide the intended pytest developer experience. This revision retains
the accepted execution semantics while replacing that public authoring boundary.

## Problem Statement

ZotCode requires a domain-agnostic verification framework that systematically
generates representative scenarios, constructs complete production inputs,
deduplicates equivalent work, executes real product transitions once, evaluates
reusable expectations over shared typed evidence, and produces deterministic,
fully traceable reports.

## Core Principles

- Top-level input models are the exclusive source of Scenario Generation.
- Value production, Scenario Generation, product composition, execution, Test
  evaluation, and reporting are separate responsibilities.
- Scenarios describe moving input parts; product execution always receives a
  complete production-shaped input.
- Equivalent complete product inputs execute once per required Layer in one run.
- Case-distinct parent Observables with equal target content invoke the next
  product transition once; each originating case retains its own attempt, Test,
  route, and provenance evidence over the shared Observation.
- Product results, Test outcomes, and admitted downstream Observables are
  independent concepts.
- Every provenance path remains traceable even when execution is deduplicated.
- Providers and product adapters preserve framework semantics without placing
  product concepts in framework core.
- Canonical verification evidence is immutable and deterministic.
- Pytest classes and methods are the product-verification authoring surface;
  compiled framework declarations are internal execution models.
- Pytest items report authoritative framework evidence and never pass pipeline
  state between tests or independently repeat production execution.

## Current Execution Scope

Complete the framework through separately reviewed corrections and product
Layer batches. First prove the pytest-native authoring boundary through Object
and Property Schema validation. Then execute the configured verification spaces
through APPIR generation/validation, DBIR generation/validation, DBIR diff
generation/validation, and PostgreSQL provider Layers.

PostgreSQL v16 is the only database provider in this Initiative's execution,
verification, and acceptance scope. MySQL, MSSQL, SQLite, and all other
providers are deferred to separate future initiatives; defects or missing
coverage specific to those providers do not block this Initiative.

## Functional Requirements

1. The framework shall accept top-level input models and declared representative
   value sources, initially JSON schemas and curated value sets, before Scenario
   Generation begins.
2. Representative Values shall retain deterministic identity, data, categories,
   validity, and every source identifier. Valid and invalid values participate.
3. A Dimension shall contain one or more ordered structural Members and one
   mandatory shared `composition_target`. A Member declares schema identity,
   path, and scalar, object, or list shape.
4. A Dimension Binding shall declare `entity_id`, one explicit Value Provider,
   optional list Combination, category/validity filters, and exact member-value
   filters. It shall not contain an entity object, provider fallback, or
   Representative Value/Scenario identity filter.
5. Providers shall apply category and validity filters. Exact member-value
   filtering shall occur after normalized provider output. Providers shall not
   determine cross-Dimension compatibility.
6. A single scalar/object Member shall pass one provider value through after
   shape validation. A single list Member shall use `CompleteListCombination` or
   `SubsetCombination`. A multi-member Dimension shall consume one complete
   curated object atomically and shall not compose between Members.
7. `SubsetCombination` shall support every non-empty cardinality when unbounded,
   bounded `nC1..nCk`, optional `nCn`, and optional `nC0`, without duplicate
   full-set candidates.
8. An Orthogonal Set shall own ordered Bindings, an entity catalog, and its
   Dimension-composition strategy. It shall inherit parent declarations
   deterministically and reject cycles and conflicts while tolerating identical
   duplicates.
9. Each Entity Declaration shall contain a stable actual `id`, unique `name`,
   optional `parent_id`, and an entity-level base reference. Catalogs shall
   reject duplicate IDs/names, conflicting declarations, missing parents,
   cycles, and Bindings to undeclared entities.
10. Scenario Generation shall establish compatibility and combine Dimension
    candidate spaces, initially through exhaustive Cartesian composition. Each
    resolved Orthogonal Set shall produce exactly one deterministic Scenario
    Space containing finalized, already-filtered Scenarios.
11. A product Test Suite shall represent one coherent verification concern,
    declare exactly one Layer, and declare one or more Orthogonal Sets.
    Any Layer may be referenced by multiple product Test Suites; Object Schema
    Validation and Property Schema Validation are separate suites referencing
    the same Schema Layer. Each Orthogonal Set shall produce one Scenario Space.
    One Scenario Space forms the suite Input Space directly; multiple Scenario
    Spaces require one explicit Cartesian or pairwise composition strategy and
    together form exactly one suite Input Space. Validity remains
    Scenario/Representative Value metadata interpreted per Layer and does not
    define a suite.
12. Combined Scenario Spaces shall retain original Scenarios and reject any
    exact or parent/child overlap in the case-sensitive normalized address
    `(entity_id, composition_target, relative_member_path)`. One entity shall not
    resolve to multiple composition targets.
13. Planning shall retain an explicit `ScenarioRequest` edge from qualified
    `(layer_id, suite_id)` through Orthogonal Set and Scenario Space to each
    original Scenario identity and value.
14. Distinct effective Orthogonal Sets shall generate once per plan. Reused
    Scenarios shall receive multiple request edges rather than regeneration.
15. A product-owned Base Factory and Candidate Factory shall resolve the base
    reference declared by each root or child entity. Factories shall return
    fresh minimally valid product-shaped values and shall never generate entity
    identities.
16. A product-owned Entity Composition Registry shall resolve each mandatory
    composition target to owner, owner-relative path, cardinality, and schema.
    Placement shall never be inferred from schema traversal.
17. The Product Input Composer shall merge selected entity catalogs, group
    assignments by configured entity ID, process parents before children, apply
    Scenario values, and produce immutable complete production inputs with
    canonical provenance.
18. Omitted declared members in a complete multi-member value shall remove the
    baseline member; explicit `null` shall remain materialized; undeclared keys
    shall be configuration errors.
19. Scenarios may overwrite or remove composed entity IDs/names, including
    producing duplicates for negative verification. Catalog identity remains
    stable; product semantic validation belongs to production Schema/APPIR code.
20. The planner shall collect every authored Test Suite in the selected
    execution graph, derive exactly one Input Space from each suite's Scenario
    Spaces and composition strategy, compose complete inputs, and globally
    deduplicate equivalent complete product inputs by canonical content identity
    while retaining every requesting source path.
21. Every canonical Execution Case shall retain original Scenarios, entity/base
    provenance, requesting suites, composition paths, and a deterministic route
    to each target Layer.
22. The framework shall provide one generic validated execution graph. Planned
    execution is the only authoritative runtime path.
23. Within one execution run, each `(canonical execution case, Layer)` shall
    invoke the real production transition exactly once. All applicable Tests
    evaluate the same immutable typed Layer Observation.
24. Product results are `TARGET`, `REJECTION`, `NO_TARGET`, or `ERROR`.
    `TARGET` carries at most one downstream artifact in the initial model.
25. A concrete Layer shall return an immutable typed Observation. An immutable
    attempt envelope shall retain case, Layer, predecessor, input, result,
    diagnostics, artifacts, and deterministic identity.
26. The product authoring API shall map a pytest-recognizable class to one Test
    Suite and each decorated pytest-recognizable test method to one framework
    Test. Suite IDs shall be unique within a Layer, Test IDs unique within a
    suite, and each suite shall contain at least one Orthogonal Set and one Test.
27. Each Test shall be parameterized over every qualified case from its suite by
    default. Qualified cases derive from the Scenario groups selected by the
    suite Input Space. Arbitrary runtime predicates shall not determine Test
    applicability.
28. For each applicable qualified case, the Test authoring method shall build
    exactly one immutable expected outcome containing expected `TARGET`,
    `REJECTION`, or `NO_TARGET` and zero or one root Expectation. It shall use
    only immutable qualified-case context, shall not access live production
    execution, and shall not treat product `ERROR` as expected success.
29. A downstream Observable shall be admitted only when a child route requires
    it, production returned `TARGET`, and every applicable compiled Test passed.
    The execution engine alone shall admit and pass Layer targets downstream.
    No local Tests is a vacuous pass only for a transit case without a local
    requester.
30. A failed Test or `ERROR` shall block only its case at that Layer. Expected
    rejection/no-target shall be successful terminal evidence. Every first
    broken downstream edge shall be explicit missing-output evidence.
31. Atomic Expectations shall be typed, declarative, immutable, reusable, pure,
    product-owned where domain-specific, and free of arbitrary runtime predicate
    configuration. Case-specific expectation builders may select and configure
    these declarative Expectations from immutable qualified-case metadata.
    Composite Expectations shall support explicit `ALL` and `ANY` over
    non-empty ordered uniquely identified children.
32. Expectation outcomes are `PASSED`, `FAILED`, or `ERROR`. Every child shall
    evaluate; any child error shall make its Composite result an error. A
    transition mismatch shall block Expectation evaluation explicitly.
33. Expectation identity shall derive from type, ID, canonical configuration,
    and child identities. Results shall retain deterministic structured
    diagnostics, evidence metadata, and the complete ordered result tree. Test
    evidence shall independently retain expected/actual result, pass/fail,
    authoring provenance, qualified-case identity, and Expectation evidence.
34. The authoritative Execution Run Record shall retain the complete graph from
    configuration and original Scenarios through requests, cases, routes,
    attempts, typed Observations, Test/Expectation evidence, Observables,
    diagnostics, artifacts, route outcomes, and statistics.
35. All verification identities shall be deterministic and content-addressed;
    no timestamp, UUID, encounter ordinal, `repr`, memory identity, mutable
    state, or generated entity identity may influence canonical evidence.
36. Every route obligation shall have an explicit final outcome, and overall
    run success shall require all obligations successful, all applicable Tests
    passed, no product `ERROR`, and no missing required output.
37. Execution Reports shall be immutable deterministic projections of the Run
    Record and support whole-run, Test Suite, Input Space, Scenario, case, Layer,
    Test, qualified pytest item, and Expectation views without altering
    authoritative evidence.
38. Canonical statistics shall include Scenario, request, composition, unique
    case, Layer-attempt, Test pass/fail, Observable, and missing-output counts.
    Wall-clock timing is non-authoritative telemetry and excluded.
39. The initial consumer shall configure Object and Property single-valued
    spaces plus coupled Property `default`/`type`/`typeAttributes`, using curated
    manual values where compatibility requires complete structured records.
40. The configured proof shall execute deterministically through Schema, APPIR,
    DBIR, DBIR diff, and PostgreSQL production Layers without regenerating
    Scenarios or duplicating equivalent Layer transitions.
41. Pytest-facing authoring declarations shall compile into immutable internal
    suite, Test, and qualified-Test declarations before production execution.
    Planning, execution, evidence, and reporting shall consume the compiled
    declarations rather than depend directly on pytest runtime objects.
42. Equivalent authoring declarations and qualified cases shall compile to
    equivalent identities and expected outcomes. Missing, multiple, malformed,
    or conflicting expected outcomes shall fail planning before production
    execution.
43. A pytest adapter shall expose one stable parameterized item for each
    compiled `(suite, Test, qualified case)`, preserve module/class/test
    selection where practical, and map the item to exact structured Test
    evidence from one shared authoritative Execution Run Record.
44. Pytest item execution shall not independently invoke product transitions,
    own pipeline state, or pass Layer results to other pytest items. Test return
    values declare expected outcomes only; the framework engine owns Test
    evaluation, target admission, downstream routing, and route outcomes.
45. Product consumers shall not be required to construct public low-level
    `TestSuite` or `Test` execution models directly. Framework contract tests may
    construct internal compiled models where required to verify those models.
46. Suite Scenario Spaces, Input Spaces, complete-input composition, and
    canonical Execution Cases shall be derived once during planning. Complete
    Execution Cases shall enter execution only at the root Layer; no downstream
    Layer shall regenerate Scenarios, rebuild an Input Space, or recompose the
    original product input.
47. After the root attempt, a child Layer shall receive only an admitted
    Observable carrying its parent's successful target. Every Layer shall record
    its complete Observation, but only a required `TARGET` whose applicable
    Tests pass shall become a downstream Observable.
48. Before invoking a child Layer, admitted parent Observables shall converge by
    canonical target-content identity. The child product transition shall run
    once per distinct parent target while case-specific attempts, Expectations,
    route outcomes, and provenance remain independently traceable over the
    shared typed Observation.
49. Every executed shared pytest run shall publish one deterministic JSON report
    per configured Layer plus a run manifest and latest-run pointer. Reports
    shall distinguish case attempts from distinct product invocations, retain
    Test/result/Observable/route identities, replace the prior dedicated report
    catalog, and print concise Layer summaries only when pytest capture is
    disabled (including `pytest -s`).
50. Reported route assurance shall reconcile every requested target Layer by
    case identity from planned cases through each parent/child edge, admitted
    Observables, child attempts, and final outcomes. Runs targeting multiple
    Layers shall report each target path independently; product-invocation
    convergence shall not reduce case-flow counts.
51. Reported diagnostic assurance shall reconcile diagnostics per transition
    attempt rather than by aggregate inequality. Every rejection and product
    error shall identify whether it has diagnostics, every rejection shall
    reconcile to an expected-rejection outcome in a successful run, and the
    report shall retain result-kind, severity, and code breakdowns.
52. Reports shall include non-canonical wall-clock telemetry for collection,
    selected-plan construction, input persistence, total execution, each Layer
    execution, report publication, and the complete pytest session. Accounted
    framework phases and remaining pytest/item-reporting time shall be
    distinguishable. Timing shall not influence evidence, report, or run
    identities or verification success unless separately approved performance
    thresholds are configured.
53. Persisted product inputs and execution reports shall share one dedicated
    `test-reports` catalog. The current input catalog shall reside under its
    `test-inputs` child, every run manifest shall link to that catalog, and
    coordinated cleanup shall replace prior reports without deleting the
    freshly persisted inputs.
54. Each persisted report publication shall have a timezone-aware UTC-stamped
    report-run identifier containing the canonical run digest. The timestamp
    shall remain outside canonical execution/report identities. Publication
    shall retain exactly one report-run directory, update `LATEST.txt`, and
    preserve only the current colocated input catalog.

## Non-functional Requirements

- Equivalent models, providers, configuration, and platform version shall
  produce equivalent Scenarios, cases, identities, outcomes, and reports.
- Public contracts between generation, planning, product composition,
  execution, validation, expectations, evidence, and reporting shall be
  explicit and independently testable.
- The common authoring path shall read as ordinary maintainable pytest: one
  product concern per suite class, independently named test methods, and stable
  qualified-case parameter IDs.
- The framework core shall remain pytest-independent; pytest discovery and
  reporting shall be isolated behind an adapter/compiler boundary.
- Verification models and records shall be immutable or canonical immutable
  snapshots.
- Product-specific Layers, bases, composition, Expectations, and reports shall
  remain outside domain-agnostic framework core.
- No invalid engineering model shall reach execution; product-invalid values
  deliberately represented by Scenarios shall reach production validation.
- Design shall favor simple composable contracts over speculative optimization.
- Backward compatibility is not assumed unless explicitly approved.

## Assumptions and Unknowns

### Assumptions

- Pytest is the required authoring and reporting integration for the initial
  Object/Property proof; the authoritative execution engine remains reusable
  independently of pytest.
- A Test applies to all qualified cases from its suite Input Space.
- Expected outcomes can depend on immutable qualified Scenario/case metadata but
  never on mutable state or a production result that has already executed.

### Classified Unknowns

| Unknown | Importance | Resolution | Treatment |
|---|---|---|---|
| Final decorator, descriptor, and fixture names | Important | Deferred | Define during Architecture v3.1 API review without changing these behavioral requirements. |
| Pytest plugin registration mechanism | Important | Deferred | Select during Architecture v3.1; collection must remain deterministic. |
| Distributed pytest worker coordination | Optional | Deferred | Initial adapter may explicitly reject `xdist`; coordinated distributed execution requires separate approval. |

No critical requirement unknown remains.

## Risks

- A pytest adapter could accidentally execute production once per item. Shared
  Run Record execution and evidence projection are mandatory safeguards.
- Case-specific expectation builders could become nondeterministic or conceal
  product logic. Immutable inputs, declarative outputs, canonical compilation,
  and pre-execution validation are mandatory safeguards.
- Multiple Scenario Spaces could be combined unintentionally. A suite with more
  than one Scenario Space requires an explicit Cartesian or pairwise strategy;
  there is no implicit default.
- Pytest identity could diverge from framework evidence identity. Parameter IDs
  are projections of canonical framework identities, not new authorities.

## Constraints and Deferrals

- Existing code in `test_framework/` is recovery evidence, not architectural
  authority. Directories ending `_old` remain excluded.
- The framework aligns with `development/verification.md`: it validates ZotCode,
  not generated applications.
- Persistent caching/storage, cross-run reuse, general t-way coverage, budgets,
  sampling, parallel generation, one-to-many
  Layer outputs, overlapping-space joins, ordered/repeated list strategies, and
  operational telemetry are deferred until separately justified and approved.
- Distributed pytest execution and cross-worker Run Record coordination are
  deferred. The initial adapter may support only one process.
- Backward compatibility for direct product construction of the current public
  `TestSuite(...)` and `Test(...)` models is not required.
- Implementation remains frozen until revised architecture and milestone-plan
  artifacts are approved.

## Success Criteria

- Each Orthogonal Set deterministically produces one already-filtered Scenario
  Space from top-level input models and explicit providers.
- Multiple product-focused Test Suite classes may reference the same Layer; each
  suite declares exactly one Layer and derives exactly one Input Space from its
  declared Orthogonal Sets while preserving Test-Suite-to-Scenario provenance.
- Equivalent complete inputs collapse to one Execution Case. When distinct
  cases later produce equivalent Layer targets, the next product transition
  executes once for that content while all requesting cases evaluate shared
  evidence.
- Entity-owned bases and explicit owner-relative placement produce fresh,
  complete production inputs without generated identities or schema inference.
- Pytest test methods compile one expected outcome per applicable qualified case
  and report stable parameterized evidence without repeating product execution.
- Typed Observations, compiled Tests, reusable Expectation trees, admitted
  Observables, errors, and terminal results remain independent and traceable;
  only the engine propagates successful targets.
- The authoritative Run Record and deterministic reports retain every source
  path, route outcome, diagnostic, artifact, and count required to reproduce and
  explain verification results.
- The Object/Property proof executes through every named Layer using real
  production APIs and produces deterministic end-to-end evidence.

## Approval History

Requirements v0.5 through v0.9 were approved during initial M7 discovery and
implementation. RD-027 Batches 1 through 6 and RD-028 supersede conflicting
v0.9 contracts.

Requirements v1.0 was approved by the Founder on 2026-08-09 through RD-029.

The pytest-native authoring direction was approved by the Founder on 2026-08-10
through RD-040. Requirements v1.1 was approved by the Founder on 2026-08-10
through RD-041.

During RD-042 class review, the Founder directed removal of the public
`InputPartition` abstraction. Requirements v1.2 records direct Orthogonal Set
suite inputs, internal derived input-source provenance, and Layer-specific
interpretation of Scenario validity. The correction was approved by Founder
direction on 2026-08-10 through D-129.

The Founder subsequently reaffirmed the established derivation terminology:
each Orthogonal Set produces one Scenario Space and a Test Suite's Scenario
Spaces produce exactly one Input Space using its explicit composition strategy.
Requirements v1.3 removes the unnecessary internal input-source abstraction and
also makes root-only complete-input entry followed by Observable-only Layer
propagation explicit. The correction was approved on 2026-08-10 through D-140
through D-142.

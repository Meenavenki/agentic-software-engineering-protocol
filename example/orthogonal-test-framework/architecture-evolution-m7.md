# Architecture Evolution Report — M7 Layer Consumer Contracts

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
| Related Artifacts | `architecture.md`, `milestone-plan.md`, `work-items/WI-0019.md`, `decision-log.md` |

## Trigger

M7's initial Schema Layer implementation exposed an incomplete consumer
boundary. It supplied a generic `PipelineLayer` factory and a Test adapter, but
did not make the named Layer's product evidence and expectations explicit.
Directly constructed Scenario tests also bypassed declared Orthogonal Sets.

## Architectural Correction

Every concrete product Layer shall be represented by a coherent Layer Consumer
Contract outside `test_framework` core:

- A named Layer class, for example `SchemaLayer`, owns its identifier, parent
  relationship, ordered Test Suites, and product-layer dependencies.
- An immutable typed Observation class, for example `SchemaObservation`, holds
  the product evidence created by the Layer: its materialized or transformed
  input, product artifacts, diagnostics, and layer-specific result data.
- Named product Expectations evaluate the typed Observation. They express the
  product semantics being verified and return structured expectation evidence.
- A Layer Test creates the typed Observation, evaluates its Expectations, and
  emits the framework's generic `Observable`. The typed Observation and native
  diagnostics are retained as immutable Observable artifacts/diagnostics.
- For every generated Scenario accepted by the Layer, its Layer Test invokes
  the corresponding production validation or transformation component. Tests
  adapt production results into framework evidence; they do not duplicate or
  reimplement product validation logic.

The generic `PipelineLayer`, `Observable`, `Expectation`, TestSuite, execution
graph, filtering, aggregation, deduplication, provenance, and reporting remain
framework-owned and unchanged. A typed Observation is not a replacement for
`Observable` and never propagates independently; only the generic Observable
participates in framework execution and parent-to-child handoff.

The first application is `SchemaLayer`, `SchemaObservation`, and reusable
Schema expectations. APPIR, DBIR, DBIR-diff, and PostgreSQL Layers must use the
same consumer structure when introduced.

The concrete production invocations are: `schema.SchemaValidator` for Schema,
the APPIR builder and `app_model.AppIRValidator` for APPIR, the DBIR builder and
validator for DBIR, the DBIR diff builder and validator for DBIR diff, and the
PostgreSQL provider's production generation and validation entry points for the
provider Layer.

## Orthogonal-Set Execution Contract

Each declared top-level Orthogonal Set remains an independent verification
space. Product test suites shall resolve each declared set, generate its entire
Scenario stream once, and execute that stream through the named root Layer.
They shall not construct ad hoc Scenarios for consumer verification and shall
not merge streams. A future merging strategy is out of scope for this evolution
and requires a separate approved design decision.

## Assessment

The correction reinforces rather than weakens framework independence. Generic
execution retains one stable evidence and propagation contract, while concrete
Layers make their product semantics inspectable, composable, and testable. It
also makes a later Layer's typed artifacts available to its expectations without
leaking product types into framework core.

## Technical Debt Assessment

The current `tests/framework/layer/schema` implementation is transitional. It
must be reworked to the approved Layer Consumer Contract before APPIR Layer
implementation begins. The Schema Layer's current direct generic-Observable
emission is not the target M7 architecture.

## Recommendation

Approve Architecture v2.1 and Milestone Plan v2.2. Then execute WI-0019 to
rework Schema Layer consumer contracts and its Object/Property product suites
before beginning WI-0013 APPIR work.

## Human Decision

Approved by Founder on 2026-08-06. Founder direction on 2026-08-07 supersedes
the prior sequencing: return to Milestone Execution with WI-0019 first. It has
no dependency on WI-0017 and must complete before APPIR implementation.

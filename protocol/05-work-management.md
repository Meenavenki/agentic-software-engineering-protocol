# Work Management Protocol

**Version:** 1.7.0 (engineering baseline revision draft)

**Applicability:** References to framework authoring, framework limitations and standalone exceptions apply only where the approved Product verification policy mandates a framework. Otherwise use the approved Product test route and mark framework-only fields Not Applicable with rationale.

# 1. Purpose

This document defines how Milestones are decomposed and executed through Work Items.

A Work Item is the smallest independently executable and reviewable unit of engineering work. Only Work Items are assigned for execution.

---

# 2. Hierarchy

```
Product
  ↓
Initiative
  ↓
Milestone
  ↓
Work Item
```

Every Work Item SHALL belong to exactly one Milestone. Every Milestone SHALL belong to exactly one Initiative.

---

# 3. Principles

1. Work SHALL be decomposed into independently executable Work Items.
2. Every Work Item SHALL be traceable to approved Initiative scope.
3. Every Work Item SHALL have explicit acceptance criteria and validation.
4. Independent Work Items MAY execute concurrently within the bound Initiative.
5. AI agents SHALL execute only assigned Work Items.
6. The Orchestrator SHALL validate Work Item results before completion.
7. Completed Work Items SHALL remain immutable history.
8. Later rework SHALL use a new linked Work Item.

---

# 4. Work Item Schema

Every `work-items/<work-item-id>.md` SHALL contain:

## Identity

* Work Item Identifier;
* Title;
* Objective; and
* Description.

## Classification

* Type;
* Priority;
* Execution Class; and
* Status.

Supported types include Analysis, Research, Architecture, Validation, Implementation, Refactoring, Testing, Documentation, Review, Bug, and Spike.

Supported Execution Classes are Mechanical, Implementation, and Judgment-required. Execution Class describes the level of engineering judgment required and is independent of Work Item Type.

## Traceability

* Initiative;
* Milestone;
* Related Requirements;
* Related Architecture Components;
* Related Decisions; and
* Originating Work Item, when the item is rework or discovered work.

## Assignment

* Assigned Role.

## Dependencies

* Blocked By;
* Blocks; and
* Related Work Items.

## Execution

* Inputs;
* Tasks;
* Deliverables;
* Acceptance Criteria;
* Validation;
* Required Test Runs, when applicable; and
* Permitted Artifacts.

Every Work Item SHALL include a `Test Authoring and Exception Fields` subsection containing:

* planned Product tests and covered behaviors, including whether each test is new or materially modifies a test or test group;
* Initiative Tests added or materially modified;
* Targeted Existing Tests;
* Framework Authoring Plan, identifying the approved Product route, including the repository framework where mandated, or explaining why no new Product test is required;
* Applicable Authoring Guidance Assessed;
* Known Framework Limitation, or an explicit statement that none is claimed;
* Standalone Exception Authority, containing a decision-record link and exact-scope match when applicable, or an explicit statement that none is requested or granted;
* Required Test Runs; and
* Added or Materially Modified Test Inventory, using the Test Evidence Inventory defined by the Artifact Specifications or a current repository reference to it.

An empty or `Not Applicable` field SHALL include its reason. Planned coverage SHALL remain distinct from inventory-ready execution results.

## Activity

* Notes;
* Decisions;
* Review Findings; and
* Status History.

---

# 5. Work Item Statuses

Canonical Work Item Status values are:

* `Planned`;
* `Ready`;
* `InProgress`;
* `InReview`;
* `Blocked`;
* `WaitingForFounder`;
* `Completed`; and
* `Cancelled`.

`Completed` and `Cancelled` are terminal.

---

# 6. Work Item Lifecycle

The normal lifecycle is:

```
Planned
   ↓
Ready
   ↓
InProgress
   ↓
InReview
   ├──→ InProgress — corrections required
   └──→ Completed
```

`Ready` or `InProgress` MAY transition temporarily to `Blocked` or `WaitingForFounder`. The Work Item SHALL record its Previous Status and return to that status, or to `Ready`, when execution can safely resume.

The Founder or Orchestrator MAY cancel a non-terminal Work Item when the cancellation remains within approved Initiative governance. Cancellation rationale SHALL be recorded.

## Interrupted Execution

An execution environment can be lost while a Work Item is `InProgress`, for example when a cloud environment expires. When the Orchestrator begins an execution cycle and finds an `InProgress` Work Item with no running specialist and no `InReview` submission, it SHALL:

1. record the interruption in the Work Item's Status History;
2. retain partial notes, decisions, and changes present in the durable Initiative state;
3. treat changes that were never made durable as absent; and
4. return the Work Item to `Ready` for reassignment.

The reassigned specialist SHALL read the retained notes before continuing. An interruption SHALL NOT be recorded as a failure of the Work Item.

---

# 7. Readiness

A Work Item may enter `Ready` only when:

* its Milestone is approved and active;
* dependencies are satisfied;
* required inputs exist and use permitted versions;
* its objective and acceptance criteria are complete;
* its assigned Role is identified; and
* Initiative State permits execution.

When a Work Item plans a new Product test, readiness additionally requires that its intended behavior and cases, approved Product authoring route, applicable documented authoring guidance, Initiative Tests, Targeted Existing Tests, and required runs are identified. Where a mandated framework would be bypassed, a planned standalone route requires a linked prior Founder decision that matches its exact scope. A pending framework-limitation discussion, a selected framework extension not yet delivered, or an unmatched exception SHALL leave affected test authoring not ready; dependencies and status SHALL represent the applicable governance state.

---

# 8. Assignment and Execution

The Orchestrator SHALL assign `Ready` Work Items to the appropriate Role.

The assignment SHALL identify the applicable Product test authoring guidance and planned test route for every new Product test. Where a framework is mandated, identify its documented authoring interface. It SHALL identify any matching prior standalone exception rather than infer permission from the test location or surrounding code.

For every assigned Work Item, the specialist SHALL:

1. read Initiative State;
2. read the Work Item and referenced artifacts, including applicable universal engineering principles in `01-principles.md` section 15 and Product engineering and verification standards;
3. set the Work Item to `InProgress` through the Orchestrator;
4. perform only the assigned work;
5. update only permitted artifacts;
6. execute and record all tests assigned to the Work Item;
7. record material notes, decisions, and validation results;
8. submit the Work Item as `InReview`; and
9. stop without advancing the Initiative lifecycle.

## Framework-First Test Authoring

Every new Product test SHALL comply with the approved Product test authoring policy in development/verification.md. Where that policy mandates a framework, the framework and its documented authoring interface SHALL be used, including new cases in existing standalone files. Where no framework is mandated, the approved test route is sufficient and no standalone exception is required. If no policy exists, establish and approve the applicable route before authoring. The framework-specific exception rules below apply only where a framework is mandated.

Before authoring, the assigned test author SHALL assess the intended behavior and cases against the applicable documented authoring guidance recorded in the Work Item. Convenience, unfamiliarity with the framework, or the presence of nearby standalone tests SHALL NOT establish a framework limitation.

A file or component outside the Work Item's Permitted Artifacts is a scope boundary, not a framework limitation. It SHALL NOT be treated as grounds for standalone authoring or for a design chosen to avoid modifying it. The specialist SHALL request expanded Permitted Artifacts or a prerequisite Work Item from the Founder through the Orchestrator, following the same escalation discipline as Additional Engineering Context.

Where a framework is mandated, a standalone test that bypasses it MAY be authored only when its Work Item links to an explicit prior Founder decision whose standalone disposition covers the exact proposed scope. A limitation record, pending discussion, framework-extension selection, passing test result, or authorization for different cases or locations SHALL NOT authorize standalone authoring.

Existing standalone tests retain their verification status and MAY be executed and maintained without wholesale migration unless approved scope requires otherwise. Maintenance that adds a case or materially changes covered behavior is new test authoring and follows this section.

## Standalone Exception Decision Record

The canonical standalone decision record SHALL be stored in the affected Work Item's `Decisions` section or linked from that section to an existing repository decision or review record. It SHALL contain:

* decision identifier or stable anchor, decision date, explicit Founder decision, and its source;
* Initiative and affected Work Item;
* affected behavior, proposed cases, planned test locations, and precise requested and approved scope;
* the concrete framework limitation and permitted supporting investigation;
* applicable authoring guidance assessed;
* alternatives, including a feasible framework-extension option where known and a narrowly scoped standalone option;
* tradeoffs, recommendation, and unknown extension feasibility or missing context;
* disposition as framework extension, scoped standalone exception, or Founder-directed coverage revision or deferral; and
* downstream implementation, dependency, verification-plan, and governance consequences.

Only an explicit scoped standalone disposition constitutes standalone exception authority. The Work Item SHALL link to that record before authoring begins. Reuse of an earlier authorization requires the Work Item to record that its Initiative, behavior, cases, and planned locations fall wholly within the earlier decision's precise approved scope. The match SHALL NOT extend permission to other cases, files, Work Items, or future Initiatives unless they are explicitly included by that decision.

A framework-extension disposition SHALL establish no standalone authority and SHALL NOT itself authorize access to or modification of framework internals. Extension work and a Founder-directed coverage revision or deferral remain subject to their applicable scope, design, dependency, Work Item, and verification-plan governance.

Where the Product verification policy requires an exception index, maintain it according to that policy and cross-reference the canonical Work Item decision record.

## Additional Engineering Context

The Founder-provided Code Subset defines the source-code context available for autonomous engineering investigation.

If a specialist requires engineering context outside the current Code Subset at any point during execution, the specialist SHALL request the required context from the Founder through the Orchestrator.

The request SHOULD identify the specific file, folder, component, interface, behavior, or other engineering information required when reasonably determinable.

The Founder MAY satisfy the request by:

* providing one or more additional files;
* providing one or more additional folders;
* providing the requested engineering information directly;
* expanding the Code Subset; or
* authorizing the entire source repository as the Code Subset.

Additional source code supplied or authorized by the Founder SHALL become part of the Code Subset.

Engineering information supplied directly by the Founder MAY be used as additional execution context without expanding the Code Subset.

Insufficient engineering context SHALL NOT cause a specialist or the Orchestrator to automatically fall back to unrestricted or repository-wide source-code investigation.

Repository-wide source-code investigation is permitted only when the Founder has explicitly authorized the entire source repository as the Code Subset.

---

# 9. Work Item Review and Completion

The Orchestrator SHALL validate an `InReview` Work Item against its objective, deliverables, acceptance criteria, verification results, and permitted artifact changes.

The Orchestrator SHALL inspect the delivered changes for compliance with applicable universal engineering principles (`01-principles.md` section 15) and approved Product standards. Passing tests alone SHALL NOT establish implementation quality. Record material findings and require correction or applicable governed disposition before completion; do not silently accept unmet requirements.

For every added test or material test or test group modification, the Orchestrator SHALL verify that:

* the applicable authoring guidance was assessed;
* the test follows the approved Product authoring route, or, when bypassing a mandated framework, has a linked prior standalone exception matching its exact authored scope;
* planned Initiative Tests and Targeted Existing Tests were handled;
* required test runs and results are recorded; and
* inventory-ready results satisfy the Test Evidence Inventory contract in the Artifact Specifications.

Where a framework is mandated, an addition bypassing it without matching prior Founder authority SHALL be rejected even when it passes. A passing result, pending decision, or retrospective record SHALL NOT cure missing prior authority.

If corrections are required, the Work Item returns to `InProgress` with review findings recorded.

## Temporary Verification Artifacts

Artifacts created solely to validate a transitional implementation activity, including removal of obsolete functionality, artifacts, APIs, configuration, dependencies, or implementation paths, SHALL be treated as temporary verification artifacts.

Temporary verification artifacts MAY exist while the Work Item is `InProgress` or `InReview`, but SHALL be removed before the Work Item becomes `Completed` unless they verify an enduring product behaviour, contract, invariant, or regression condition.

Tests retained in the permanent test suite SHALL verify enduring system behaviour rather than the mechanics or history of a Work Item.

## Test Naming

Test names and test file names SHALL describe the behaviour, component, or capability being verified.

Test names and test file names SHALL NOT include Work Item identifiers, Initiative identifiers, task identifiers, implementation phases, or other workflow metadata unless such an identifier is itself part of the behaviour under test.

Individual test names SHOULD describe the behaviour, condition, and expected outcome being verified.


## Completion

A Work Item becomes `Completed` only when:

* its objective and acceptance criteria are satisfied;
* required verification succeeds;
* every Initiative Test assigned to the Work Item passes;
* every Targeted Existing Test assigned to the Work Item is executed and passes, unless a failing test is explicitly classified and governed as a blocker or discovered pre-existing condition;
* every added test or material modification to covered test behavior follows the approved Product authoring route, or has a matching prior standalone exception where a framework is mandated under section 8;
* required Test Authoring and Exception Fields and inventory-ready evidence are complete;
* related artifacts are consistent;
* temporary verification artifacts have been removed;
* material decisions and debt are recorded; and
* the Orchestrator accepts the result.

Completed Work Items SHALL remain immutable. Later correction or rework SHALL create a new Work Item linked to the completed item.

Existing completed Work Items are not retroactively required to adopt fields introduced by a later protocol version. Current rework or newly added coverage SHALL use the current contract and link to immutable history rather than edit it.


---

# 10. Parallel and Resource-Aware Execution

Multiple Work Items within the bound Initiative MAY execute concurrently only when:

* dependency constraints are satisfied;
* they do not modify conflicting artifacts or source areas;
* architectural constraints are respected;
* the Orchestrator can integrate their results safely; and
* parallel execution does not cause unnecessary duplication of engineering context or investigation.

The Orchestrator SHOULD prefer reuse of already-acquired specialist context and sequential execution when Work Items require substantially overlapping engineering context.

Parallel execution SHOULD be used when Work Items require substantially independent engineering context or when its execution benefit reasonably justifies additional context acquisition.

Parallelism SHALL be treated as an execution optimization rather than the default execution strategy.

Conflicting Work Items SHALL be serialized or set to `Blocked` until the conflict is resolved.

## Execution Class

| Execution Class     | Definition                                                                                                         | Model guidance for Adapters                                            |
| ------------------- | ------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------- |
| `Mechanical`        | Bounded, well-specified work with no unresolved design questions and minimal independent judgment.                 | Least capable model reasonably able to satisfy the Work Item.          |
| `Implementation`    | Work against an approved design, requirement, or specification requiring limited local engineering judgment.       | The Adapter's default model.                                           |
| `Judgment-required` | Work requiring architecture, ambiguity resolution, cross-cutting reasoning, or evaluation of competing approaches. | Most capable available model.                                          |

The Adapter's Execution Class mapping is authoritative for the model and effort of each class.

Model and effort selection SHALL apply to the Work Item as a whole, not to individual Tasks, tool calls, test runs, or validation steps within it.

The Orchestrator MAY use a more capable model or higher effort when execution evidence indicates that the assigned configuration is insufficient. It SHALL NOT lower acceptance, validation, testing, review, or completion requirements to avoid escalation.

If execution reveals judgment requirements inconsistent with the assigned Execution Class, the specialist SHALL return the Work Item to the Orchestrator for reclassification before proceeding with the affected work.

## Orchestrator Adapter

Each bound Orchestrator SHALL have an Adapter defining:

| Neutral concept | Definition |
|---|---|
| Context reuse | How relevant specialist context is continued, resumed, derived, shared, or otherwise reused. |
| Execution mapping | The model and effort used for each of the three Execution Classes. |
| Role mapping | The model and effort used for work outside Work Items: the Orchestrator session and specialist Roles in governance and review stages. |

### Execution Environments

A session runs in one execution environment, `local` or `cloud`. The environment SHALL be explicitly declared at binding time together with the `<orchestrator-id>`. When no environment is declared, the environment is `local`.

An Adapter SHALL contain a section for each environment it supports. An environment section MAY:

* override any required mapping for that environment; and
* define the following concepts.

| Environment concept | Definition | Default when undefined |
|---|---|---|
| Durable persistence | How Initiative state and completed work become durable on the Initiative Branch so that a later session or environment can resume from them. | The working tree is durable. |
| Environment constraints | Execution-environment rules, such as how tests are run, network limits, and capabilities unavailable in that environment. | None. |

Declaring an environment for which the Adapter has no section is an Undefined-Mechanism Failure Condition.

Adapter mappings are implementation-specific. The Adapter contract and the Work Management Protocol obligations are normative.

Adapters SHALL reside at:

`protocol/orchestrators/<orchestrator-id>.md`

`<orchestrator-id>` SHALL be explicitly declared at Initiative binding time and SHALL NOT be inferred at runtime.

An Adapter MAY explicitly declare a capability as `unsupported`. A missing Adapter or missing required mapping is an Undefined-Mechanism Failure Condition.

On an Undefined-Mechanism Failure Condition, the Orchestrator SHALL:

1. identify the missing Adapter or mapping;
2. emit an explicit alert; and
3. prevent Work Items in the Initiative from entering `Ready` until the configuration gap is resolved.

The Orchestrator SHALL NOT silently substitute an arbitrary context-reuse strategy, model, effort level, or execution environment.

---

---

# 11. Dependency Management

Dependencies SHALL be explicitly recorded using:

* `Blocked By` — execution requires another Work Item to complete;
* `Blocks` — completion enables another Work Item; and
* `Related` — context is shared without execution ordering.

Circular blocking dependencies SHALL be treated as a planning defect and returned to Milestone Planning.

---

# 12. Discovered Work

A specialist SHALL record discovered work and submit it to the Orchestrator rather than creating a Work Item directly.

The Orchestrator SHALL classify it as:

* required implementation within approved scope;
* implementation rework;
* architectural change;
* requirements or scope change; or
* proposed future Initiative.

The Orchestrator MAY create Work Items for required implementation or rework within approved scope.

Architectural or requirements changes SHALL follow the controlled return transitions in Initiative State.

A proposed future Initiative SHALL be presented to the Founder. It SHALL enter the Product Backlog only after explicit Founder approval.

---

# 13. Founder Actions

The Founder MAY request that the Orchestrator:

* reprioritize Work Items;
* split or combine non-terminal Work Items;
* pause or cancel work;
* request correction; or
* reconsider Milestone scope through the appropriate governance stage.

Founder requests SHALL NOT bypass approved Requirements, Architecture, or Milestone Plan governance.

---

# 14. Repository and Traceability

Every Work Item SHALL be stored independently under `work-items/` and indexed by `milestone-plan.md`.

Every completed Work Item SHALL trace through its Milestone and Initiative to approved Requirements.

Work Item files SHALL NOT be deleted.

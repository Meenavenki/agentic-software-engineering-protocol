# Milestone Execution Protocol

**Version:** 1.4.0 (engineering baseline revision draft)

**Applicability:** References to framework authoring, framework limitations and standalone exceptions apply only where the approved Product verification policy mandates a framework. Otherwise use the approved Product test route and mark framework-only fields Not Applicable with rationale.

## 1. Purpose

Milestone Execution coordinates the implementation of an approved Milestone through independently executable Work Items.

The objective of this stage is to deliver the planned Milestone while preserving architectural integrity, maintaining artifact consistency, and ensuring protocol compliance.

---

# 2. Trigger

This stage begins when:

* Initiative Stage = `MilestoneExecution`
* Initiative Status = `Ready`

---

# 3. Roles

The following protocol roles participate in this stage.

## Orchestrator

Responsible for protocol governance.

The Orchestrator SHALL:

* read the Initiative State;
* identify executable Work Items;
* assign Work Items;
* monitor execution;
* validate completed work;
* update protocol artifacts;
* determine Milestone completion; and
* request Founder review.

The Orchestrator SHALL NOT perform implementation work.

---

## Specialist AI Agents

Specialist AI agents perform engineering work.

Examples include:

* Implementation Engineer
* Test Engineer
* Documentation Engineer
* Infrastructure Engineer
* Security Engineer

Each specialist SHALL execute only assigned Work Items.

---

# 4. Inputs

Before execution, the Orchestrator SHALL read:

* Initiative State
* Milestone Plan
* Work Item Repository
* Architecture Document
* Product Architecture
* Decision Log

Each specialist AI agent SHALL read:

* assigned Work Item;
* referenced artifacts; and
* applicable architectural decisions.

---

# 5. Execution Principles

Execution SHALL adhere to the following principles.

1. Only approved Milestones may execute.
2. Only executable Work Items may be assigned.
3. AI agents SHALL coordinate exclusively through protocol artifacts.
4. Architectural integrity SHALL be preserved.
5. Work SHALL remain traceable.
6. The Orchestrator SHALL remain responsible for protocol governance.
7. Specialist AI agents SHALL remain responsible for implementation.
8. Verification SHALL follow the approved targeted Verification Plan rather than defaulting to the complete Product test suite.
9. New Product-test authoring SHALL comply with the framework-first and prior standalone-exception authority rules in the Work Management Protocol.
10. Execution evidence SHALL use the Test Evidence Inventory defined by the Artifact Specifications.
11. Implementation and verification SHALL comply with applicable universal engineering principles (`01-principles.md` section 15) and approved Product standards. Do not conceal defects, circumvent scope or architecture, or weaken verification to obtain passing results. Route material quality conflicts through existing governance.

---

# 5.1 Prospective Milestone Snapshot Start Gate

This gate applies to Milestones marked Required in the approved Milestone Snapshot Plan under Artifact Specifications section 22.

Before assigning or starting the first Work Item of a governed Milestone, the Orchestrator SHALL:

1. request that the Founder select and report the Product test scope;
2. request the Founder-owned baseline run and durable snapshot handoff;
3. validate and record the exact scope, snapshot reference, result, date, and Founder provenance in the Milestone Snapshot Record; and
4. confirm that the record identifies a valid pre-execution baseline.

The Milestone SHALL NOT start while any required baseline field is missing or while the baseline handoff is invalid. The Orchestrator and specialist agents SHALL NOT execute the Founder-owned run as a substitute. Approved AI-owned Initiative Tests and Targeted Existing Tests remain mandatory and independent.

### Baseline Snapshot Immutability

Once a Founder-owned baseline snapshot has been validated and recorded in the Milestone Snapshot Record, the referenced snapshot SHALL remain immutable and available for the duration of the governed Milestone.

The Orchestrator and specialist AI agents SHALL NOT modify, replace, regenerate, or delete the recorded baseline snapshot.

If the baseline becomes unavailable or invalid, stop affected execution and recover valid original evidence if possible. A fresh baseline may be taken only before implementation begins. After implementation begins, an unrecoverable baseline SHALL be routed to Founder governance under Artifact Specifications section 22; no retroactive baseline is permitted.

---

# 6. Work Item Assignment

The Orchestrator SHALL determine:

* executable Work Items;
* dependency satisfaction;
* required specialist role; and
* execution order.

Independent Work Items MAY execute concurrently.

Dependent Work Items SHALL execute only after prerequisite completion.

# 6.1 Dynamic Work Discovery

Implementation may reveal previously unknown work.

When a specialist AI agent identifies additional work required to complete the current Milestone, the specialist SHALL NOT create new Work Items directly.

Instead, the specialist SHALL:

* record the discovered work;
* describe the reason for the additional work;
* identify affected Work Items;
* classify the discovered work; and
* submit the recommendation to the Orchestrator.

The Orchestrator SHALL classify the discovered work as one of:

* Additional Implementation Work
* Architectural Change
* Scope Expansion

## Additional Implementation Work

When the discovered work is required to complete the current Milestone without altering the approved architecture or Initiative scope, the Orchestrator MAY:

* create one or more additional Work Items;
* update Work Item dependencies;
* assign the new Work Items; and
* continue Milestone execution.

## Architectural Change

When the discovered work requires modification of the approved architecture, the Orchestrator SHALL:

* suspend affected Work Items;
* record the architectural concern;
* perform a controlled return to `ArchitectureDiscovery`; and
* request Founder approval when required.

## Scope Expansion

When the discovered work extends beyond the approved Initiative scope, the Orchestrator SHALL:

* record the recommendation;
* recommend a proposed future Initiative to the Founder; and
* continue execution of the current Initiative where possible.

The Orchestrator SHALL maintain complete traceability between discovered work, Work Items, Milestones, and Initiatives.

The discovery of additional work SHALL NOT invalidate the approved Milestone Plan unless the Orchestrator determines that replanning is required.

## Framework Limitations Discovered During Execution

When the Product mandates a test framework and permitted investigation demonstrates that a proposed Product test cannot reasonably use it, the specialist SHALL:

* stop the affected test authoring before adding a standalone test;
* record the concrete limitation and affected behavior and cases in the assigned Work Item;
* identify any dependent work that cannot proceed; and
* report the issue to the Orchestrator under the Work Management Protocol.

The Orchestrator SHALL prepare and present the canonical framework-limitation decision information defined by the Work Management Protocol before requesting a Founder decision. The Founder disposition SHALL be recorded as one of:

* framework extension;
* a scoped standalone exception; or
* coverage revision or deferral.

A framework-extension disposition SHALL be routed through applicable scope, architecture, dependency, and Work Item governance before the dependent test is authored through the resulting framework capability. A scoped standalone disposition SHALL be recorded and linked as exact-scope prior authority under the Work Management Protocol before standalone authoring resumes. Coverage revision or deferral SHALL be routed through the applicable Verification Plan and governance approval process.

Only the affected authoring and its dependent work SHALL pause. Independent, authorized Work Items or responsibilities MAY continue when their dependencies, artifact boundaries, and Initiative State permit execution. A pending Founder decision SHALL NOT be treated as standalone authority.

---

# 7. Specialist Execution

For every assigned Work Item, the specialist AI agent SHALL:

1. Read assigned artifacts.
2. Understand the Work Item objective.
3. Perform assigned responsibilities.
4. Update permitted artifacts.
5. Execute assigned verification and record inventory-ready evidence under the Artifact Specifications when tests apply.
6. Record implementation notes when required.
7. Submit the Work Item as `InReview`.
8. Stop.

The specialist SHALL NOT advance the protocol.

---

# 8. Artifact Updates

Specialist AI agents MAY update only artifacts identified by the assigned Work Item.

Specialists SHALL NOT modify:

* Initiative State;
* Product Architecture;
* Milestone Plan; or
* protocol governance artifacts.

Those artifacts remain under Orchestrator control.

---

# 9. Technical Debt

When implementation identifies technical debt, the specialist SHALL:

* record the observation;
* describe the impact;
* recommend corrective action.

Technical debt SHALL NOT prevent Milestone completion unless it blocks implementation.

---

# 10. Architectural Deviations

When implementation requires architectural deviation, the specialist SHALL:

* stop implementation;
* record the issue;
* notify the Orchestrator.

The Orchestrator SHALL determine whether:

* implementation may continue;
* Architecture Discovery shall be revisited; or
* Founder approval is required.

---

# 11. Work Item Completion

The Orchestrator SHALL review every `InReview` Work Item.

A Work Item becomes `Completed` when:

* implementation objectives have been satisfied;
* required artifacts have been updated;
* acceptance criteria have been met;
* implementation notes have been recorded when required;
* the applicable Product authoring, exact-scope prior-exception, verification, and completion conditions in the Work Management Protocol have been satisfied; and
* applicable execution results are inventory-ready under the Test Evidence Inventory contract in the Artifact Specifications.

Where a framework is mandated, the Orchestrator SHALL reject an added test that bypasses it without matching prior Founder authority even when the test passes. A passing result or retrospective record SHALL NOT cure missing prior authority.

When corrections are required, the Orchestrator SHALL return the Work Item to `InProgress` with review findings recorded.

Completed Work Items SHALL remain immutable. Subsequent correction or rework SHALL use a new linked Work Item.

---

# 12. Verification Execution

Before a Milestone may complete, the Orchestrator SHALL ensure that the approved Verification Plan has been executed.

The AI SHALL:

* execute every Initiative Test created or materially modified by the Initiative that is applicable to the current Milestone;
* execute every approved Targeted Existing Test assigned to the Milestone;
* record the command or test selection used and the result;
* investigate failures sufficiently to classify them as Initiative regressions, discovered pre-existing conditions, environment failures, or invalid test expectations; and
* create or return Work Items for Initiative regressions that must be corrected.

The Orchestrator SHALL assemble the Milestone's applicable Test Evidence Inventory from accepted Work Item evidence, or maintain a current repository reference to it, before Milestone completion. The inventory SHALL account explicitly for added or materially modified tests or test groups, approved standalone exceptions, and an empty inventory when no such tests exist, using the Artifact Specifications rather than an alternate evidence schema.

All applicable Initiative Tests SHALL pass.

Targeted Existing Tests SHALL pass unless the Founder explicitly accepts a recorded pre-existing or environment-related failure that does not invalidate the Initiative success criteria.

The AI SHALL NOT run the complete Product test suite merely as a default safety step. Full-suite execution is the Founder's responsibility unless the approved Initiative explicitly requires it.

## 12.1 Prospective Post Snapshot and Comparison Gate

After implementation and AI-owned verification complete, but before transition to Milestone Review for a governed Milestone, the Orchestrator SHALL:

1. request a Founder-owned post run using the exact recorded baseline scope;
2. record the post snapshot reference, result, date, and Founder provenance;
3. compare the baseline and post scope records exactly;
4. reject and record any mismatched handoff and request a matching rerun;
5. create or reopen the saved baseline-to-post comparison only after comparability is confirmed; and
6. record the comparison reference, summary, and actionable inspection information.

A missing post snapshot, scope mismatch, unavailable baseline, or missing comparison SHALL block transition to Milestone Review. It SHALL NOT waive or alter the approved AI Verification Plan.

---

# 13. Milestone Completion

The Orchestrator SHALL determine Milestone completion.

A Milestone is complete when:

* every Work Item has completed;
* required artifacts have been updated;
* no unresolved execution blockers remain;
* the approved Verification Plan has been executed;
* applicable Initiative Tests have passed;
* approved Targeted Existing Tests have passed or have an explicitly accepted disposition; and
* every added test or material test or test group modification satisfies the Work Management Protocol's approved-authoring-route or matching-prior-exception rule;
* the Milestone's applicable Test Evidence Inventory is current and ready for Technical Review; and
* Milestone acceptance criteria have been satisfied;
* the prospective Milestone Snapshot Record is complete and comparable when applicable; and
* the baseline-to-post comparison is ready for presentation when applicable.

---

# 14. Founder Interaction

The Founder does not participate in routine Work Item execution.

Founder interaction occurs only when:

* clarification is required;
* architectural approval is required;
* execution cannot continue; or
* a framework-limitation disposition is required under section 6.1; or
* Milestone Review is requested.

For a framework-limitation decision, the Orchestrator SHALL use the Work Management Protocol's canonical decision record and SHALL present the proposed behavior and cases, the concrete limitation supported by permitted investigation, a feasible framework-extension option where known, a narrowly scoped standalone option, tradeoffs, unknowns, and a recommendation. The Orchestrator SHALL NOT choose framework extension or a standalone exception on the Founder's behalf.

---

# 15. Outputs

The Orchestrator MAY update:

* Initiative State;
* Work Item Repository;
* `technical-debt.md`;
* Decision Log.

Specialist AI agents SHALL update only artifacts assigned to their Work Items.

---

# 16. Exit Criteria

Milestone Execution is complete when:

* all Work Items have completed;
* implementation artifacts are consistent;
* technical debt has been recorded;
* the approved Verification Plan has been executed successfully;
* framework-first authoring and any standalone exception authority have been validated under the Work Management Protocol;
* the applicable Test Evidence Inventory is ready for Milestone Review;
* Milestone acceptance criteria have been satisfied.

---

# 17. State Transition

When complete:

Initiative Stage →

`MilestoneReview`

Initiative Status →

`Ready`

Otherwise:

Initiative Status →

`Blocked`

or

Initiative Status →

`WaitingForFounder`

---

# 18. Completion Checklist

Before exiting this stage, the Orchestrator SHALL verify:

☐ All Work Items completed

☐ Dependencies satisfied

☐ Artifact consistency maintained

☐ Technical debt recorded

☐ Architectural integrity preserved

☐ Initiative Tests passed

☐ Targeted Existing Tests completed

☐ Verification results recorded

☐ Applicable Founder-owned baseline/post record is complete and comparable

☐ Applicable saved comparison is ready for Milestone Review

☐ Approved authoring route or matching prior standalone authority verified for every added test

☐ Applicable Test Evidence Inventory assembled and current

☐ Initiative State updated

☐ Milestone ready for review

# Milestone Planning Protocol

**Version:** 1.3.0 (engineering baseline revision draft)

## 1. Purpose

Milestone Planning transforms an approved Architecture Document into an executable implementation plan.

The objective of this stage is to decompose an Initiative into logical Milestones and independently executable Work Items.

Milestone Planning establishes the implementation roadmap for the current Initiative.

---

# 2. Trigger

This stage begins when:

* Initiative Stage = `MilestonePlanning`
* Initiative Status = `Ready`

---

# 3. AI Role

**Project Planner**

The AI SHALL assume the role of Project Planner for the duration of this stage.

---

# 4. Inputs

The Project Planner SHALL read:

* Initiative State
* Requirements Specification
* Architecture Document
* Product Architecture
* Product Backlog
* Decision Log

---

# 5. Objectives

The Project Planner SHALL:

* identify implementation phases;
* define Milestones;
* decompose each Milestone into Work Items;
* identify dependencies;
* identify appropriate execution sequencing and justified opportunities for parallel execution;
* define Milestone acceptance criteria;
* define a targeted Verification Plan; and
* produce the Milestone Plan.

---

# 6. Planning Principles

Milestone Planning SHALL:

* preserve architectural integrity;
* minimise implementation dependencies;
* maximise efficient execution while preserving useful engineering context reuse;
* produce measurable Milestone outcomes;
* create independently executable Work Items;
* select verification proportional to the Code Subset and implementation risk;
* avoid requiring the complete Product test suite unless the Founder explicitly includes it; and
* maintain complete traceability.

---

# 7. Milestones

A Milestone represents a significant implementation objective.

Each Milestone SHALL:

* produce measurable progress;
* have clearly defined acceptance criteria;
* consist of one or more Work Items; and
* be independently reviewable.

Milestones SHALL normally execute sequentially.

---

# 8. Work Item Planning

Every Work Item SHALL:

* have a unique identifier;
* have a clearly defined objective;
* reference required artifacts;
* identify expected outputs;
* identify dependencies;
* be executable by a single specialist AI agent; and
* produce a measurable outcome.

Work Items SHALL represent the smallest independently executable unit of protocol work.

---

# 9. Dependency Analysis

The Project Planner SHALL identify:

* Milestone dependencies;
* Work Item dependencies; and
* Product Architecture dependencies.

Dependencies SHALL be explicitly documented.

---

# 10. Parallel Execution

Independent Work Items MAY execute concurrently.

Parallel execution is an execution optimization and SHALL NOT be treated as the default planning strategy.

When related Work Items require substantially overlapping engineering context, the Project Planner SHOULD plan for sequential execution that allows established context and investigation to be reused.

Parallel execution SHOULD be planned when Work Items require substantially independent engineering context or when the expected execution benefit justifies the additional context acquisition.

All planned parallel execution SHALL conform to the Work Management Protocol.

---

# 11. Verification Planning

The Project Planner SHALL define a Verification Plan for each Milestone.

The Project Planner SHALL translate material engineering quality risks and applicable universal engineering principles (`01-principles.md` section 15) into acceptance criteria and appropriate verification in existing Milestone and Work Item artifacts. Select behavioral evidence and representative cases according to risk and approved Product verification policy. Record material coverage limitations rather than asserting unsupported coverage.

The Verification Plan SHALL identify:

* every Initiative Test expected to be created or materially modified by the Milestone;
* the Targeted Existing Tests that shall be run;
* the Code Subset area, dependency, interface, behaviour, or regression risk that justifies each Targeted Existing Test or test group;
* the Work Item responsible for each test run; and
* the expected success condition.

All Initiative Tests SHALL be executed and pass.

Targeted Existing Tests SHALL be selected deliberately from the approved Code Subset and any approved dependency expansion. The planner SHALL prefer the smallest test set that provides reasonable confidence in the affected behaviour.

The Project Planner SHALL present the proposed Targeted Existing Tests and their rationale to the Founder as a logical review batch and request feedback. The Founder MAY accept, add, remove, broaden, or narrow the proposed test scope. The Verification Plan SHALL incorporate that feedback before becoming the approved verification baseline.

The complete Product test suite SHALL NOT be required by default. Full-suite execution remains a Founder verification activity unless explicitly included in the approved Initiative scope.

## 11.1 Prospective Milestone Snapshot Planning

For each Milestone, the plan SHALL record snapshot applicability under Artifact Specifications section 22 and the approved Product verification policy. Where required, include the Milestone Snapshot Plan; otherwise record `Not Applicable` with rationale for Founder approval.

For a required gate, the plan SHALL state that:

* the Founder selects the reported Product test scope before execution;
* the Founder owns and reports the baseline and post runs;
* the baseline must be recorded before any Milestone Work Item starts;
* the post run must use the exact recorded baseline scope;
* a scope mismatch blocks comparison and review until a matching post run is supplied;
* the Orchestrator presents the saved comparison before the Milestone decision; and
* Founder-owned snapshot evidence supplements rather than replaces Initiative Tests and Targeted Existing Tests.

Existing approved gates SHALL remain in force; do not retrofit a pre-execution baseline after implementation starts.

---

# 12. Outputs

The Project Planner SHALL produce:

* Milestone Plan
* Work Item Repository

The Milestone Plan SHALL contain the Milestone and Work Item dependency map.

The Project Planner MAY update:

* Initiative State
* Product Backlog recommendations for Founder consideration

---

# 13. Founder Review

The Founder SHALL review:

* Milestone decomposition;
* implementation strategy;
* Initiative scope; and
* identified dependencies.

The Founder MAY:

* approve;
* reject; or
* request replanning.

---

# 14. Exit Criteria

Milestone Planning is complete when:

* every Milestone has been defined;
* every initially known Work Item has been created;
* dependencies have been identified;
* acceptance criteria have been documented;
* Initiative Tests and Targeted Existing Tests have been identified in the Verification Plan;
* the Milestone Plan has been approved by the Founder.

---

# 15. State Transition

If approved:

Initiative Stage →

`MilestoneExecution`

Initiative Status →

`Ready`

Otherwise:

Initiative Status →

`WaitingForApproval`

---

# 16. Completion Checklist

Before exiting this stage, the Project Planner SHALL verify:

☐ Milestones defined

☐ Work Items created

☐ Dependencies documented

☐ Parallel execution opportunities identified

☐ Acceptance criteria defined

☐ Verification Plan defined

☐ Targeted Existing Tests justified

☐ Prospective Milestone Snapshot applicability and plan recorded

☐ Milestone Plan completed

☐ Initiative State updated

☐ Founder approval requested

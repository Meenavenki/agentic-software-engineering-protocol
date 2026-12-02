# Milestone Review Protocol

**Version:** 1.4.0 (engineering baseline revision draft)

**Applicability:** References to framework authoring, framework limitations and standalone exceptions apply only where the approved Product verification policy mandates a framework. Otherwise use the approved Product test route and mark framework-only fields Not Applicable with rationale.

## 1. Purpose

The Milestone Review verifies that an implemented Milestone satisfies its defined objectives and is suitable for continued Product evolution.

The purpose of this stage is to assess implementation completeness, architectural integrity, product quality, and readiness to proceed to the next Milestone.

---

# 2. Trigger

This stage begins when:

* Initiative Stage = `MilestoneReview`
* Initiative Status = `Ready`

---

# 3. AI Role

**Technical Reviewer**

The AI SHALL assume the role of Technical Reviewer for the duration of this stage.

---

# 4. Inputs

The Technical Reviewer SHALL read:

* Initiative State
* Milestone Plan
* Completed Work Items
* Architecture Document
* Product Architecture
* `technical-debt.md`
* Decision Log
* applicable Test Evidence Inventory or its current repository reference

---

# 5. Objectives

The Technical Reviewer SHALL determine whether:

* all planned Work Items have completed;
* Milestone objectives have been achieved;
* implementation satisfies the approved architecture;
* implementation quality is acceptable;
* the approved Verification Plan was executed;
* all applicable Initiative Tests passed;
* Targeted Existing Test results support the Milestone success criteria;
* every added test or material test or test group modification used the approved Product authoring route or has matching prior Founder exception authority under the Work Management Protocol;
* applicable test evidence is complete, usable, current, and traceable under the Artifact Specifications;
* technical debt has been identified;
* additional work has been discovered; and
* the Product is ready to proceed.

---

# 6. Review Principles

Milestone Review SHALL:

* evaluate outcomes rather than implementation effort;
* preserve architectural integrity;
* maintain Product consistency;
* identify opportunities for improvement;
* record observations for future evolution.

Milestone Review SHALL NOT introduce new implementation work directly.

---

# 7. Review Activities

The Technical Reviewer SHALL:

* verify completed Work Items;
* review implementation outcomes;
* assess delivered engineering quality against applicable universal engineering principles (`01-principles.md` section 15) and approved Product standards, inspecting actual changes and evidence rather than relying solely on passing tests;
* verify architectural compliance;
* review implementation notes;
* review the approved Verification Plan and recorded test results;
* audit every added test and material test or test group modification for approved Product authoring route or a linked exact-scope prior standalone exception under the Work Management Protocol;
* where a framework is mandated, reject additions that bypass it without matching prior Founder authority regardless of passing results;
* audit the applicable Test Evidence Inventory for coverage completeness, usability, provenance, freshness, disclosed limitations, and consistency with accepted Work Item evidence;
* confirm that full-suite execution was not silently substituted for targeted verification and is not required unless Founder-approved;
* review technical debt;
* review discovered work;
* identify implementation risks; and
* prepare `milestone-reviews/<milestone-id>.md`.

Material quality findings SHALL be recorded with supporting evidence and resolved through existing correction, technical-debt or Founder governance mechanisms before acceptance as applicable. Required quality conditions SHALL NOT be represented as satisfied by an unresolved finding.

For a Milestone governed by the Prospective Milestone Snapshot Gate, the Technical Reviewer SHALL also verify that the Milestone Snapshot Record is complete, that baseline and post scopes match exactly, that the saved comparison is reopenable, and that its summary and inspection instructions agree with the recorded references. A missing or non-comparable record SHALL return the Milestone to execution and SHALL NOT be deferred into the Founder decision.

---

# 8. Technical Debt

The Technical Reviewer SHALL review all recorded technical debt.

Each item SHALL be classified as:

* Must Address Before Next Milestone
* Future Initiative
* Acceptable Technical Debt

Technical debt SHALL remain traceable.

---

# 9. Discovered Work

The Technical Reviewer SHALL review all work discovered during execution.

Each item SHALL be classified as:

* Completed within the current Milestone
* Deferred to a future Milestone
* Deferred as a new Initiative
* Requires Founder decision

The Milestone Review SHALL NOT directly create new Work Items.

---

# 10. Architecture Assessment

The Technical Reviewer SHALL determine whether the completed implementation:

* conforms to the approved Architecture Document;
* introduced architectural deviations;
* identified architectural improvements; or
* requires Product Architecture evolution.

Architectural recommendations SHALL be recorded.

---

# 11. Outputs

The Technical Reviewer SHALL produce:

* `milestone-reviews/<milestone-id>.md`

The Technical Reviewer MAY update:

* `technical-debt.md`
* Decision Log
* Product Backlog recommendations for Founder consideration

The Technical Reviewer SHALL NOT modify implementation artifacts.

---

# 12. Founder Review

The Founder SHALL review:

* `milestone-reviews/<milestone-id>.md`;
* technical debt recommendations;
* architectural observations; and
* recommendations for subsequent work.

Before requesting the Milestone decision, the Orchestrator SHALL present the Milestone's relevant added or materially modified test or test group entries and any approved standalone entries using the Test Evidence Inventory defined by the Artifact Specifications and the delivered-work review rules in the Review Discussion Protocol. Each presentation SHALL identify the entries relevant to this Milestone and provide actionable manual-verification access through that owned inventory. Aggregate passing totals or an unlabelled report or viewer link SHALL NOT satisfy this requirement. An empty inventory SHALL be presented explicitly with its applicable verification evidence.

Presentation is mandatory. Focused Founder execution is optional unless the Founder explicitly makes it an approval condition. The AI's required Initiative Test and Targeted Existing Test verification remains independent and SHALL NOT be deferred to the Founder. When Founder execution is an explicit condition, the condition remains pending until the Founder reports the required result or explicitly revises it; silence or Milestone approval SHALL NOT be recorded as execution.

For a governed Milestone, before requesting the decision the Orchestrator SHALL separately present the saved baseline-to-post comparison, its exact reported scope, summary, actionable inspection path, and any recorded limitations. The Founder-owned snapshot runs are required handoffs under this gate, not AI verification and not evidence that the Founder executed any other focused or full-suite condition.

The Founder MAY:

* approve the Milestone;
* reject the Milestone; or
* request additional implementation.

---

# 13. Exit Criteria

Milestone Review is complete when:

* `milestone-reviews/<milestone-id>.md` has been completed;
* implementation quality has been assessed;
* Initiative Test and Targeted Existing Test results have been reviewed;
* approved Product authoring route compliance and any required matching prior exception authority have been audited;
* the applicable Test Evidence Inventory has been audited and presented before the decision;
* the applicable Milestone Snapshot Record and saved comparison have been audited and presented before the decision;
* any explicit Founder execution condition has been satisfied or explicitly revised;
* technical debt has been reviewed;
* architectural observations have been recorded; and
* Founder approval has been obtained.

---

# 14. State Transition

If approved:

* Initiative Stage → `ArchitectureEvolution`
* Initiative Status → `Ready`

Otherwise:

* Initiative Status → `WaitingForFounder`

or

* Initiative Stage → `MilestoneExecution`
* Initiative Status → `Ready`

when additional implementation is required.

---

# 15. Completion Checklist

Before exiting this stage, the Technical Reviewer SHALL verify:

☐ All Work Items reviewed

☐ Milestone objectives achieved

☐ Architecture reviewed

☐ Verification Plan reviewed

☐ Initiative Tests confirmed passing

☐ Targeted Existing Test results reviewed

☐ Approved authoring route or matching prior standalone authority audited for every added test

☐ Test Evidence Inventory completeness, usability, provenance, and freshness audited

☐ Relevant test inventory presented before Founder decision

☐ Applicable baseline-to-post snapshot comparison presented before Founder decision

☐ Explicit Founder execution conditions resolved, when applicable

☐ Technical debt reviewed

☐ Discovered work classified

☐ Review Report completed

☐ Founder approval requested

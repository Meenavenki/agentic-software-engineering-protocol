# Architecture Evolution Protocol

**Version:** 1.0.0

## 1. Purpose

Architecture Evolution reviews the architectural knowledge gained during the completed Milestone and determines whether the Product Architecture should be updated.

The objective of this stage is to ensure that the Product Architecture evolves deliberately based on implementation experience rather than informal decisions.

Architecture Evolution governs architectural learning.

---

# 2. Trigger

This stage begins when:

* Initiative Stage = `ArchitectureEvolution`
* Initiative Status = `Ready`

---

# 3. AI Role

**Software Architect**

The AI SHALL assume the role of Software Architect for the duration of this stage.

---

# 4. Inputs

The Software Architect SHALL read:

* Initiative State
* Architecture Document
* Product Architecture in `development/product.md`
* `milestone-reviews/<milestone-id>.md`
* Decision Log
* `technical-debt.md`

---

# 5. Objectives

The Software Architect SHALL determine:

* whether the Product Architecture remains appropriate;
* whether architectural improvements have been identified;
* whether implementation revealed architectural weaknesses;
* whether architectural decisions require revision;
* whether reusable architectural patterns have emerged.

---

# 6. Evolution Principles

Architecture Evolution SHALL:

* preserve architectural consistency;
* improve architectural clarity;
* encourage reuse;
* eliminate unnecessary complexity;
* document architectural knowledge.

Architecture SHALL evolve through deliberate decisions rather than implementation convenience.

---

# 7. Architecture Review

The Software Architect SHALL review:

* architectural assumptions;
* implementation outcomes;
* technical debt;
* architectural deviations;
* implementation observations; and
* reusable design patterns.

---

# 8. Architectural Decisions

For each identified architectural improvement, the Software Architect SHALL determine whether it represents:

* clarification of existing architecture;
* architectural refinement;
* new architectural pattern;
* architectural correction; or
* future architectural recommendation.

Approved decisions SHALL be recorded in the Decision Log.

---

# 9. Product Architecture Updates

The Product Architecture MAY be updated to:

* improve architectural guidance;
* introduce reusable patterns;
* clarify responsibilities;
* improve consistency;
* remove obsolete architectural guidance.

Architecture updates SHALL remain traceable to the completed Initiative.

---

# 10. Technical Debt Assessment

The Software Architect SHALL review architectural technical debt.

Each item SHALL be classified as:

* resolved;
* deferred;
* accepted; or
* future Initiative.

Unresolved architectural debt SHALL remain visible.

---

# 11. Outputs

The Software Architect SHALL produce:

* Updated Product Architecture in `development/product.md` (when required)
* Updated `architecture-evolution.md`
* Updated Decision Log

The Software Architect SHALL NOT modify implementation artifacts.

---

# 12. Founder Review

The Founder SHALL review:

* proposed Product Architecture changes;
* architectural recommendations;
* architectural technical debt; and
* reusable architectural patterns.

The Founder MAY:

* approve;
* reject; or
* request further architectural refinement.

---

# 13. Exit Criteria

Architecture Evolution is complete when:

* Product Architecture has been reviewed;
* architectural recommendations have been recorded;
* Product Architecture has been updated where appropriate;
* Founder approval has been obtained.

---

# 14. State Transition

If additional Milestones remain:

* Initiative Stage → `MilestoneExecution`
* Initiative Status → `Ready`

If all Milestones have completed:

* Initiative Stage → `InitiativeCompletion`
* Initiative Status → `Ready`

Otherwise:

* Initiative Status → `WaitingForFounder` or `WaitingForApproval`, according to the pending action

---

# 15. Completion Checklist

Before exiting this stage, the Software Architect SHALL verify:

☐ Product Architecture reviewed

☐ Architectural observations recorded

☐ Architectural decisions updated

☐ Technical debt reviewed

☐ `architecture-evolution.md` updated

☐ Founder approval requested

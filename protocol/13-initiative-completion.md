# Initiative Completion Protocol

**Version:** 1.1.0

## 1. Purpose

Initiative Completion formally concludes a protocol execution.

The objective of this stage is to verify that the Initiative has achieved its approved objectives, all governance activities have been completed, and the Product is ready to continue its evolution.

Initiative Completion records the successful completion of an Initiative and preserves its contribution to the Product.

---

# 2. Trigger

This stage begins when:

* Initiative Stage = `InitiativeCompletion`
* Initiative Status = `Ready`

---

# 3. AI Role

**Orchestrator**

The Orchestrator SHALL coordinate Initiative Completion.

The Orchestrator SHALL ensure that all protocol stages have completed before requesting final Founder approval.

---

# 4. Inputs

The Orchestrator SHALL read:

* Initiative State
* Requirements Specification
* Architecture Document
* Milestone Plan
* `milestone-reviews/`
* `architecture-evolution.md`
* Product Architecture in `development/product.md`
* `technical-debt.md`
* Decision Log

---

# 5. Objectives

The Orchestrator SHALL determine whether:

* the Initiative objectives have been achieved;
* all Milestones have completed;
* all required approvals have been obtained;
* Product artifacts are consistent;
* Product Architecture has been updated where required;
* technical debt has been appropriately classified;
* all Initiative Tests have passed;
* all approved Targeted Existing Tests have a successful or Founder-accepted disposition; and
* the Initiative is ready for completion.

---

# 6. Completion Principles

Initiative Completion SHALL:

* preserve complete traceability;
* maintain Product consistency;
* retain all Initiative history;
* record engineering outcomes;
* prepare the Product for future evolution.

Completion SHALL NOT delete or physically archive the Initiative workspace.

Completed Initiatives remain part of the Product.

---

# 7. Completion Review

The Orchestrator SHALL verify:

* Initiative objectives achieved;
* Milestones completed;
* Work Items completed;
* required artifacts approved;
* architecture updated;
* technical debt classified;
* all Initiative Tests passed;
* Targeted Existing Test results satisfy the approved Verification Scope;
* Founder Full-Suite Verification status is recorded as performed, not performed, or not required; and
* discovered work resolved or deferred.

Any unresolved issues SHALL be explicitly recorded.

---

# 8. Product Update

Upon successful completion, the Product SHALL be updated to reflect:

* completed Initiative State;
* completed `completion.md`;
* removal from the active portfolio;
* approved Product knowledge changes, when required; and
* associated architectural decisions.

---

# 9. Future Work

The Orchestrator SHALL review recommendations generated during the Initiative.

Outstanding work SHALL be classified as:

* Product Backlog Initiative;
* Technical Debt;
* Future Enhancement;
* Future Refactoring;
* Research Opportunity.

Future work SHALL NOT delay Initiative completion unless explicitly approved by the Founder.

---

# 10. Initiative History

Completed Initiatives SHALL remain permanently traceable.

The Initiative history SHALL include:

* Initiative identity;
* execution history;
* completed Milestones;
* Work Item history;
* architectural decisions;
* approvals;
* completion date.

Further evolution SHALL use a new Initiative and MAY reference this completed Initiative.

---

# 11. Outputs

The Orchestrator SHALL produce:

* `completion.md`
* Updated Initiative State and `status.md`
* Updated active portfolio

The Orchestrator MAY update:

* Product Backlog
* Decision Log
* `technical-debt.md`

---

# 12. Founder Approval

The Founder SHALL review:

* `completion.md`;
* Product updates;
* outstanding recommendations; and
* future work recommendations.

The Founder MAY:

* approve Initiative completion;
* reject Initiative completion; or
* request additional protocol execution.

---

# 13. Exit Criteria

Initiative Completion is complete when:

* Initiative objectives have been achieved;
* all governance stages have completed;
* Product artifacts are consistent;
* approved Initiative verification has completed;
* Founder approval has been obtained; and
* the Initiative has been recorded in the Product history; and
* the Initiative is absent from `development/active-initiatives.yaml`.

---

# 14. State Transition

When approved:

* Initiative Stage remains `InitiativeCompletion`
* Initiative Status → `Completed`
* remove the Initiative from `development/active-initiatives.yaml`

These updates form one closure operation. If the Initiative State, completion
record, or Active Initiative portfolio is not updated successfully, the
Initiative SHALL remain administratively open until the inconsistency is
resolved.

The Product SHALL remain active.

Completion of an Initiative SHALL NOT affect the execution of other Initiatives.

---

# 15. Completion Checklist

Before completing the Initiative, the Orchestrator SHALL verify:

☐ Initiative objectives achieved

☐ All Milestones completed

☐ Product artifacts consistent

☐ Product Architecture updated

☐ All Initiative Tests passed

☐ Targeted Existing Tests completed

☐ Founder Full-Suite Verification status recorded

☐ Technical debt classified

☐ Future work recorded

☐ Initiative history preserved

☐ Initiative completion history recorded

☐ Founder approval obtained

☐ Initiative removed from `development/active-initiatives.yaml`

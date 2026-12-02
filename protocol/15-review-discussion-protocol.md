# Review Discussion Protocol

**Version:** 1.2.0 (neutrality revision draft)

**Applicability:** References to framework authoring, framework limitations and standalone exceptions apply only where the approved Product verification policy mandates a framework. Otherwise use the approved Product test route and mark framework-only fields Not Applicable with rationale.

# 1. Purpose

The Review Discussion Protocol governs conversational review of artifacts.

Reviews SHALL be conducted as a sequence of logical review batches so that the Founder and Orchestrator can examine one coherent part of an artifact at a time.

The objective is to reach an informed artifact decision through engineering discussion while preserving the substantive outcomes as repository knowledge.

Review comments SHALL initiate discussion rather than immediate implementation.

When a review relies on delivered test evidence, this protocol also governs the
Founder-facing presentation of the applicable Test Evidence Inventory defined by
the Artifact Specifications. This includes Milestone Review, Initiative
Completion, and any other review whose decision relies on delivered test
evidence.

---

# 2. Principles

1. Review SHALL be a conversation between the Founder and the Orchestrator.
2. An artifact SHALL normally be reviewed in logical batches.
3. Only one review batch SHALL be active at a time unless the Founder requests otherwise.
4. Every substantive Founder concern SHALL be addressed.
5. Engineering rationale SHALL accompany recommendations.
6. Batch acceptance SHALL NOT constitute formal artifact approval.
7. Formal approval SHALL occur only after every batch is resolved or explicitly deferred.
8. Revisions SHALL reopen any previously resolved batch whose conclusions may have changed.
9. The Founder retains final decision authority.
10. Review records SHALL preserve substantive outcomes rather than a verbatim transcript.
11. Any proposed change to existing Product behavior SHALL be explicitly highlighted during review.
12. Relevant actionable test evidence SHALL be presented before a delivered-work review decision is requested.
13. Evidence presentation SHALL NOT transfer the AI's verification duties to the Founder.

---

# 3. Participants

A Review Discussion involves:

* Founder; and
* Orchestrator.

The Orchestrator MAY obtain assessments from specialist AI agents, Software Architects, or Technical Reviewers when additional engineering analysis is useful.

Specialist contributions SHALL be communicated to the Founder through the Orchestrator. Specialist AI agents SHALL NOT communicate directly with the Founder.

---

# 4. Review Preparation

Before beginning a review, the Orchestrator SHALL:

1. identify the artifact and version under review;
2. determine whether the artifact is ready for review;
3. divide the artifact into ordered logical review batches;
4. record the initial batch plan in `review-discussions.md`; and
5. present the first unresolved batch.

The Orchestrator SHALL also classify the review's test-evidence applicability:

* a delivered-work review that relies on test evidence;
* a design or plan review whose coverage is planned rather than delivered; or
* a review for which test evidence is not applicable, with the reason.

For a delivered-work review, the Orchestrator SHALL obtain the applicable Test
Evidence Inventory or current repository reference required by the Artifact
Specifications, identify the entries relevant to each batch, and assess whether
the evidence is actionable and current enough to present. Milestone Review and
Initiative Completion SHALL always receive this assessment. Initiative
Completion SHALL use the consolidated inventory or reference attached to
`completion.md` by the Artifact Specifications; this obligation does not require
a separate completion-stage rule.

A design or plan review SHALL label proposed tests and future results as
`Planned`. It SHALL NOT represent them as delivered coverage, observed results,
or proof that execution occurred. If the reviewed artifact also relies on
already delivered evidence, that evidence remains subject to the delivered-work
rules in this protocol.

Before presenting a delivered-work batch, the Orchestrator SHALL check for an
explicitly empty inventory, approved standalone entries, stale or missing
evidence, broken report or viewer navigation, incomplete or unknown provenance,
and any outstanding Founder execution condition. The Orchestrator SHALL use the
inventory fields owned by the Artifact Specifications and SHALL use the Work
Management Protocol as the authority for standalone exception decisions; this
protocol SHALL NOT define alternate inventory or exception schemas.

A logical review batch SHALL contain a coherent subject that can be understood and decided independently enough to support focused discussion.

Batches SHALL NOT be defined solely by arbitrary page, line, or token limits.

The Founder MAY request a different order, combine batches, split a batch, revisit a previous batch, or review the complete artifact.

---

# 5. Review Batch

Every review batch SHALL record:

* Review Batch Identifier;
* Artifact and Version;
* Title;
* Logical Scope;
* Existing Behavior Impact;
* Status;
* Substantive Founder Comments;
* Engineering Assessment and Rationale;
* Decision or Outcome;
* Artifact Revisions, when applicable; and
* Affected Review Batches, when applicable.

When a batch relies on delivered test evidence, it SHALL additionally record the
applicable Test Evidence Inventory or current repository reference and identify
the specific entries relevant to the batch. It SHALL record the evidence state,
limitations and proposed handling, and any Founder execution condition or
reported result through the fields defined by the Artifact Specifications.

An empty added or materially modified test or test group inventory SHALL be stated explicitly
and accompanied by the applicable verification evidence. An aggregate passing
total, an unlabelled report or viewer link, or a planned-test list SHALL NOT
satisfy the delivered-work evidence obligation.

An approved standalone entry SHALL be presented as runnable evidence and SHALL
reference its matching prior authority under the Work Management Protocol.
Absent framework identities or viewer facilities SHALL use the reasoned
`Not Applicable` handling defined by the Artifact Specifications. Evidence that
should exist but is unavailable SHALL be treated as missing, not as `Not
Applicable`. Presentation SHALL NOT enlarge the approved exception scope.

Existing Behavior Impact SHALL be classified as:

* Preserved;
* Changed;
* Removed;
* Unknown; or
* Not Applicable.

When existing behavior is Changed or Removed, the batch SHALL identify:

* the existing behavior;
* the proposed behavior;
* why the change is required;
* affected users, interfaces, data, integrations, or generated outputs;
* compatibility and migration consequences; and
* verification required for the changed behavior.

Valid batch statuses are:

* Pending;
* In Discussion;
* Revision Required;
* Resolved;
* Deferred; and
* Reopened.

---

# 6. Conversational Review Flow

For each batch, the Orchestrator SHALL:

1. identify the batch and its logical scope;
2. present the relevant artifact content or a faithful explanation;
3. identify important decisions, assumptions, risks, and unresolved questions;
4. explicitly highlight any changed or removed existing behavior;
5. invite Founder comments and questions;
6. respond with engineering reasoning;
7. obtain additional specialist assessment when useful;
8. revise the artifact when a revision is agreed and permitted;
9. summarize the substantive outcome;
10. record the outcome in `review-discussions.md`; and
11. proceed to the next unresolved batch only after the current batch is resolved or deferred.

Before requesting acceptance, deferral, or another decision for a batch that
relies on delivered test evidence, the Orchestrator SHALL present its relevant
inventory entries in an actionable form under the Artifact Specifications. The
presentation SHALL enable the Founder to identify the authored coverage, select
and run the relevant cases, understand expected behavior separately from
observed evidence, and locate available reports without reverse-engineering the
test or reporting implementation. The Orchestrator SHALL identify the inventory
or repository location retained with the review record.

Presentation is mandatory. Focused execution by the Founder is optional unless
the Founder explicitly makes a stated selection and result an approval
condition. The AI SHALL independently complete every applicable Initiative Test
and approved Targeted Existing Test required by the governing execution and
review protocols.

The Orchestrator SHALL record Founder-reported execution, results, concerns, and
follow-up without inferring execution from silence, batch acceptance, artifact
approval, opening or generating a viewer, or the existence of a report. Viewer
generation SHALL NOT be represented as test execution. When focused Founder
execution is an explicit approval condition, the batch and inventory SHALL keep
the condition pending until the Founder reports the required result or
explicitly revises or withdraws the condition. The Orchestrator SHALL NOT request
an approval that depends on an unresolved condition.

Stale or missing reports, broken navigation, incomplete case selection, and
unknown or incomplete provenance SHALL be disclosed with proposed handling
before the decision. Earlier evidence MAY be presented with its actual provenance
and freshness limitation. Such a limitation SHALL NOT be converted into a fresh
passing claim or silently waive required AI verification. The Orchestrator SHALL
state whether governing verification and approval rules require correction,
permit an explicitly recorded limitation, or leave a condition pending.

The conversation MAY iterate until the Founder is satisfied that the batch has been adequately examined.

The Orchestrator SHALL NOT overwhelm the Founder by presenting unrelated batches together unless the Founder requests a combined review.

---

# 7. Substantive Review Record

The repository review record SHALL capture:

* substantive Founder concerns and questions;
* material corrections;
* alternatives considered;
* engineering rationale;
* risks and trade-offs;
* decisions;
* agreed revisions;
* explicitly deferred matters; and
* the final resolution of each batch.

Greetings, conversational transitions, repeated statements, and other non-substantive dialogue SHALL NOT be recorded.

The review record SHALL be sufficient for a future participant to understand what was decided and why without access to conversation history.

---

# 8. Batch Outcomes

The Founder MAY conclude a batch by:

* accepting its current content;
* requesting revision;
* selecting an alternative;
* deferring a specific concern;
* reopening another batch; or
* rejecting the underlying approach.

Acceptance marks the batch as **Resolved**. It does not approve the complete artifact.

A deferred batch SHALL record the deferred matter, rationale, risk, and intended future handling.

---

# 9. Artifact Revisions

Agreed revisions MAY be applied during the review when the current protocol stage permits the Orchestrator to update the artifact.

After a revision, the Orchestrator SHALL determine which review batches are affected.

The current batch SHALL be presented again when its material content changed.

Any previously resolved or deferred batch whose conclusions may no longer be valid SHALL be marked **Reopened** and reviewed again.

Review revisions SHALL NOT directly initiate implementation work.

A revision that materially changes delivered coverage or outcomes SHALL refresh
the affected Test Evidence Inventory entries and identify every affected review
batch. Any affected batch already marked Resolved or Deferred SHALL be Reopened
and reviewed again before the artifact decision. Under the single-active-batch
default, the first such Reopened batch becomes the active batch after the current
revision is recorded unless the Founder directs a different order.

If the relevant review is already Closed, reconsideration SHALL use a new review
linked to the closed record; the closed record SHALL NOT be edited. If correction
would alter a completed Work Item, implementation and refreshed evidence SHALL
use linked rework rather than changing the immutable Work Item. The new review
SHALL identify the historical evidence it relies on and SHALL NOT imply that
prior acceptance produced a new execution result.

---

# 10. Engineering Assessment

When engineering assessment is required, it SHALL include the relevant:

* technical reasoning;
* architectural impact;
* implementation impact;
* risks;
* benefits;
* alternatives; and
* recommendation.

Assessment outcomes MAY be:

* Agree;
* Partially Agree;
* Alternative Proposal;
* Disagree; or
* Clarification Required.

AI assessments are advisory.

---

# 11. Artifact Decision

After every review batch is **Resolved** or **Deferred**, the Orchestrator SHALL:

1. summarize the artifact's reviewed state;
2. summarize all deferred matters and associated risks;
3. identify any remaining approval conditions; and
4. request the protocol-defined Founder decision.

For a delivered-work review, the Orchestrator SHALL NOT request the artifact
decision until the relevant actionable inventory or supported empty inventory
has been presented, all evidence limitations and proposed handling have been
made visible, and every explicit Founder execution condition is satisfied or
explicitly revised or withdrawn. Optional Founder execution that was not made a
condition SHALL NOT delay the decision and SHALL be recorded as no reported
execution unless the Founder reports otherwise.

The Founder MAY:

* approve the artifact;
* reject the artifact;
* request further revision; or
* reopen one or more review batches.

Formal approval SHALL always be explicit and SHALL apply to the identified artifact version.

---

# 12. Protocol Resolution

The Orchestrator SHALL classify the final resolution as one of:

* Artifact Approved;
* Editorial Update;
* Artifact Revision;
* Additional Work Item;
* Return to Architecture Discovery;
* Return to Requirements Discovery;
* New Initiative;
* Deferred; or
* No Action.

The Orchestrator SHALL perform only transitions permitted by the Initiative lifecycle.

---

# 13. Traceability

Every Review Discussion SHALL remain linked to:

* Initiative;
* Artifact and Version;
* Milestone, when applicable;
* Work Item, when applicable; and
* relevant decisions.

A review relying on delivered test evidence SHALL also retain or link the
applicable inventory and identify the entries presented for each relevant batch.
Standalone entries SHALL retain their prior Founder decision reference under the
Work Management Protocol.

Review history SHALL remain permanently traceable.

---

# 14. Interruption and Resumption

A review MAY be interrupted between conversational turns or batches.

Before stopping, the Orchestrator SHALL record:

* the current batch;
* its current status;
* unresolved substantive matters; and
* the next review action.

The next review session SHALL resume with the first unresolved or reopened batch unless the Founder directs otherwise.

---

# 15. Completion

A Review Discussion is complete when:

* every review batch is Resolved or Deferred;
* substantive outcomes have been recorded;
* affected artifact revisions have been applied;
* the Founder has made the required artifact decision; and
* the review has been marked Closed.

For a delivered-work review, completion additionally requires that the relevant
inventory presentation occurred and that no explicit Founder execution condition
remains pending. Initiative Completion reviews are subject to this requirement
through the consolidated completion inventory required by the Artifact
Specifications.

Closed review records SHALL remain immutable. Later reconsideration SHALL create a new review linked to the previous review.

---

# 16. Guiding Principle

Conversation enables engineering understanding.

Logical batches make review manageable.

Repository records preserve the substantive decisions and rationale.

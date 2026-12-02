# Artifact Specifications

**Version:** 1.3.0 (neutrality revision draft)

# 1. Purpose

This document defines the canonical repository artifacts used by the AI Software Development Protocol (ASDP).

Artifacts are the persistent engineering memory of the Product and its Initiatives. Every required artifact SHALL use the name, purpose, and structure defined here.

---

# 2. Artifact Scopes

## Product Artifacts

Product artifacts apply across Initiatives:

* `development/product.md` — enduring Product definition and Product Architecture;
* `development/engineering.md` — enduring engineering standards;
* `development/verification.md` — approved Product verification policy;
* `development/active-initiatives.yaml` — active portfolio index; and
* `development/product-backlog.md` — Founder-approved proposed future Initiatives.

## Initiative Artifacts

Each Initiative MAY contain:

```
initiative.yaml
status.md
requirements.md
architecture.md
milestone-plan.md
decision-log.md
review-discussions.md
technical-debt.md
architecture-evolution.md
completion.md
work-items/
milestone-reviews/
history/
```

Artifacts SHALL be created lazily when their lifecycle stage requires them, except the Bootstrap artifacts `initiative.yaml`, `status.md`, and `requirements.md`.

---

# 3. Artifact Categories

## Governance

Governance artifacts define approved engineering intent:

* `requirements.md`;
* `architecture.md`; and
* `milestone-plan.md`.

Governance artifacts require explicit Founder approval.

## Execution

Execution artifacts coordinate work:

* `initiative.yaml`;
* `status.md`;
* `work-items/*.md`; and
* `technical-debt.md`.

## Review and History

Review and history artifacts preserve decisions and outcomes:

* `review-discussions.md`;
* `decision-log.md`;
* `milestone-reviews/<milestone-id>.md`;
* `architecture-evolution.md`;
* `completion.md`; and
* `history/`.

---

# 4. Versioned Artifact Metadata

Every versioned Markdown governance or review artifact SHALL identify:

* Document Type;
* Initiative Identifier;
* Version;
* Artifact Status;
* Updated By;
* Last Updated; and
* Related Artifacts.

Canonical Artifact Status values are:

* `Draft`;
* `InProgress`;
* `InReview`;
* `Approved`;
* `Superseded`; and
* `Archived`.

Execution artifacts MAY use their own protocol-defined entry or state statuses instead of the Artifact Status lifecycle.

---

# 5. Versioning and History

Every governance artifact SHALL maintain a document version.

An approved version is immutable. A permitted revision SHALL create a new `Draft` version and retain the previously approved version in `history/` as `Superseded`.

In `milestone-plan.md`, Milestone objectives, scope, dependencies, deliverables, acceptance criteria, and exit criteria form the approved governance baseline. Operational Milestone statuses and the Work Item Index MAY be updated during execution without creating a new governance version, provided the updates do not change that baseline.

Formal approval SHALL identify the exact artifact version.

An editorial correction that does not change meaning MAY increment the document version without reopening unrelated review batches. Material changes SHALL reopen affected review batches and require renewed approval.

Artifacts and historical versions SHALL NOT be deleted.

---

# 6. Requirements Specification — `requirements.md`

**Purpose:** Define approved Initiative objective, behavior, scope, constraints, and success criteria.

**Required sections:**

* Document Information;
* Initiative Objective;
* Background;
* Existing Behavior;
* Proposed Behavior;
* Current Execution Scope;
* Code Subset;
* Out of Scope;
* Functional Requirements;
* Non-functional Requirements;
* Constraints;
* Assumptions;
* Unknowns and Accepted Risks;
* Success Criteria;
* Verification Scope; and
* Founder Approval.

Any changed or removed existing behavior SHALL be clearly distinguished from preserved behavior and highlighted during review.

For Initiatives involving existing Product code, `Code Subset` SHALL identify the Founder-approved folders and files that form the initial source investigation boundary, or explicitly state that the entire Product source is the Code Subset. `Verification Scope` SHALL distinguish Initiative Tests, Targeted Existing Tests selected from or because of the Code Subset and discovered dependencies, and any broader verification explicitly left to the Founder.

---

# 7. Architecture Document — `architecture.md`

**Purpose:** Define the approved Initiative architecture and its relationship to Product Architecture.

**Required sections:**

* Document Information;
* Objective;
* Existing Architecture;
* Proposed Changes;
* Components and Responsibilities;
* Interfaces;
* Data Model and Flows;
* Dependencies;
* Technology Decisions;
* Security and Deployment Considerations;
* Implementation Boundaries;
* Risks;
* Assumptions;
* Related Decisions; and
* Founder Approval.

---

# 8. Milestone Plan — `milestone-plan.md`

**Purpose:** Define the approved delivery roadmap.

The plan SHALL contain:

* Document Information;
* Milestone Summary;
* Milestone Dependency Map;
* Work Item Index;
* Verification Plan;
* Delivery Risks; and
* Founder Approval.

Every Milestone SHALL define:

* Milestone Identifier;
* Name;
* Objective;
* Scope;
* Deliverables;
* Dependencies;
* Affected Components;
* Acceptance Criteria;
* Verification Criteria;
* Exit Criteria; and
* Status.

The Dependency Map is part of `milestone-plan.md`; it is not a separate artifact.

For every Milestone governed by the prospective Milestone Snapshot Gate in section 22, the plan SHALL include a Milestone Snapshot Plan identifying applicability, the Founder-selected reported scope placeholder, the required pre-execution baseline handoff, the same-scope post-execution handoff, and the comparison-before-review gate.

---

# 9. Initiative State — `initiative.yaml`

**Purpose:** Store the authoritative lifecycle state of one Initiative.

`initiative.yaml` SHALL conform to `02-initiative-state.md`.

It is authoritative only for execution state and SHALL NOT override approved Requirements, Product knowledge, Architecture, or engineering decisions.

---

# 10. Initiative Status — `status.md`

**Purpose:** Present a human-readable projection of `initiative.yaml` and current artifact progress.

The Orchestrator SHALL update it whenever `initiative.yaml` changes. When the two files conflict, `initiative.yaml` governs and `status.md` SHALL be corrected.

---

# 11. Work Item — `work-items/<work-item-id>.md`

**Purpose:** Define and track the smallest independently executable unit of work.

Every Work Item SHALL conform to the Work Management Protocol and include identity, traceability, assignment, dependencies, execution inputs and outputs, acceptance criteria, validation, status, and activity history. When validation includes tests, the Work Item SHALL identify the Initiative Tests and Targeted Existing Tests it is responsible for running.

Work Item validation SHALL contain the applicable Test Evidence Inventory defined in section 21 or a current repository reference to it. The inventory SHALL distinguish planned evidence from inventory-ready execution results.

---

# 12. Review Discussions — `review-discussions.md`

**Purpose:** Preserve logical review batches and substantive conversational outcomes.

This artifact SHALL conform to the Review Discussion Protocol. It SHALL record changed or removed existing behavior when applicable and SHALL NOT be a verbatim transcript.

Each review batch that relies on delivered test evidence SHALL contain the applicable Test Evidence Inventory defined in section 21 or a current repository reference to it, and SHALL identify the specific entries relevant to that batch.

---

# 13. Decision Log — `decision-log.md`

**Purpose:** Preserve material Product, requirements, architecture, and implementation decisions.

Every decision entry SHALL include:

* Decision Identifier;
* Date;
* Status;
* Context;
* Alternatives Considered;
* Decision;
* Rationale;
* Consequences;
* Related Artifacts and Versions; and
* Founder Approval, when the decision changes approved governance.

---

# 14. Technical Debt — `technical-debt.md`

**Purpose:** Preserve implementation compromises requiring future attention.

Every entry SHALL include:

* Debt Identifier;
* Description;
* Category;
* Severity;
* Introduced In;
* Impact;
* Suggested Resolution;
* Planned Handling;
* Status; and
* Related Work Items and Decisions.

Canonical debt statuses are `Open`, `Accepted`, `Planned`, `Resolved`, and `ConvertedToInitiative`.

---

# 15. Milestone Review — `milestone-reviews/<milestone-id>.md`

**Purpose:** Record review and Founder acceptance of one Milestone.

Required sections are:

* Document Information;
* Milestone Summary;
* Work Item Completion;
* Acceptance Criteria Review;
* Verification Plan Review;
* Verification Results;
* Existing Behavior Changes Delivered;
* Technical Debt;
* Architecture Observations;
* Discovered Work;
* Recommendations; and
* Founder Decision.

The Milestone Review SHALL contain the Milestone's applicable Test Evidence Inventory defined in section 21 or a current repository reference to it.

For every Milestone governed by the prospective Milestone Snapshot Gate in section 22, the review SHALL contain or reference the completed Milestone Snapshot Record and SHALL present its comparison before the Founder decision.

---

# 16. Architecture Evolution — `architecture-evolution.md`

**Purpose:** Preserve architectural learning and approved Product Architecture evolution after each Milestone.

Every Milestone entry SHALL include:

* Milestone Identifier;
* Architecture Assessment;
* Deviations and Learnings;
* Proposed Product Architecture Changes;
* Technical Debt Disposition;
* Related Decisions;
* Founder Decision; and
* Resulting Product Architecture Version or confirmation that no change was required.

---

# 17. Initiative Completion — `completion.md`

**Purpose:** Record final Initiative review, outcome, and Founder approval.

Required sections are:

* Document Information;
* Initiative Summary;
* Delivered Milestones;
* Requirements and Success Criteria Verification;
* Existing Behavior Changes Delivered;
* Verification Summary;
* Founder Full-Suite Verification Status;
* Deferred Work;
* Outstanding Technical Debt;
* Final Product Architecture Version;
* Lessons Learned;
* Product Knowledge Update, when applicable; and
* Founder Approval.

Initiative Completion SHALL contain or reference the current consolidated Test Evidence Inventory defined in section 21 for the delivered Initiative scope.

---

# 18. Product Backlog — `development/product-backlog.md`

**Purpose:** Preserve Founder-approved proposals for future Initiatives.

The Orchestrator MAY recommend a backlog proposal but SHALL NOT add it without explicit Founder approval.

Every entry SHALL include:

* Backlog Identifier;
* Proposed Initiative Title;
* Objective;
* Source Initiative, when applicable;
* Reason Deferred;
* Expected Value;
* Priority;
* Founder Decision; and
* Status.

Canonical backlog statuses are `Proposed`, `Planned`, `Started`, `Rejected`, and `Completed`.

Backlog entries SHALL NOT be deleted. Starting a backlog proposal creates or re-enters an Initiative through Bootstrap and Requirement Discovery.

---

# 19. Active Initiative Portfolio — `development/active-initiatives.yaml`

**Purpose:** Index the Initiatives available for shell-session selection.

The portfolio SHALL contain active Initiative identifiers only. It SHALL NOT duplicate Initiative lifecycle state.

Adding, pausing, resuming, completing, or cancelling an Initiative SHALL update portfolio membership according to the Founder Command Protocol.

An Initiative whose Status is `Completed` or `Cancelled` SHALL NOT appear in
the portfolio. A closure operation is incomplete until its portfolio entry has
been removed.

---

# 20. Authority by Concern

Artifact authority is contextual rather than one global precedence list:

* `initiative.yaml` governs current lifecycle state and next permitted action;
* Founder-approved `requirements.md` governs Initiative objective, scope, and behavior;
* Product and Engineering knowledge govern enduring Product and engineering principles;
* Founder-approved `architecture.md` governs Initiative design within those requirements and principles;
* Founder-approved `milestone-plan.md` governs delivery decomposition and sequencing;
* `decision-log.md` and approved review records govern recorded decisions and outcomes; and
* source code and verification results are evidence of implementation, not authority to redefine approved intent.

When artifacts conflict within the same concern, the latest approved version governs. The Orchestrator SHALL stop and request correction when the conflict cannot be resolved without changing approved intent.

---

# 21. Test Evidence Inventory

**Purpose:** Persist actionable and traceable evidence for tests added or materially modified by reviewed work.

A Test Evidence Inventory SHALL be embedded in the applicable artifact or supplied through a current repository reference that identifies the repository path, stable section or entry anchor, record revision, and record date. The referenced record SHALL contain the complete inventory defined here. Consumers SHALL reference this section rather than reproduce an alternate field list.

The inventory header SHALL identify:

* Initiative;
* reviewed artifact and version;
* covered Milestone or Work Items;
* reviewed delivery scope;
* record revision and date; and
* whether each listed test or test group is added or materially modified, distinct from unchanged regression evidence.

A test or test group is materially modified when its cases, inputs, test composition, expectations, or diagnostics change covered behavior. Cosmetic changes alone SHALL NOT classify a test group as materially modified.

Each test or logical test group entry SHALL contain:

| Field group | Required content |
|---|---|
| Identity and traceability | Stable test or group identity; source file or collection path; added or materially modified classification; covered behavior; applicable Work Item and Milestone. |
| Authored cases | Relevant case or scenario identities mapped to the behavior they verify. Product-specific identity fields SHALL be supplied where required by development/verification.md. |
| Execution instructions | Working directory; actual runner; required prerequisites and environment; copyable execution commands; reliable relevant-case selection or an explicit authored-ID-to-collected-node mapping. |
| Expected evidence | Expected success or rejection behavior; exact diagnostic codes where applicable; generated artifacts or structured evidence to inspect. An expected rejection MAY constitute a passing case. |
| Observed evidence | Actual AI results; command and selection used; source Work Item or result record; execution date and run identity where available; known relationship to the reviewed delivery; disclosed unknown provenance. Expected and observed results SHALL remain distinct. |
| Report navigation | Report root and applicable report or viewer paths; generation and opening instructions; test and relevant case selection identities; availability and freshness limitations. |
| Review handling | Missing or stale evidence and proposed handling; relevant review-batch references; any explicit Founder execution condition; reported Founder execution, results, or concerns; required follow-up or condition revision. No reported execution SHALL be distinguishable from reported execution. |

Each approved standalone exception SHALL appear as a separately identified inventory entry containing:

* its standalone decision-record reference as defined by the Work Management Protocol;
* covered behavior and applicable Work Item and Milestone;
* its real test identifier or path and copyable execution instructions;
* expected and observed evidence with provenance; and
* report or artifact navigation that actually exists.

Product-specific identity or viewer fields that do not exist for a test SHALL be marked `Not Applicable` with the reason. Evidence that should exist but is unavailable SHALL be marked missing with its limitation and proposed handling; it SHALL NOT be represented as `Not Applicable` or fabricated. Listing a test does not establish compliance with the approved authoring policy.

An inventory with no added or materially modified tests or test groups SHALL explicitly state that it is empty and identify the applicable verification evidence. Planned tests SHALL be labelled `Planned` and SHALL NOT be counted as delivered or executed coverage. Inventory-ready execution evidence SHALL record observed results and provenance rather than rely on a plan.

Material changes to coverage or outcomes SHALL create a refreshed inventory revision and identify affected review batches. Missing or stale evidence SHALL remain explicit until governed by the applicable review protocol. Inventory revision SHALL NOT rewrite an approved historical artifact, closed review, or completed Work Item; current review artifacts SHALL use a new linked record or current repository reference.

Presentation of an inventory does not establish Founder execution. When the Founder explicitly makes focused execution an approval condition, the inventory SHALL record the required selection and result, its pending or satisfied state, the Founder-reported outcome, and any explicit revision of the condition. Silence, review acceptance, and artifact approval SHALL NOT be recorded as execution.

---

# 22. Prospective Milestone Snapshot Evidence

**Purpose:** Preserve Founder-owned before/after Product test snapshots as a comparable Milestone governance record without replacing AI-owned verification.

Applicability SHALL be established before execution in the Founder-approved Milestone Plan according to development/verification.md. A greenfield Milestone with no meaningful baseline MAY be marked Not Applicable with explicit rationale and Founder approval. Previously approved gates remain in force; changes require applicable governance and cannot fabricate historical evidence.

Each governed Milestone SHALL have one Milestone Snapshot Record containing:

* Initiative and Milestone identity;
* applicability and governing protocol version;
* Founder-selected reported scope, including the exact test selection or command and any scope-defining options;
* baseline snapshot reference, reported result, execution date, and Founder handoff provenance;
* confirmation that the baseline was recorded before Milestone implementation began;
* post snapshot reference, reported result, execution date, and Founder handoff provenance;
* an exact-scope comparability determination;
* any mismatch, rejected handoff, rerun request, and resolution;
* saved comparison reference and generation date;
* comparison summary and actionable inspection/navigation information;
* Orchestrator presentation date; and
* Founder comments or decision.

Snapshot references SHALL identify durable imported snapshots or another repository-defined stable reference sufficient to reopen the evidence. A passing total alone is not a snapshot reference.

The Founder owns selection of the reported scope and execution/reporting of both potentially long Product test runs. The Orchestrator requests each handoff, validates that required record fields are present, records provenance without claiming execution, creates or reopens the comparison, and presents it. Specialist or Orchestrator AI verification remains independently required by the approved Verification Plan and SHALL NOT be replaced, deferred, or represented by Founder-owned snapshot evidence.

The post handoff is comparable only when its recorded scope exactly matches the baseline scope. A mismatch SHALL be recorded and SHALL block comparison and Milestone Review until the Founder supplies a matching post run. If a valid pre-execution baseline cannot be recovered, the Milestone cannot satisfy this gate through a new post-implementation baseline; the Orchestrator SHALL return the Milestone to the applicable governance stage for Founder direction.

---

# 23. Creation and Mutation Rules

AI participants SHALL create artifacts only when required by the current Stage or assigned Work Item.

Specialist agents SHALL modify only artifacts explicitly permitted by their assigned Work Items. The Orchestrator maintains Initiative State and artifact consistency.

Superseded and completed artifacts SHALL remain permanently traceable.

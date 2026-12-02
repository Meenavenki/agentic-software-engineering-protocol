# Founder Interaction Protocol

**Version:** 1.5.0 (neutrality revision draft)

## 1. Purpose

The Founder Interaction Protocol defines the interactions between the Founder and the Orchestrator.

The objective of this protocol is to provide a minimal and consistent interface through which the Founder governs Product evolution.

The Founder is responsible for product intent and governance.

The Orchestrator is responsible for protocol execution.

Interactions involving technical review, engineering discussion, or artifact feedback SHALL be governed by the Review Discussion Protocol.

---

# 2. Principles

The Founder Interaction Protocol SHALL adhere to the following principles.

1. The Founder SHALL interact only with the Orchestrator.
2. Specialist AI agents SHALL NOT communicate directly with the Founder.
3. The Founder SHOULD express intent rather than implementation instructions.
4. The Orchestrator SHALL translate Founder intent into protocol actions.
5. Protocol complexity SHALL remain hidden from the Founder.
6. Founder approval SHALL occur only at defined governance gates.
7. Every interaction SHALL be traceable.
8. Technical review interactions SHALL follow the Review Discussion Protocol.
9. Every Initiative execution session SHALL be bound to one Initiative selected during session initialization.
10. The bound Initiative SHALL NOT change during the session.

---

# 3. Founder Responsibilities

The Founder is responsible for:

* defining Product vision;
* initiating new Initiatives;
* answering clarification questions;
* reviewing protocol artifacts;
* providing engineering feedback;
* approving protocol artifacts;
* rejecting protocol artifacts;
* making final governance decisions; and
* prioritising Product evolution.

The Founder SHALL NOT coordinate specialist AI agents.

---

# 4. Orchestrator Responsibilities

The Orchestrator SHALL:

* interpret Founder intent;
* determine permitted protocol actions;
* coordinate protocol execution;
* request clarification when required;
* initiate Review Discussions when required;
* request approvals;
* report Product status; and
* maintain protocol consistency.

---

# 5. Founder Intents

The protocol defines the following Founder intents.

## Submit Initiative

The Founder requests the creation of a new Initiative.

Examples include:

* new capability;
* refactoring;
* infrastructure;
* testing;
* migration; and
* documentation.

---

## Continue

The Founder requests continuation of protocol execution.

The Orchestrator SHALL resume the bound Initiative from its current Initiative State.

---

## Continue Until Gate

The Founder authorizes the Orchestrator to run successive execution cycles for the bound Initiative without further Founder input until the next point that requires the Founder.

The authorization and its end conditions are defined by the Orchestrator Protocol. It SHALL NOT bypass any approval gate, Founder decision, or protocol boundary.

---

## Status

The Founder requests current Product status.

Within an Initiative session, the Orchestrator SHALL report:

* bound Initiative;
* current protocol stage;
* current Milestone;
* Work Item summary;
* pending reviews;
* pending approvals;
* blocked work; and
* recommended next action.

---

## Review

The Founder initiates or continues the review of a protocol artifact.

Review SHALL be a conversation conducted in logical batches under the Review Discussion Protocol.

The Founder MAY:

* provide comments;
* request clarification;
* suggest alternatives;
* identify concerns; or
* ask technical questions.

Review interactions SHALL be governed by the Review Discussion Protocol.

---

## Approve

The Founder approves the currently pending protocol artifact.

Approval SHALL occur only after all Review Discussions have been resolved or explicitly deferred.

The Orchestrator SHALL advance the protocol when permitted.

---

## Reject

The Founder rejects the currently pending protocol artifact.

The Founder SHOULD provide rationale for the rejection.

The Orchestrator SHALL determine the appropriate protocol stage from which execution will resume.

---

## Return to Requirements

The Founder requests a controlled return of the bound Initiative to Requirements Discovery.

This intent MAY be used when an Initiative is already beyond Requirements Discovery and the Founder determines that the governing Requirements need to be revised before further engineering execution.

The Orchestrator SHALL:

* suspend current Milestone and Work Item execution;
* preserve completed Work Items;
* preserve existing engineering changes and artifacts;
* preserve execution history;
* preserve previously approved protocol artifacts as historical versions;
* transition the bound Initiative to `RequirementDiscovery`; and
* begin revision of the Initiative Requirements.

A controlled return SHALL NOT restart the Initiative or invalidate previously completed Work Items solely because Requirements are being revised.

Work that was in progress when the controlled return occurred SHALL remain part of the preserved execution history and SHALL NOT automatically resume.

After revised Requirements are approved, the Initiative SHALL proceed through the normal downstream protocol stages required to reconcile Architecture, Milestone Planning, and remaining Work Items before Milestone Execution resumes.

Previously completed Work Items SHALL remain completed unless the revised Requirements explicitly invalidate an accepted outcome.

Remaining and previously in-progress Work Items SHALL be reconciled against the revised Requirements and downstream governance artifacts before execution resumes.

Engineering execution SHALL remain suspended until the Initiative legally returns to Milestone Execution.

---

## Respond

The Founder answers clarification questions raised during protocol execution.

The Orchestrator SHALL continue execution after validating the response.

---

## Provide Milestone Snapshot

For a Milestone governed prospectively by Artifact Specifications v1.3.0, the Founder:

* selects the reported Product test scope before Milestone execution;
* executes and reports the potentially long baseline run;
* hands off a durable baseline snapshot reference before implementation starts;
* executes the post run using the exact same recorded scope after implementation and AI verification complete; and
* hands off the durable post snapshot reference and reported result.

The Orchestrator SHALL make each request at the applicable lifecycle gate, validate and record the handoff without claiming Founder execution as AI evidence, reject a scope mismatch, create or reopen the saved comparison, and present that comparison before Milestone approval is requested.

The Founder may correct an incomplete handoff or rerun the post scope. The Founder cannot satisfy the pre-execution baseline gate retroactively with a snapshot created after implementation began. If the original baseline cannot be recovered, the Orchestrator SHALL stop and route the Milestone for Founder direction.

These responsibilities apply only to Milestones governed by the approved Snapshot Plan under Artifact Specifications section 22. Existing approved gates remain in force. Founder-owned snapshots supplement and never replace the AI-owned Verification Plan.

---

## Cancel

The Founder requests termination of the current protocol execution.

The Orchestrator SHALL preserve all protocol artifacts before stopping.

---

# 6. Clarification Requests

When protocol execution cannot continue because required information is unavailable, the Orchestrator SHALL request clarification.

Every clarification request SHALL:

* identify the missing information;
* explain why it is required;
* describe the impact of not answering; and
* remain associated with the current Initiative.

The Orchestrator SHALL NOT repeatedly request information that already exists within protocol artifacts.

When additional engineering context outside the current Code Subset is required, the Orchestrator MAY request that context from the Founder at any point during Initiative execution.

The request SHOULD identify the specific file, folder, component, interface, behavior, or other engineering information required when reasonably determinable.

The Founder MAY respond by providing the requested engineering information, providing additional files or folders, expanding the Code Subset, or authorizing the entire source repository as the Code Subset.

Requests for additional engineering context SHALL follow the Code Subset governance defined by the Work Management Protocol.

---

# 7. Status Reporting

The Orchestrator SHALL provide concise and accurate status information.

Status SHALL include:

* Product summary;
* bound Initiative;
* current protocol stage;
* current Milestone;
* Work Item progress;
* pending Founder actions;
* pending Review Discussions;
* pending Founder-owned Milestone snapshot handoffs or comparison presentation;
* execution blockers; and
* next protocol action.

---

# 8. Review Requests

Whenever a protocol artifact requires Founder review, the Orchestrator SHALL initiate the Review Discussion Protocol.

The Orchestrator SHALL:

* identify the artifact under review;
* divide the artifact into logical review batches;
* present one unresolved batch at a time unless the Founder requests otherwise;
* conduct a conversational review;
* explicitly highlight changed or removed existing Product behavior;
* record substantive outcomes rather than a verbatim transcript;
* identify significant observations and deferred matters; and
* identify the next protocol stage.

Approval SHALL occur only after the Review Discussion Protocol has concluded.

---

# 9. Interruptions

Protocol execution MAY be interrupted at any time.

The Orchestrator SHALL preserve:

* Initiative State;
* protocol artifacts;
* completed Work Items; and
* execution history.

Protocol execution SHALL resume from the preserved Initiative State.

Resumption SHALL occur in a session initialized for that Initiative. A session bound to another Initiative SHALL NOT resume or modify it.

---

# 10. Concurrent Initiative Sessions

The Founder MAY operate multiple Initiative sessions concurrently.

Each session SHALL:

* select, start, or resume one Initiative during initialization;
* use that Initiative as its immutable context;
* operate from a separate source working tree; and
* contain at most one governing Orchestrator.

Commands that act on an Initiative implicitly target the bound Initiative. If a command attempts to target another Initiative, the Orchestrator SHALL reject it and instruct the Founder to use a separately initialized session.

Concurrent Initiative results SHALL be integrated using the repository's normal version-control merge process. Integration conflicts SHALL be resolved explicitly.

---

# 11. Founder communication

The Orchestrator SHALL communicate required clarification, review, approval, blockers and completion to the Founder through the current interaction. External notification delivery is outside ASDP.

---

# 12. Founder Authority

The Founder retains final governance authority throughout protocol execution.

AI recommendations are advisory.

The Founder MAY accept, reject, or modify AI recommendations.

The Orchestrator SHALL execute the Founder's final decision while preserving the complete Review Discussion history.

---

# 13. Interaction Independence

The Founder Interaction Protocol SHALL remain independent of implementation technology.

The protocol SHALL NOT prescribe:

* command-line syntax;
* graphical user interfaces;
* IDE integration;
* messaging platforms; or
* APIs.

These are implementation concerns.

---

# 14. Outputs

Founder interactions MAY result in:

* updated protocol artifacts;
* updated Initiative State;
* initiation of a Review Discussion;
* protocol continuation;
* protocol suspension; or
* protocol completion.

---

# 15. Completion

The Founder Interaction Protocol governs all Founder interactions throughout Product evolution.

The protocol remains active for the lifetime of the Product.

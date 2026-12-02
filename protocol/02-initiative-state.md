# Initiative State

**Version:** 1.1.0

# 1. Purpose

Initiative State defines the authoritative lifecycle position and next permitted action of one Initiative.

Every Initiative SHALL have exactly one Stage and one Status. The combination governs the role, permitted work, mutable artifacts, approval requirements, and valid transitions.

Initiative State is stored in `initiative.yaml` within the Initiative workspace.

---

# 2. Principles

1. Every Initiative has exactly one authoritative Initiative State.
2. State belongs only to that Initiative and SHALL NOT govern another Initiative.
3. The Orchestrator and specialist agents SHALL read Initiative State before acting.
4. Only the Orchestrator MAY advance or redirect the Initiative lifecycle.
5. Founder approval gates SHALL be represented in Initiative State.
6. Every state change SHALL update `initiative.yaml` and its human-readable `status.md` projection.
7. Pausing or blocking SHALL preserve the state required for deterministic resumption.
8. Completed and cancelled Initiatives SHALL remain permanently traceable.

---

# 3. Canonical Stages

The serialized Stage values are:

1. `RequirementDiscovery`
2. `ArchitectureDiscovery`
3. `MilestonePlanning`
4. `MilestoneExecution`
5. `MilestoneReview`
6. `ArchitectureEvolution`
7. `InitiativeCompletion`

No other Stage value is valid.

---

# 4. Canonical Statuses

The serialized Status values are:

* `Ready` — the current Stage may begin or resume;
* `InProgress` — permitted work is being performed;
* `WaitingForFounder` — clarification or a non-approval Founder decision is required;
* `WaitingForApproval` — the current artifact or review outcome awaits formal Founder approval;
* `Blocked` — execution cannot continue because of a recorded engineering blocker;
* `Paused` — the Founder has temporarily suspended the Initiative;
* `Completed` — the Initiative completed successfully; and
* `Cancelled` — the Founder terminated the Initiative before completion.

`Completed` and `Cancelled` are terminal Status values for the current Initiative execution.

---

# 5. Required State Fields

`initiative.yaml` SHALL contain:

* Initiative Identifier;
* Title;
* Initiative Type;
* Initiative Context;
* Priority;
* Initiative Branch;
* Base Branch;
* Stage;
* Status;
* Previous Status, when required for resumption;
* Current Milestone, when applicable;
* Current Work Item, when applicable;
* Current Artifact, when applicable;
* Pending Approval, when applicable;
* Blocker, when applicable;
* Next Action;
* Created Date; and
* Last Updated Date.

`status.md` SHALL present the same state for human review but SHALL NOT override `initiative.yaml`.

---

# 6. Standard Stage Status Flow

An executable Stage normally follows:

```
Ready
  ↓
InProgress
  ├──→ WaitingForFounder ──→ InProgress
  ├──→ WaitingForApproval ─→ next Stage / InProgress
  ├──→ Blocked ────────────→ previous resumable Status
  ├──→ Paused ─────────────→ previous resumable Status
  └──→ next Stage: Ready
```

When entering `WaitingForFounder`, `WaitingForApproval`, `Blocked`, or `Paused`, the Orchestrator SHALL record the condition and next permitted action.

---

# 7. Canonical Lifecycle

The normal lifecycle is:

```
RequirementDiscovery
        ↓
ArchitectureDiscovery
        ↓
MilestonePlanning
        ↓
MilestoneExecution
        ↓
MilestoneReview
        ↓
ArchitectureEvolution
        ├──→ MilestoneExecution — additional Milestones remain
        └──→ InitiativeCompletion — all Milestones complete
```

Architecture Evolution SHALL occur after every accepted Milestone.

---

# 8. Stage Responsibilities and Normal Transitions

## RequirementDiscovery

**Role:** Requirements Analyst

Produces an approved Requirements Specification.

Normal transition after explicit Founder approval:

* Stage → `ArchitectureDiscovery`
* Status → `Ready`

Founder authorization to proceed with recorded unknowns counts as Requirements approval only when the unknowns, assumptions, and risks are recorded in the approved artifact.

## ArchitectureDiscovery

**Role:** Software Architect

Produces an approved Architecture Document.

Normal transition after explicit Founder approval:

* Stage → `MilestonePlanning`
* Status → `Ready`

## MilestonePlanning

**Role:** Project Planner

Produces an approved Milestone Plan and executable Work Items.

Normal transition after explicit Founder approval:

* Stage → `MilestoneExecution`
* Status → `Ready`

## MilestoneExecution

**Role:** Implementation Engineer, coordinated by the Orchestrator

Executes the current approved Milestone.

Normal transition after all Work Items and Milestone acceptance criteria are complete:

* Stage → `MilestoneReview`
* Status → `Ready`

## MilestoneReview

**Role:** Technical Reviewer

Evaluates the completed Milestone through the Review Discussion Protocol.

After Founder acceptance:

* Stage → `ArchitectureEvolution`
* Status → `Ready`

When additional implementation is required:

* Stage → `MilestoneExecution`
* Status → `Ready`

## ArchitectureEvolution

**Role:** Software Architect

Reviews architectural learning from the accepted Milestone and obtains approval for any resulting architecture updates.

If additional Milestones remain:

* Stage → `MilestoneExecution`
* Status → `Ready`

If all Milestones are complete:

* Stage → `InitiativeCompletion`
* Status → `Ready`

## InitiativeCompletion

**Role:** Orchestrator

Performs final Initiative review, records Product updates and history, and requests final Founder approval.

After approval:

* Stage remains `InitiativeCompletion`
* Status → `Completed`
* remove the Initiative from `development/active-initiatives.yaml`

The state update and Active Initiative portfolio removal are one completion
operation. The Initiative SHALL NOT be treated as closed if either update is
incomplete.

---

# 9. Controlled Return Transitions

Implementation or review may expose an approved assumption that is no longer valid.

The following controlled return transitions are permitted:

* any non-terminal Stage → `RequirementDiscovery` for a material scope or requirements change;
* `MilestoneExecution`, `MilestoneReview`, or `ArchitectureEvolution` → `ArchitectureDiscovery` for a material architectural change; and
* `MilestoneReview` → `MilestoneExecution` for implementation rework.

A controlled return SHALL:

1. record the reason and affected artifacts;
2. preserve completed history;
3. mark invalidated approvals or review batches for renewed review;
4. set the destination Stage to `Ready`; and
5. follow the normal lifecycle again from that Stage.

The Founder SHALL approve material scope changes and architectural baseline changes at their normal approval gates.

---

# 10. Pause and Resume

The Founder MAY pause any non-terminal Initiative.

When paused, the Orchestrator SHALL:

* preserve the current Stage;
* store the current Status as Previous Status;
* set Status to `Paused`;
* preserve all artifacts and execution history; and
* remove the Initiative from the Active Initiative portfolio.

When resumed, the Orchestrator SHALL:

* restore the Initiative to the Active Initiative portfolio;
* restore the preserved Previous Status, or `Ready` when safe resumption requires a new execution cycle; and
* clear Previous Status after successful resumption.

---

# 11. Block and Unblock

When blocked, the Orchestrator SHALL record the blocker, affected work, required resolution, Previous Status, and next permitted action.

After the blocker is resolved, the Orchestrator SHALL restore the preserved Previous Status or set Status to `Ready` when work must be restarted safely.

---

# 12. Cancellation

The Founder MAY cancel any non-terminal Initiative.

Cancellation SHALL:

* preserve the current Stage and all artifacts;
* set Status to `Cancelled`;
* record the cancellation rationale;
* remove the Initiative from the Active Initiative portfolio; and
* stop all further execution.

A cancelled Initiative SHALL NOT resume. Further work requires a new Initiative.

---

# 13. Approval Gates

Founder approval is required for:

* Requirements Specification;
* Architecture Document;
* Milestone Plan;
* Milestone Review;
* Architecture Evolution changes or explicit confirmation that no change is required; and
* Initiative Completion.

Before requesting approval, conversational review batches SHALL be resolved or explicitly deferred.

While Status is `WaitingForApproval`, implementation and lifecycle advancement SHALL stop.

---

# 14. State Update Procedure

## Session Initialization

Before an Initiative is selected, the AI SHALL:

1. read `development/active-initiatives.yaml`;
2. present the active Initiatives to the Founder;
3. discover paused Initiatives from their `initiative.yaml` files;
4. offer explicit **Start a new Initiative** and **Resume a paused Initiative** options; and
5. wait for the Founder to choose.

The AI SHALL NOT silently select an Initiative.

When the Founder selects an active Initiative, the session SHALL bind to that Initiative and check out its Initiative Branch, named according to `development/workspace.md`. The AI SHALL then read `development/initiatives/<initiative>/initiative.yaml` from that branch and confirm that its recorded Initiative Branch matches. A missing branch or a mismatch SHALL be reported to the Founder before any Initiative work.

When the Founder chooses to start a new Initiative, the Orchestrator SHALL invoke Initiative Lifecycle Bootstrap, create the Initiative state, register it in `active-initiatives.yaml`, and bind the session to it.

When the Founder resumes a paused Initiative, the Orchestrator SHALL check out its Initiative Branch, restore its resumable state, register it in `active-initiatives.yaml`, and bind the session to it.

`active-initiatives.yaml` is only the active portfolio index. It SHALL NOT contain or replace the authoritative state held by each Initiative's `initiative.yaml`.

## Initiative Work

Before performing Initiative work, an AI participant SHALL:

1. read `initiative.yaml`;
2. confirm that the session is bound to that Initiative;
3. determine the current Stage and Status;
4. assume the permitted Role;
5. read the required artifacts;
6. perform only permitted work;
7. update permitted artifacts;
8. have the Orchestrator update `initiative.yaml` and `status.md`; and
9. stop at the next protocol boundary.

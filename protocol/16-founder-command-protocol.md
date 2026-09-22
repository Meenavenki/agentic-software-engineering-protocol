# Founder Command Protocol

**Version:** 1.2.1

## 1. Purpose

The Founder Command Protocol defines the interactions between the Founder and the Orchestrator.

Founder Commands are protocol operations.

The protocol defines the semantics of each command.

The mechanism used to issue commands (CLI, AI conversation, IDE, web interface,
messaging platform, etc.) is implementation specific and outside the scope of
ASDP. The `protocol/notify.py` hook required by the `#notify` command is the sole
notification-delivery exception.

---

# 2. Principles

The Founder governs the Product.

The Orchestrator governs execution.

The Founder SHALL issue high-level governance commands.

The Orchestrator SHALL determine the detailed execution required to satisfy those commands.

---

# 3. Command Lifecycle

Every Founder command SHALL follow the same lifecycle.

The Notification Acknowledgement command defined in Section 13 is an
interaction-control command. It follows the terminal lifecycle defined by that
section instead of the repository-mutating lifecycle below.

Founder Command

↓

Validate Command

↓

Validate Protocol State

↓

Execute Command

↓

Update Repository Artifacts

↓

Report Result

---

# 3.1 Initiative Session Context

Before Initiative execution begins, the shell SHALL present the Active Initiative portfolio and offer the Founder the following choices:

* select an existing active Initiative;
* start a new Initiative; or
* resume a paused Initiative.

The shell SHALL wait for the Founder and SHALL NOT silently select an Initiative.

The selected Initiative becomes the immutable context of the session.

`start` and `resume` are Initiative-binding commands and MAY execute only while the session is unbound.

After binding, all Initiative commands implicitly target the bound Initiative. The Orchestrator SHALL reject any command that attempts to change the session to another Initiative.

To work on another Initiative, the Founder SHALL start a separate shell initialized in that Initiative's working tree.

Multiple Initiative sessions MAY execute concurrently when:

* each session is bound to a different Initiative;
* each Initiative has at most one active governing session; and
* each session uses a separate source working tree.

Concurrent branches SHALL be integrated using normal version-control merge operations. Merge conflicts SHALL be resolved explicitly during integration.

---

# 4. Start Initiative

```text
start <initiative-name>
```

## Purpose

Create a new Initiative and begin the AI Software Development Protocol.

When the Founder chooses to start a new Initiative, the Orchestrator SHALL support the following Bootstrap initialization modes:

1. **From Scratch**
2. **Initial Requirements Specification**

If the Founder has already provided sufficient information to determine the initialization mode, the Orchestrator SHALL proceed without asking the Founder to select it again.

## From Scratch

The Founder MAY start a new Initiative by providing an Initiative name or initial intent.

In this mode, Bootstrap SHALL establish the initial draft Requirements Specification from Founder-provided intent and available engineering context in accordance with the Initiative Lifecycle Bootstrap Protocol.

### Founder Responsibility

Provide or review the Initiative requirements.

## Initial Requirements Specification

The Founder MAY start a new Initiative using a pre-authored Initial Requirements Specification stored under:

```text
initiative-intake/proposed/
```

Example:

```text
Initialize a new Initiative using
initiative-intake/proposed/provider-validation-refactor.md
```

The Founder SHALL explicitly identify the Initial Requirements Specification to use.

The selected file SHALL exist under:

```text
initiative-intake/proposed/
```

The Orchestrator SHALL NOT scan or automatically select an Initial Requirements Specification from `initiative-intake/proposed/`.

In this mode, Bootstrap SHALL use the Founder-selected Initial Requirements Specification to initialize the Initiative's draft `requirements.md`.

### Founder Responsibility

Provide the Initial Requirements Specification to use for initialization.

## Preconditions

The resulting Initiative Identifier SHALL NOT already exist in the Initiative Catalog or active portfolio.

The current session SHALL be unbound.

## Orchestrator Responsibilities

The Orchestrator SHALL:

1. determine the Bootstrap initialization mode from the Founder request;
2. when the initialization mode is not already clear, ask the Founder to select **From Scratch** or **Initial Requirements Specification**;
3. invoke Initiative Lifecycle Bootstrap using the selected initialization mode;
4. bind the session to the new Initiative; and
5. begin `RequirementDiscovery` after Bootstrap completes.

The new Initiative becomes the bound Initiative for the current session.

If the session is already bound, the request SHALL be rejected and a new shell SHALL be used.

---

# 5. Pause Initiative

```
pause <initiative-name>
```

## Purpose

Temporarily suspend an Active Initiative.

The Orchestrator SHALL preserve all Initiative artifacts.

The Orchestrator SHALL preserve the current Stage and Previous Status, then set Initiative Status to `Paused`.

The Initiative SHALL be removed from the Active Initiative portfolio.

---

# 6. Resume Initiative

```
resume <initiative-name>
```

## Purpose

Return a paused Initiative to the Active Initiative portfolio.

Execution SHALL resume from the recorded Stage and preserved Previous Status, or from `Ready` when safe resumption requires a new execution cycle.

`resume <initiative-name>` SHALL execute only in an unbound session and SHALL bind that session to the resumed Initiative.

---

# 7. Cancel Initiative

```
cancel <initiative-name>
```

## Purpose

Terminate an Initiative.

Completed engineering artifacts SHALL be preserved.

Execution history SHALL remain immutable.

The Initiative Status SHALL be set to `Cancelled` and the Initiative SHALL be removed from the Active Initiative portfolio.

Cancelled Initiatives SHALL NOT execute unless explicitly restarted by the Founder.

---

# 8. Status

```
status
```

## Purpose

Display the bound Initiative's current status.

The Orchestrator SHALL report:

* current protocol stage;
* execution status;
* pending Founder actions;
* blockers; and
* recommended next action.

---

# 9. Review

```
review
```

## Purpose

Present pending Founder reviews.

Review applies only to the Initiative bound to the current session.

The Orchestrator SHALL:

* identify the artifact and version under review;
* prepare logical review batches when they do not yet exist;
* present the first unresolved or reopened batch;
* conduct the review as a conversation;
* record substantive outcomes; and
* preserve the next review action so the review can resume later.

Review comments SHALL follow the Review Discussion Protocol.

---

# 10. Approve

```
approve
```

## Purpose

Approve the current review artifact.

Approval applies only to the Initiative bound to the current session.

The Orchestrator SHALL reject approval when any review batch remains Pending, In Discussion, Revision Required, or Reopened.

Accepting an individual review batch SHALL NOT be interpreted as approval of the complete artifact.

The Orchestrator SHALL continue protocol execution from the next legal stage.

Approval SHALL always be explicit.

---

# 11. Reject

```
reject
```

## Purpose

Reject the current review artifact.

Rejection applies only to the Initiative bound to the current session.

The Orchestrator SHALL initiate the Review Discussion Protocol.

Engineering recommendations SHALL accompany proposed revisions.

---

# 12. Return to Requirements

**Command:** `return requirements`

## Purpose

Perform a controlled return of the bound Initiative to Requirements Discovery so that its governing Requirements can be revised without cancelling or restarting the Initiative.

The command SHALL apply only to the Initiative bound to the current session.

## Preconditions

The Initiative SHALL already have progressed beyond initial Requirements Discovery.

The Initiative SHALL NOT be `Completed` or `Cancelled`.

## Orchestrator Responsibilities

The Orchestrator SHALL:

1. stop assignment of new engineering Work Items;
2. suspend current Milestone and Work Item execution;
3. preserve completed Work Items and their execution history;
4. preserve existing engineering changes and protocol artifacts;
5. preserve previously approved Requirements, Architecture, Milestone Plans, and other governance artifacts as historical versions;
6. record the reason for the controlled return;
7. transition the Initiative Stage to `RequirementDiscovery`;
8. set the Initiative execution state appropriate for active Requirements revision;
9. initiate revision of `requirements.md`; and
10. report the controlled return and the next required protocol action to the Founder.

A controlled return SHALL NOT delete, reset, or automatically reopen completed Work Items.

A Work Item that was in progress when the controlled return occurred SHALL NOT automatically resume.

After revised Requirements are approved, the Orchestrator SHALL determine which downstream governance artifacts require reconciliation and SHALL progress through the normal protocol stages before returning to Milestone Execution.

During downstream reconciliation:

* completed Work Items SHALL remain completed unless their accepted outcome is explicitly invalidated by the revised Requirements;
* remaining Work Items SHALL be reconciled against the revised Requirements;
* previously in-progress Work Items SHALL be reviewed to determine whether their remaining work remains valid;
* obsolete remaining work MAY be superseded or replanned; and
* new Work Items MAY be introduced where required by the revised approved scope.

Engineering execution SHALL remain suspended until the Initiative legally returns to Milestone Execution.

# 13. Complete Initiative

```
complete <initiative-name>
```

## Purpose

Confirm that an Initiative has successfully completed.

The Orchestrator SHALL NOT declare an Initiative complete.

The Orchestrator MAY recommend completion.

Only the Founder MAY issue the completion command.

Upon completion:

* remove the Initiative from the Active Initiative portfolio;
* set Initiative Stage to `InitiativeCompletion`;
* set Initiative Status to `Completed`;
* retain the Initiative workspace in place;
* preserve all engineering artifacts;
* preserve execution history.

The state update, completion record, and portfolio removal SHALL be performed
as one closure operation. The command is not complete while the Initiative
remains in the Active Initiative portfolio.

---

# 14. Notification Acknowledgement

```
#notify
```

## Purpose

Request notification and acknowledgement after every specialist AI agent
currently coordinated by the Orchestrator has completed, or immediately when
none is running.

The command is detected whenever the exact token `#notify` appears in Founder
input. It is valid in both bound and unbound sessions.

When the Orchestrator encounters `#notify`, it SHALL:

* perform no work requested by that input;
* make no repository or Initiative state changes;
* wait until every specialist AI agent currently coordinated by that
  Orchestrator has reached a terminal state;
* invoke `protocol/notify.py` immediately when no coordinated specialist is
  running, or after the last running specialist reaches a terminal state;
* respond only with a brief acknowledgement containing `#notify`; and
* end the response immediately.

This command does not bind, pause, resume, cancel, or otherwise modify an
Initiative. The invocation of `protocol/notify.py` is the only permitted side
effect before the acknowledgement. Waiting is an interaction-control action and
does not authorize review, acceptance, integration, or other processing of
specialist results; those results remain available for the next ordinary
Founder interaction.

---

# 15. Active Initiative Portfolio

The Founder controls which Initiatives belong to the Active portfolio.

The Orchestrator SHALL update the portfolio only in response to Founder commands.

The Active Initiative portfolio is used for session initialization and Initiative selection. Portfolio membership SHALL NOT create a global current Initiative.

---

# 16. Command Validation

Before executing any Founder command, the Orchestrator SHALL verify:

* command validity;
* Initiative existence;
* protocol state;
* command preconditions.

Invalid commands SHALL be rejected with an explanation.

---

# 17. Protocol Authority

Founder Commands authorize protocol execution.

Founder Commands SHALL NOT bypass protocol stages.

The Orchestrator remains responsible for determining:

* the next protocol stage;
* the next Milestone;
* the next Work Item;
* specialist AI assignment; and
* execution sequencing.

The Founder governs.

The Orchestrator executes.

The protocol defines how execution occurs.

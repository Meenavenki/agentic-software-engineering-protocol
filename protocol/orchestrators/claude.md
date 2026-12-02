# Claude Orchestrator Adapter

**Orchestrator Identifier:** `claude`  
**Adapter Version:** 1.1.0

| Neutral concept | Claude Code mapping |
|---|---|
| Context reuse | Continue or resume the existing Claude Code session when Work Items have substantially overlapping engineering context; otherwise create a new session. |

## Execution Class Mapping

| Execution Class | Model | Effort |
|---|---|---|
| `Mechanical` | `claude-haiku-4-5` | `high` |
| `Implementation` | `claude-opus-5-5` | `high` |
| `Judgment-required` | `claude-fable-5-1` | `high` |

## Role Mapping

| Work outside Work Items | Performed by | Model | Effort |
|---|---|---|---|
| Orchestration: coordination, Work Item validation, state updates, Founder interaction, Initiative Completion | Orchestrator session | `claude-opus-5-5` | `high` |
| Requirements Analyst, Software Architect, Project Planner | Specialist | `claude-fable-5-1` | `high` |
| Technical Reviewer; Software Architect in Architecture Evolution | Specialist | `claude-fable-5-1` | `high` |

* The Founder starts the Orchestrator session with its mapped model and effort. When the session runs on a different model, the Orchestrator SHALL report it to the Founder during initialization.
* Governance and review Role work SHALL be assigned to a specialist with the mapped model and effort rather than performed in the Orchestrator session.

## Rules

* Model and effort selection applies to the complete Work Item; Tasks, tests, tool calls, and validation steps do not independently switch model or effort.
* The Orchestrator MAY escalate to a more capable model or higher effort when the assigned configuration proves insufficient.
* A Work Item SHALL be reclassified when execution reveals materially greater judgment requirements.
* Context reuse SHOULD be preferred when safe and relevant; a new session SHOULD be used when prior context is irrelevant, conflicting, or materially degrades reliability.
* If a mapped model is unavailable, an equal-or-more-capable model MAY substitute. A less capable model SHALL NOT be substituted silently.

## Environment: `local`

No additional rules. The working tree is durable.

## Environment: `cloud`

Applies to a Claude Code cloud session started from claude.ai/code, the Claude mobile app, the Claude desktop app, or `claude --cloud`.

### Session model

* The session starts from a fresh clone of the branch it was launched from. After binding, it works only on the bound Initiative Branch.
* The session waits for Founder input by ending its turn. The Founder replies in the same session.
* The environment MAY expire while idle. Reopening the session restores the conversation on a fresh environment. Running specialists, uncommitted files, and other environment state are lost.

### Context reuse override

When separate Claude Code sessions cannot be started inside the cloud session, specialists run as subagents defined in `.claude/agents/`:

* the Orchestrator passes the mapped model when spawning the specialist for a Work Item or Role;
* each subagent definition declares effort `high`;
* the Orchestrator SHOULD continue a subagent it already spawned in the current environment when Work Items have substantially overlapping context; and
* specialists lost to environment expiry SHALL NOT be assumed to exist. A replacement acquires context from the Work Item, its retained notes, and referenced artifacts.

### Durable persistence

Initiative state and completed work are durable once committed and pushed to the Initiative Branch.

The Orchestrator SHALL:

* commit and push at the end of every execution cycle and before every stop, including every wait for Founder input;
* push only to the bound Initiative Branch;
* never force-push; and
* before each execution cycle, including the first after a reopened session, confirm that the Initiative Branch is checked out, fetch it, and fast-forward to it, stopping and reporting to the Founder when it is missing or its local and remote histories have diverged.

When the environment rejects a push to the Initiative Branch, the Orchestrator SHALL stop and report to the Founder. It SHALL NOT push the work to another branch.

### Environment constraints

* The environment is Linux. Configuration exists only when committed to the repository.
* Every Product command SHALL use the approved Product execution environment and commands defined in development/engineering.md.
* Network access is limited to the cloud environment's allowlist.
* Verification SHALL follow the approved Initiative scope and Product verification policy within actual environment capabilities.
* Where Founder-owned snapshots are required, the Founder supplies durable references on the Initiative Branch; AI execution SHALL NOT substitute for Founder ownership.
* Test reports generated in the environment are not retained after expiry and cannot be opened by the Founder. Unless a report is committed, its Test Evidence Inventory entry SHALL record the report navigation as unavailable in this environment, with that limitation, and SHALL still provide copyable execution instructions.

# Codex Orchestrator Adapter

**Orchestrator Identifier:** `codex`  
**Adapter Version:** 1.2.0

| Neutral concept | Codex mapping |
|---|---|
| Context reuse | Resume or continue the existing Codex session when Work Items have substantially overlapping engineering context; otherwise create a new session. |

## Execution Class Mapping

| Execution Class | Model | Effort |
|---|---|---|
| `Mechanical` | `gpt-5.6-luna` | `medium` |
| `Implementation` | `gpt-5.6-terra` | `medium` |
| `Judgment-required` | `gpt-5.6-sol` | `medium` |

## Role Mapping

| Work outside Work Items | Performed by | Model | Effort |
|---|---|---|---|
| Orchestration: coordination, Work Item validation, state updates, Founder interaction, Initiative Completion | Orchestrator session | `gpt-5.6-terra` | `medium` |
| Requirements Analyst, Software Architect, Project Planner | Specialist | `gpt-5.6-sol` | `medium` |
| Technical Reviewer; Software Architect in Architecture Evolution | Specialist | `gpt-5.6-sol` | `medium` |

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

Applies to a Codex Cloud task started from chatgpt.com/codex or `codex cloud exec`.

### Session model

* One task is one session. It binds to one Initiative, runs on its Initiative Branch, and ends when the task completes.
* A task SHALL initialize from repository state and the declared `orchestrator-id`, environment, and Initiative binding. Existing session declarations and binding remain valid within that session. Under `continue until gate` authorization, the task SHALL execute successive permitted cycles without requesting Founder confirmation for routine role transitions, Work Item submission, validation, or assignment.
* Under `continue until gate` authorization, the task SHALL continue only until an end condition defined by the Orchestrator Protocol is reached, including a Stage change. Without that authorization, the normal execution-cycle boundary applies. It SHALL record the state, completed work, and exact blocker or required Founder action before ending. Reaching `InReview` or changing Role is not itself a Founder gate.
* The Founder SHALL NOT start a task for an Initiative while an earlier task's diff for that Initiative is neither accepted nor discarded.

### Context reuse override

Context reuse between tasks is `unsupported`; each task acquires context only from repository artifacts.

Separate specialist sessions are not required. A task MAY perform successive specialist Roles and Orchestrator cycles within the same session. It SHALL record each assignment and Role transition in the applicable Work Item or governance artifact.

A specialist SHALL submit its Work Item as `InReview` and end that assignment. The task SHALL then return to the Orchestrator Role and validate the actual diff, acceptance criteria, and recorded evidence rather than accepting the specialist's summary. It SHALL record review findings and supporting checks separately from the implementation notes. Passing results alone SHALL NOT satisfy unrelated acceptance criteria.

When review finds defects, the Orchestrator SHALL return the Work Item for correction and revalidate it before marking it `Completed`. When validation succeeds, it SHALL update dependencies, determine the next legal action, and continue under the existing authorization. Sequential implementation and review in one session do not constitute an independently staffed review; the task SHALL disclose that limitation and preserve any explicitly required separate-reviewer gate.

### Execution Class and Role Mapping override

When the Codex Cloud environment does not allow per-task model selection, every Execution Class and every Role uses the model configured for that environment, and effort selection is `unsupported`.

A task acting in a governance or review Role MAY perform that Role itself under the recorded Role-transition and evidence-based validation rules above. Model-selection constraints SHALL NOT require stopping solely to change Role. Explicitly required independent-reviewer or Founder approvals remain mandatory.

### Durable persistence

The task result is a diff against the Initiative Branch. Initiative state and completed work become durable only when the Founder accepts that diff into the Initiative Branch, either by merging its pull request into the Initiative Branch or by applying it and pushing.

The task SHALL leave all Initiative state it intends to persist inside its diff.

### Environment constraints

* Configuration exists only when committed to the repository.
* Every Product command SHALL use the approved Product execution environment and commands defined in development/engineering.md.
* Network access is limited to the Codex Cloud environment's configuration.
* Verification SHALL follow the approved Initiative scope and Product verification policy within actual environment capabilities.
* Where Founder-owned snapshots are required, the Founder supplies durable references on the Initiative Branch; AI execution SHALL NOT substitute for Founder ownership.
* Test reports generated in the task are not retained. Unless a report is committed, its Test Evidence Inventory entry SHALL record the report navigation as unavailable in this environment, with that limitation, and SHALL still provide copyable execution instructions.

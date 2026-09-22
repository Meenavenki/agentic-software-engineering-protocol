# Claude Orchestrator Adapter

**Orchestrator Identifier:** `claude`  
**Adapter Version:** 1.0.0

| Neutral concept | Claude Code mapping |
|---|---|
| Context reuse | Continue or resume the existing Claude Code session when Work Items have substantially overlapping engineering context; otherwise create a new session. |
| Lowest tier | `claude-haiku-4-5` |
| Default tier | `claude-sonnet-5` |
| Highest tier | `claude-opus-5` |
| Effort | `high` for all Execution Classes |

## Execution Class Mapping

| Execution Class | Model | Effort |
|---|---|---|
| `Mechanical` | `claude-haiku-4-5` | `high` |
| `Implementation` | `claude-sonnet-5` | `high` |
| `Judgment-required` | `claude-opus-5` | `high` |

## Rules

* Tier selection applies to the complete Work Item; Tasks, tests, tool calls, and validation steps do not independently switch tiers.
* The Orchestrator MAY escalate to a higher tier or effort level when the assigned configuration proves insufficient.
* A Work Item SHALL be reclassified when execution reveals materially greater judgment requirements.
* Context reuse SHOULD be preferred when safe and relevant; a new session SHOULD be used when prior context is irrelevant, conflicting, or materially degrades reliability.
* If a mapped model is unavailable, an equal-or-higher tier MAY substitute. A lower tier SHALL NOT be substituted silently.

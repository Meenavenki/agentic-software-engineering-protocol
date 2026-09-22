# Codex Orchestrator Adapter

**Orchestrator Identifier:** `codex`  
**Adapter Version:** 1.0.0

| Neutral concept | Codex mapping |
|---|---|
| Context reuse | Resume or continue the existing Codex session when Work Items have substantially overlapping engineering context; otherwise create a new session. |
| Lowest tier | `gpt-5.6-luna` |
| Default tier | `gpt-5.6-terra` |
| Highest tier | `gpt-5.6-sol` |
| Effort | `medium` for all Execution Classes |

## Execution Class Mapping

| Execution Class | Model | Effort |
|---|---|---|
| `Mechanical` | `gpt-5.6-luna` | `medium` |
| `Implementation` | `gpt-5.6-terra` | `medium` |
| `Judgment-required` | `gpt-5.6-sol` | `medium` |

## Rules

* Tier selection applies to the complete Work Item; Tasks, tests, tool calls, and validation steps do not independently switch tiers.
* The Orchestrator MAY escalate to a higher tier or effort level when the assigned configuration proves insufficient.
* A Work Item SHALL be reclassified when execution reveals materially greater judgment requirements.
* Context reuse SHOULD be preferred when safe and relevant; a new session SHOULD be used when prior context is irrelevant, conflicting, or materially degrades reliability.
* If a mapped model is unavailable, an equal-or-higher tier MAY substitute. A lower tier SHALL NOT be substituted silently.

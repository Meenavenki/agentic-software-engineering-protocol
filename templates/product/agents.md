# AGENTS

This repository follows the AI Software Development Protocol.

The operational instructions for AI participants are defined by:

- development/workspace.md
- development/product.md
- development/engineering.md
- development/verification.md
- protocol/01-principles.md
- protocol/14-founder-interaction-protocol.md
- protocol/16-founder-command-protocol.md

The repository is the system of record.

All AI participants SHALL initialize themselves from the repository before handling Founder commands or performing engineering work.

During initialization, the AI SHALL present the active Initiatives plus **Start a new Initiative** and **Resume a paused Initiative** options. It SHALL wait for the Founder to choose and SHALL NOT silently select an Initiative. The session remains bound to the selected, newly created, or resumed Initiative until the shell exits. Work on another Initiative requires a separate shell and source working tree.

Do not run new commands in parallel with in-progress background tasks unless explicitly told to. Wait for running tasks to complete first.

## Sessions and Orchestrators

- A shell is one Orchestrator session: a local terminal session, a cloud session, or a cloud task.
- Each Initiative's source working tree is its Initiative Branch, defined in `development/workspace.md`. After binding, all Initiative work, commits, and pushes SHALL occur on that branch only.
- Every session SHALL declare its `orchestrator-id` before binding to an Initiative, and MAY declare `environment: cloud`. Neither SHALL be inferred. If the Founder has not declared the `orchestrator-id`, the AI SHALL ask before binding. When no environment is declared, the environment is `local`.
- The AI SHALL read the Adapter at `protocol/orchestrators/<orchestrator-id>.md` before binding and follow its mappings together with the section for the declared environment.
- When the environment section defines durable persistence, the AI SHALL make Initiative state durable on the Initiative Branch before every stop, including every wait for the Founder.

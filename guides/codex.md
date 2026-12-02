# Codex Guide

This guide describes how to use Codex with the ASDP-governed Product repository.

---

# Installation

Install Node.js.

Install the Codex CLI.

```bash
npm install -g @openai/codex
```

Authenticate using your OpenAI account.

Verify the installation.

---

# Opening the Repository

Open the ASDP-governed Product repository.

Start Codex from the repository root.

---

# Session Startup

Initialize Codex with:

```
Read development/agents.md and initialize according to ASDP. orchestrator-id: codex. Then wait for my next instruction.
```

Do not provide additional project context unless necessary.

Repository knowledge is expected to provide the required engineering context.

Codex will list the Active Initiatives and offer **Start a new Initiative** and **Resume a paused Initiative**. It will wait for the Founder to choose and will not silently select an Initiative. The selected, newly created, or resumed Initiative remains the context for the entire session.

If no active Initiative exists, Codex will offer to start a new Initiative and remain unbound until the Founder chooses or ends the session.

Do not change Initiative context within a session. Open a new shell in the other Initiative's working tree instead.

Different Initiatives may be developed concurrently in separate working trees. Integrate their branches through the normal version-control merge process and resolve any conflicts explicitly.

---

# Starting a New Initiative

The Founder starts work using:

```
start <initiative-name>
```

Example:

```
start scenario-verification-framework
```

The Orchestrator will:

- discover active Initiatives;
- determine the protocol stage;
- create the Initiative workspace if necessary;
- begin the Requirements Builder when required.

Starting an Initiative binds the current unbound session to it. If the shell is already bound to an Initiative, start the new Initiative from a separate shell.

---

# Continuing Work

To continue work:

```
Continue.
```

or

```
Resume current initiative.
```

The repository provides engineering continuity.

Conversation history is not required.

Continuation always applies to the Initiative selected when the shell was initialized.

---

# Founder Reviews

The Founder reviews engineering artifacts through a focused conversation with the Orchestrator.

The Orchestrator divides an artifact into logical units and presents one review batch at a time. The discussion continues until the batch is resolved or explicitly deferred, then moves to the next batch.

Whenever an Initiative changes or removes existing Product behavior, the Orchestrator will highlight the previous behavior, proposed behavior, rationale, compatibility or migration impact, and required verification.

The repository records substantive comments, engineering rationale, revisions, decisions, and outcomes. It does not preserve a verbatim transcript.

Typical review points include:

- requirements.md
- architecture.md
- milestone-plan.md

Review comments become engineering input.

Accepting a review batch does not approve the artifact. Formal approval occurs only after all logical batches have been resolved or deferred.

---

# Completing an Initiative

Only the Founder declares an Initiative complete.

Completion is initiated using:

```
Complete initiative.
```

or

```
Close initiative.
```

---

# Protocol Changes

Do not modify ASDP unless execution exposes a concrete engineering problem.

Improve the protocol through experience rather than anticipation.

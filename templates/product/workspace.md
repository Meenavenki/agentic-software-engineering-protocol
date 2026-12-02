# WORKSPACE

The Product repository is organized into two distinct areas:

- **Repository Knowledge** — enduring knowledge shared across all engineering work.
- **Development Workspace** — engineering artifacts for active and completed Initiatives.

The repository is the system of record.

Conversation history is not considered engineering knowledge.

---

# 1. Repository Knowledge

Repository Knowledge defines the long-term understanding of the Product.

These artifacts evolve slowly and guide every Initiative.

Examples include:

- product.md
- engineering.md
- verification.md
- workspace.md

Repository Knowledge is shared across the entire repository.

---

# 2. Development Workspace

The Development Workspace contains all engineering work performed using the AI Software Development Protocol (ASDP).

Engineering work is organized into independent Initiatives.

Each Initiative maintains its own engineering artifacts, history, and execution state.

Multiple Initiatives may exist and execute simultaneously.

Each executing Initiative uses an independent shell session and an independent source working tree.

## Initiative Branches

Every Initiative has exactly one Initiative Branch, named:

```text
initiative/<initiative-id>
```

Bootstrap creates the Initiative Branch from a base branch selected by the Founder. The Initiative Branch is the Initiative's source working tree in every session, local or cloud. All Initiative work, commits, and pushes occur on it.

Integration of Initiative Branches is the Founder's responsibility and follows the repository's normal version-control merge process.

## Development Workspace discovery rules:

- Any directory or subdirectory whose name ends with `_old` SHALL be ignored.
- `_old` directories are considered archived or deprecated content and MUST NOT be scanned, indexed, loaded, or used for Initiative discovery, artifact discovery, or engineering context unless the Founder explicitly instructs otherwise.

---

# 3. Repository Structure

```
protocol/
```

Defines the AI Software Development Protocol.

These documents define the engineering workflow and are read-only during normal Initiative execution.

---

```
development/
```

Contains the engineering workspace.

Typical contents include:

- active-initiatives.yaml
- product-backlog.md
- initiatives/
- templates/

---

All remaining directories constitute the Product source.

[Record actual Product source directories and investigation boundaries here.]

---

# 4. Initiative Workspace

Each Initiative is self-contained.

A typical Initiative contains:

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

These artifacts collectively represent the engineering state of the Initiative.

---

# 5. Session Startup

At the beginning of every session the Orchestrator SHALL:

1. Load Repository Knowledge.
2. Discover Active Initiatives.
3. Present the active Initiatives plus **Start a new Initiative** and **Resume a paused Initiative** options.
4. Wait for the Founder to select, start, or resume an Initiative.
5. Bind the session to the selected or newly created Initiative and check out its Initiative Branch.
6. Verify that no other governing session is active for that Initiative.
7. Load the Initiative workspace and its `initiative.yaml`.
8. Continue from the current protocol stage.

Session continuity is established from repository artifacts rather than previous conversations.

The bound Initiative SHALL remain unchanged for the lifetime of the session. Work on a different Initiative requires a new shell initialized in that Initiative's working tree.

If no active Initiative exists, the Orchestrator SHALL offer **Start a new Initiative** and any available paused Initiatives. It SHALL remain unbound until the Founder chooses or ends the session.

`development/active-initiatives.yaml` is the portfolio index used for discovery. Each `development/initiatives/<initiative>/initiative.yaml` is the authoritative execution state for that Initiative.

---

# 6. Initiative Selection

The Founder manages the Initiative portfolio and selects the Initiative context when a shell session begins.

The Orchestrator manages only the Initiative bound to its session.

The protocol SHALL NOT automatically change Initiative context or schedule dependencies between Initiatives.

Multiple Initiatives MAY execute concurrently when every Initiative has its own shell session and source working tree.

Concurrent Initiative branches are integrated using the repository's normal version-control merge process. Conflicts SHALL be resolved explicitly during integration.

---

# 7. Artifact Ownership

Repository Knowledge evolves deliberately.

Initiative artifacts evolve continuously throughout the lifetime of an Initiative.

Founder-owned artifacts include:

- requirements.md

Protocol-managed artifacts include:

- initiative.yaml
- status.md
- architecture.md
- milestone-plan.md
- decision-log.md
- review-discussions.md
- technical-debt.md
- architecture-evolution.md
- completion.md
- work-items/
- milestone-reviews/
- history/

Ownership determines who is responsible for maintaining an artifact, not who may contribute to it.

---

# 8. Orchestrator Responsibilities

The Orchestrator is responsible for:

- presenting Initiatives for Founder selection and governing only the bound Initiative;
- coordinating specialist AI participants;
- maintaining engineering artifacts;
- preserving engineering knowledge;
- enforcing ASDP;
- interacting with the Founder.

Specialist AI participants perform engineering work on behalf of the Orchestrator and do not interact directly with the Founder.

---

# 9. Engineering Knowledge

Engineering knowledge is expected to evolve.

When sufficient knowledge does not exist to continue an Initiative, the Orchestrator shall initiate the appropriate discovery activity defined by ASDP before proceeding.

Engineering decisions are captured as repository artifacts rather than conversation history.

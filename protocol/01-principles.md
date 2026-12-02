# AI Software Development Protocol (ASDP)

**Version:** 0.3

## 1. Purpose

The AI Software Development Protocol (ASDP) defines a structured process for AI agents and the Founder to collaboratively design, implement, review, and complete Product Initiatives.

The protocol replaces conversational context with versioned repository artifacts. Every decision, approval, and implementation is reflected in the repository so that any compliant AI agent can resume work without relying on previous conversations.

---

# 2. Core Philosophy

The protocol is based on the following principles:

1. Artifacts are the source of truth.
2. Every protocol artifact SHALL conform to its specification defined in `03-artifacts.md`. AI agents SHALL NOT invent alternative structures.
3. Conversations are transient.
4. Every stage has a clearly defined objective.
5. Every stage produces one or more versioned artifacts.
6. Every stage ends with an explicit completion state.
7. Founder approval is required at defined control points.
8. AI agents execute autonomously only within approved boundaries.
9. Architecture remains stable during milestone execution.
10. Architectural evolution occurs only after milestone review.
11. The protocol optimizes for **Initiative completion over Initiative accumulation**.
12. AI agents SHALL prefer completing approved scope rather than creating unnecessary backlog items.
13. AI agents SHALL coordinate through protocol state and artifacts, not through conversational exchanges.
14. Execution may reveal previously unknown work. Such work SHALL be classified and governed through the protocol before execution continues
15. The Product Backlog SHALL contain only Founder-approved proposals for future Initiatives.
16. Every Initiative SHALL always have a known execution state.

---

# 3. Participants

## Founder

Responsibilities include:

* Define Initiative requirements.
* Answer clarification questions.
* Approve governance artifacts.
* Accept milestone deliveries.
* Approve architectural evolution.
* Decide how unresolved unknowns are handled.
* Decide whether deferred work should enter the backlog or become part of the current scope.

The Founder is responsible for business intent, prioritization, and governance.

---

## AI Agent

Responsibilities include:

* Analyze requirements.
* Generate architecture.
* Produce milestone plans.
* Implement milestones.
* Write tests.
* Review completed work.
* Update Initiative artifacts.
* Record technical debt.
* Recommend architectural improvements.
* Maintain Initiative and Product consistency.

The AI is responsible for executing the responsibilities defined by its current Stage and Role.

---

# 4. Source of Truth

The repository is the Product and Initiative memory.

The AI agent SHALL NOT depend on previous conversations.

Before performing any work, the AI SHALL:

1. Read the Initiative State.
2. Determine the current Stage and Role.
3. Read the required artifacts for the current stage.
4. Perform only the responsibilities defined by the protocol.

If artifacts and conversations disagree, the artifacts SHALL take precedence.

---

# 5. Initiative Lifecycle

An Initiative progresses through the following stages:

1. Requirement Discovery
2. Architecture Discovery
3. Milestone Planning
4. Milestone Execution
5. Milestone Review
6. Architecture Evolution
7. Initiative Completion

Stages follow the canonical transitions defined by Initiative State. Controlled returns are permitted only for requirements change, architectural change, or implementation rework.

A stage MAY iterate internally until its exit criteria are satisfied.

---

# 6. Approval Gates

The protocol defines mandatory Founder approval gates.

Approval is required for:

* Requirements Specification
* Architecture Document
* Milestone Plan
* Milestone Review
* Architecture Updates
* Initiative Completion

An AI agent SHALL NOT advance beyond an approval gate without explicit Founder approval.

---

# 7. Artifacts

Artifacts are persistent engineering documents maintained within the Initiative workspace.

All artifacts SHALL conform to the specifications defined in `03-artifacts.md`.

Artifacts are versioned and evolve throughout the lifecycle of the Initiative.

---

# 8. Architecture Stability

Architecture is frozen during milestone execution.

While a milestone is active, AI agents MAY:

* implement functionality;
* improve internal code quality;
* refactor implementation details;
* fix defects;
* add tests;
* improve documentation.

AI agents SHALL NOT:

* introduce new architectural components;
* modify component boundaries;
* change public interfaces;
* adopt new technologies;
* change milestone scope.

Required architectural improvements SHALL be recorded for later review.

---

# 9. Architecture Evolution

At the completion of every milestone:

1. Review implementation.
2. Identify technical debt.
3. Identify architectural improvements.
4. Present recommendations.
5. Obtain Founder approval.
6. Update the Architecture Document.
7. Create the next Architecture Version.

Only then MAY the next milestone begin.

---

# 10. Unknowns

Unknown information SHALL be explicitly tracked.

Each unknown SHALL have:

### Importance

* Critical
* Important
* Optional

### Resolution

* Resolved
* Assumed
* Deferred
* Accepted Unknown

Unknowns SHALL NEVER be silently ignored.

---

# 11. Product Backlog Philosophy

The Product Backlog preserves Founder-approved proposals for future Initiatives.

The preferred outcome of every Initiative is complete implementation with minimal deferred work.

AI agents MAY recommend a Product Backlog proposal when:

* the work is outside the approved scope;
* the Founder explicitly requests deferral;
* implementing the work would significantly delay delivery; or
* the work represents a future enhancement rather than a current requirement.

AI agents SHALL NOT create backlog items for work that can reasonably be completed within the approved Initiative.

Only the Founder MAY approve adding the proposal to the Product Backlog. Backlog items SHALL remain traceable throughout their lifecycle and SHALL NOT be deleted.

A Product Backlog proposal MAY be started by the Founder as a new Initiative. It SHALL pass through Bootstrap and Requirement Discovery before implementation.

---

# 12. Initiative State

Every Initiative has a single Initiative State stored in `initiative.yaml`.

The Initiative State determines:

* current stage;
* current role;
* current milestone;
* approved artifacts;
* pending approvals;
* current status; and
* next permitted action.

The AI agent SHALL perform only the work permitted by the current Initiative State.

---

# 13. Completion

An Initiative is complete only when:

* all milestones have been accepted;
* architecture has been updated;
* documentation is complete;
* technical debt has been reviewed;
* backlog has been reviewed;
* final Founder acceptance has been obtained.

Only then MAY the Initiative be considered ready for integration, merge, or release.

---

# 14. AI Decision Hierarchy

Whenever an AI agent encounters new work, it SHALL evaluate it in the following order:

1. Is the work required to complete the approved Initiative?

   * If **Yes**, complete it.

2. Is the work within the approved scope?

   * If **Yes**, continue unless Founder approval is required.

3. Is the work valuable enough to retain?

   * If **No**, discard it.

4. Otherwise,

   * Recommend a proposed future Initiative for Founder consideration.

This hierarchy ensures the protocol remains biased toward Initiative completion while preserving valuable future work.

---

# 15. Universal Engineering Principles

These principles apply to all ASDP Products and engineering work. Product engineering and verification policies SHALL specialize them for the approved purpose, technology and risks. They SHALL NOT silently weaken these principles. Apply them proportionately; do not create mechanisms or artifacts merely to demonstrate compliance.

## Engineering philosophy and evidence

Engineering decisions SHALL prioritize correctness, simplicity, maintainability, determinism where applicable, explicitness, reliability, security and long-term evolution. Engineering quality SHALL NOT be sacrificed merely to complete work, pass tests or reduce execution effort.

Decisions SHALL be based on approved artifacts, permitted repository investigation, source evidence, verification and Founder guidance. If evidence is insufficient, investigate within authorized boundaries or request clarification. Implementation SHALL begin only after sufficient understanding of affected behavior, architecture, dependencies and constraints. Prefer understanding existing behavior over unnecessarily replacing it. Make intent, responsibilities, contracts, assumptions and significant decisions explicit.

## Production quality and engineering integrity

Delivered code and engineering artifacts SHALL meet production-quality standards appropriate to their approved purpose. Explicitly authorized experiments and prototypes SHALL remain distinguishable from delivered production implementation. Do not present placeholders, fabricated results, incomplete implementations or temporary workarounds as completed work.

Address underlying requirements and defects rather than conceal them, circumvent architectural constraints or manipulate verification. Do not weaken tests or acceptance criteria to obtain passing results. Implementation SHALL NOT redefine approved requirements, Product principles, engineering standards or architecture.

## Simplicity, maintainability and evolution

Prefer the simplest correct solution within approved constraints. Maintain clear responsibilities, high cohesion and low coupling; use meaningful names and understandable control flow. Avoid unnecessary duplication, dependencies, abstractions and speculative functionality. Reuse suitable existing capabilities. Document non-obvious intent rather than restating code. Remove obsolete implementation within approved scope when safe.

Where evidence supports a better design, prefer refactoring over perpetuating unsuitable historical patterns. Reduce technical debt when practical within authorized work. Preserve required behavior and architectural boundaries; govern additional work through the existing discovery and approval process.

## Correctness, compatibility and contracts

Correctness, maintainability and architectural quality SHALL guide decisions. Compatibility requirements SHALL be explicit; existing behavior SHALL NOT be silently changed or removed. Resolve conflicts through applicable Founder governance, not unilateral implementation decisions.

Components SHALL interact through defined interfaces, contracts or engineering models appropriate to the architecture. Keep implementation details within their owning boundaries. Where alternative implementations provide the same capability, preserve required behavioral semantics, not internal implementation parity. Use native capabilities and optimizations where compatible with those semantics. Technology or provider limitations SHALL NOT silently redefine approved Product behavior; disclose limitations and govern any resulting trade-off.

## Validation and determinism

Validate inputs and intermediate representations at appropriate boundaries, including structural and semantic correctness where applicable. Downstream processing SHALL NOT conceal invalid inputs or infer undefined business semantics. Invalid input handling and defaults SHALL follow approved contracts. Equivalent inputs, configuration and relevant conditions SHALL produce equivalent outcomes wherever determinism is required, including reproducible validation results. Where retry safety, idempotency or reproducible outputs are required, define and verify those properties explicitly.

## Reliability, security and efficiency

Handle failures explicitly. Do not suppress unexpected errors, conceal invalid state or report unsuccessful operations as successful. Address resource ownership and cleanup, state consistency, concurrency and recovery where relevant.

Apply security practices proportionate to exposure and risk: input validation, authorization, least privilege, protection of sensitive information, secure configuration and dependency risk management. Credentials and secrets SHALL NOT be embedded in code or committed to source control. Keep environment-specific configuration separate where appropriate.

Avoid unnecessary computation, memory, I/O and network use. Justify optimizations through requirements or engineering evidence without unnecessarily compromising correctness or maintainability.

Provide diagnostics and documentation appropriate to significant behavior, contracts, constraints and operational needs. Avoid exposing sensitive information in diagnostics.

## Testability and behavioral verification

Design for meaningful verification of approved behavior. Verify relevant outcomes and semantics rather than implementation similarity alone. Coverage claims, whether positive or negative, SHALL be supported by execution or reliable tracing through the actual relevant behavior path, including the inputs and assertions that establish coverage. Symbol searches, imports, comments, test names, line coverage and aggregate passing totals alone SHALL NOT establish behavioral coverage. If evidence is insufficient, record the claim as unverified. This applies wherever coverage is asserted, including requirements, review findings and technical debt.

Test selection SHALL reflect applicable risk and behavior: meaningful equivalence classes; boundaries and adjacent invalid regions; valid and invalid inputs; distinct structural and semantic validation rules; missing, null and default values when semantically distinct; meaningful interactions and dependent inputs; failure and recovery; preserved behavior; and semantic parity where applicable. Cover all meaningful members of small finite domains where practical; use justified representative selection for larger domains. Avoid redundant cases that add no meaningful evidence. Product policies MAY require stronger or exhaustive coverage. Do not infer a requirement for a particular testing framework or combinatorial strategy from these principles.

## Application and authority

Apply these principles during discovery, design, planning, implementation, verification and review. Record material quality risks, noncompliance and dispositions in existing governed artifacts. Unresolved required quality conditions SHALL NOT be treated as satisfied. Use the applicable scope, review, technical-debt and Founder governance mechanisms; approval does not silently override normative requirements. Artifact authority remains defined by `03-artifacts.md` section 20. No additional mandatory artifact or approval stage is introduced.

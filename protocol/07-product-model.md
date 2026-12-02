# Product Model

**Version:** 1.1.0

## 1. Purpose

The Product Model defines the core entities managed by the AI Software Development Protocol (ASDP).

ASDP manages the continuous evolution of a software Product through independently executable Initiatives.

An Initiative represents a governed body of work that contributes to the evolution of the Product.

This specification defines the relationship between Products, Initiatives, Milestones, and Work Items.

---

# 2. Principles

The Product Model SHALL adhere to the following principles.

1. Every ASDP repository represents exactly one Product.
2. A Product evolves continuously throughout its lifetime.
3. A Product SHALL NOT have a lifecycle state.
4. Every Initiative belongs to exactly one Product.
5. Every Initiative has one complete protocol execution.
6. Every Initiative SHALL retain its identity throughout its lifetime.
7. Protocol execution SHALL occur at the Initiative level.
8. The Product SHALL remain the authoritative context for every Initiative.
9. Different Initiative types SHALL follow the same protocol lifecycle.
10. Multiple Initiatives MAY be active and execute concurrently.
11. Concurrent Initiatives SHALL execute in separate sessions and separate source working trees.
12. Cross-Initiative execution dependencies are outside the supported execution model.

---

# 3. Product

A Product represents the software system being developed.

The Product is the highest-level entity managed by ASDP.

The Product provides the long-lived context within which Initiatives evolve.

A Product SHALL contain:

* Product Identity
* Product Vision
* Product Architecture in `development/product.md`
* Initiative Catalog represented by `development/initiatives/`
* Product Backlog
* Decision Log
* Initiative Completion History

The Product SHALL NOT participate in the protocol lifecycle.

---

# 4. Initiative

An Initiative represents a protocol-managed body of work.

An Initiative contributes to the evolution of the Product.

An Initiative MAY introduce new capabilities, improve existing capabilities, refactor implementation, or perform any other governed engineering activity.

Every Initiative SHALL:

* have a unique identity;
* have a defined objective;
* produce measurable outcomes;
* execute through the ASDP lifecycle; and
* maintain complete execution history.

---

# 5. Initiative Types

ASDP does not restrict the types of Initiatives.

Common Initiative types include:

* Feature
* Refactoring
* Infrastructure
* Testing
* Documentation
* Performance
* Security
* Bug Fix
* Migration
* Research
* Spike
* Technical Debt

Products MAY define additional Initiative types when appropriate.

Initiative type SHALL NOT alter protocol behavior.

---

# 6. Initiative Identity

Every Initiative SHALL have a unique identifier.

Initiative identity SHALL remain constant throughout its lifetime.

Completion of an Initiative SHALL NOT remove it from the Product.

Completed Initiatives SHALL NOT re-enter execution. Follow-up work SHALL use a new Initiative linked to the completed Initiative when traceability is useful.

---

# 7. Initiative Contribution

Each Initiative contributes one governed change to Product evolution.

The Initiative SHALL preserve all approved versions created during its execution.

Examples include:

* enhancement;
* refactoring;
* architectural improvements;
* performance improvements;
* security improvements;
* functional expansion; and
* maintenance.

Follow-up enhancement, refactoring, performance, security, expansion, or maintenance work SHALL use a new Initiative and MAY reference the originating Initiative.

---

# 8. Milestones

Every Initiative SHALL be decomposed into one or more Milestones.

Milestones define the major delivery objectives for an Initiative.

Milestones SHALL execute sequentially unless explicitly permitted otherwise.

Completion of all Milestones completes the current Initiative execution.

---

# 9. Work Items

Work Items are the smallest executable units of work.

Every Work Item SHALL belong to exactly one Milestone.

Every Milestone SHALL belong to exactly one Initiative.

Only Work Items are executable.

---

# 10. Initiative Relationships

Initiatives are planned and executed independently.

ASDP SHALL NOT schedule one Initiative as an execution dependency of another Initiative.

When an Initiative cannot proceed without the outcome of another Initiative, the Founder SHALL defer or pause it until that outcome has been integrated into the Product. Once integrated, the dependency is Product context rather than an active cross-Initiative dependency.

Concurrent Initiatives MAY modify overlapping Product areas. Their isolated working trees SHALL be integrated through the repository's normal version-control merge process. Conflicts SHALL be resolved explicitly during integration.

---

# 11. Product Backlog

The Product Backlog belongs to the Product.

The Product Backlog contains proposed Initiatives that have not yet entered active protocol execution.

Only the Founder MAY approve adding a proposed Initiative to the Product Backlog. Once started, the Initiative SHALL pass through Bootstrap and become part of the Initiative Catalog.

---

# 12. Initiative Catalog

The Initiative Catalog is the collection of Initiative workspaces under `development/initiatives/`. It does not require a separate catalog artifact.

Each Initiative SHALL record:

* Initiative Identifier
* Name
* Type
* Current Version
* Current Status
* Current Protocol Stage
* Last Updated

Each Initiative's `initiative.yaml` and `completion.md`, together with repository history, represent the complete Initiative Catalog and engineering history of the Product. `active-initiatives.yaml` indexes only the active subset.

---

# 13. Traceability

ASDP SHALL maintain complete traceability throughout the Product.

Every Work Item SHALL be traceable to:

Work Item

↓

Milestone

↓

Initiative Execution

↓

Initiative

↓

Product

Every engineering artifact SHALL ultimately trace back to an Initiative.

---

# 14. Product Evolution

Products evolve through the completion of Initiatives.

Multiple Initiative types collectively contribute to Product evolution.

The completion of one Initiative SHALL NOT directly advance or modify the lifecycle state of other Initiatives.

The Product remains continuously active throughout its lifetime.

---

# 15. Orchestrator Responsibilities

An Orchestrator session manages one Initiative's contribution to Product evolution.

The Orchestrator SHALL:

* maintain awareness of the Product;
* remain bound to the Initiative selected during session initialization;
* execute that Initiative according to its current protocol state;
* coordinate Milestones and Work Items;
* update Product metadata when required; and
* preserve consistency across all Initiatives.

Multiple Orchestrator sessions MAY operate concurrently for different Initiatives. Each session SHALL use a separate working tree and SHALL NOT change its bound Initiative.

The Orchestrator SHALL coordinate Product evolution without disrupting other active or completed Initiatives.

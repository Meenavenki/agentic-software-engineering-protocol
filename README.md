# AI Software Development Protocol (ASDP)

ASDP is a repository-driven software engineering protocol for building software with AI coding agents.

Instead of treating an AI conversation as the source of engineering context, ASDP stores requirements, architecture, execution state, decisions, work items, verification evidence, and review outcomes as version-controlled repository artifacts.

The repository becomes the persistent engineering memory of the project.

This allows an AI agent to reconstruct the current engineering state, perform a bounded task, record its results, and hand execution to another agent or a future session without depending on conversation history.

## Why ASDP

AI coding agents are effective at implementation, but sustained software development introduces broader engineering problems:

* context grows continuously across long conversations;
* important decisions become buried in conversation history;
* agents may investigate substantially more code than a task requires;
* implementation can begin before requirements or architecture are understood;
* generated changes may be accepted without independent verification;
* different kinds of work require different levels of reasoning;
* failures and newly discovered work need controlled handling;
* human review needs clear decision points.

ASDP treats these as software-engineering and orchestration problems rather than prompt-engineering problems.

## Core Principles

### Repository as Memory

Conversation history is transient.

Engineering knowledge is captured in version-controlled artifacts that form the system of record. An agent reconstructs its working context from the repository rather than requiring the complete history of previous AI interactions.

### Bounded Context

Agents acquire the engineering knowledge required for the current objective rather than loading or investigating the entire repository by default.

Existing code is investigated within explicitly defined boundaries, with expansion driven by evidence.

### Structured Work

Engineering work is decomposed into independently executable and reviewable Work Items.

Work Items are classified by both their engineering type and the level of judgment required, allowing execution strategy and agent capability to be matched to the task.

### Explicit State

Every Initiative has an authoritative lifecycle state defining:

* the current engineering stage;
* permitted work;
* required artifacts;
* pending approvals;
* blockers;
* the next permitted action.

This enables deterministic continuation across AI sessions.

### Specialist Agents

ASDP separates orchestration from specialist engineering responsibilities.

Depending on the lifecycle stage, agents may operate as:

* Requirements Analyst
* Software Architect
* Project Planner
* Implementation Engineer
* Test Engineer
* Technical Reviewer
* Release Reviewer

An Orchestrator coordinates these roles and maintains protocol state.

### Verification and Independent Review

Implementation completion is not equivalent to acceptance.

Work is evaluated against explicit acceptance criteria and verification evidence. Milestones undergo a separate technical review covering implementation quality, architecture compliance, test evidence, regression risk, technical debt, and discovered work.

### Human Governance

AI agents operate autonomously within approved boundaries.

Human approval is required at defined governance points, particularly where requirements, architecture, scope, or significant engineering decisions are involved.

The objective is controlled autonomy rather than unrestricted autonomy.

## Lifecycle

An Initiative progresses through a governed engineering lifecycle:

```text
Requirement Discovery
        ↓
Architecture Discovery
        ↓
Milestone Planning
        ↓
Milestone Execution
        ↓
Milestone Review
        ↓
Architecture Evolution
        ↓
Initiative Completion
```

Controlled returns are permitted when implementation reveals requirements changes, architectural changes, or necessary rework.

## Context and Inference Efficiency

ASDP is designed to avoid repeatedly providing an agent with all available project information.

Several mechanisms contribute to this:

* repository artifacts replace accumulated conversational context;
* agents read artifacts relevant to their current stage and task;
* source investigation begins within a defined code subset;
* repository exploration expands only when evidence requires it;
* related work may execute sequentially when doing so allows engineering context to be reused;
* independent work may execute concurrently when separate context acquisition is justified;
* work is classified according to the engineering judgment it requires.

This makes context selection and model capability part of the engineering workflow rather than leaving them implicit in individual prompts.

## Protocol Structure

The `protocol/` directory contains the normative ASDP specification.

```text
protocol/
├── 00-initiative-lifecycle-bootstrap.md
├── 01-principles.md
├── 02-initiative-state.md
├── 03-artifacts.md
├── 04-requirements.md
├── 05-work-management.md
├── 06-orchestrator.md
├── 07-product-model.md
├── 08-architecture-discovery.md
├── 09-milestone-planning.md
├── 10-milestone-execution.md
├── 11-milestone-review.md
├── 12-architecture-evolution.md
├── 13-initiative-completion.md
├── 14-founder-interaction-protocol.md
├── 15-review-discussion-protocol.md
├── 16-founder-command-protocol.md
└── 17-engineering-investigation-protocol.md
```

## Example: Orthogonal Test Framework

The `examples/` directory contains an engineering example developed using the protocol.

The Orthogonal Test Framework demonstrates an approach to constructing meaningful verification scenarios without attempting to enumerate an entire input space.

Input domains are partitioned according to meaningful equivalence classes, boundaries, structural differences, and interactions. Representative values are then selected to provide useful coverage while avoiding redundant combinations.

The example provides a concrete illustration of applying structured engineering, implementation, and verification practices rather than presenting ASDP only as a theoretical process.

## Using ASDP

ASDP is designed to be usable with AI coding agents capable of working directly with a software repository.

The protocol itself is model-independent. It has been used with coding-agent environments including Claude Code and OpenAI Codex.

`AGENTS.md` provides the repository-level entry point for an AI participant. From there, the agent initializes itself from repository state and follows the appropriate ASDP protocol stage.

## Status

ASDP is an evolving engineering protocol.

Its development follows the same principle it applies to software engineering: protocol changes should arise from observed limitations during real execution rather than speculative process design.

The goal is not to maximize process.

The goal is to provide enough structure for AI agents to perform sustained software engineering work while preserving engineering context, traceability, verification, and human control.

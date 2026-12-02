# AI Software Development Protocol (ASDP)

This repository implements the AI Software Development Protocol (ASDP), a repository-driven software engineering process designed for developing and maintaining software Products.

Unlike traditional prompt-driven AI development, ASDP places engineering knowledge inside version-controlled repository artifacts rather than conversation history.

The repository is the system of record.

## Objectives

ASDP exists to:

- provide a repeatable engineering workflow for AI participants;
- preserve engineering knowledge across sessions;
- support multiple concurrent Initiatives;
- enable Founder-driven engineering reviews;
- ensure engineering decisions are captured as repository artifacts.

## Repository Philosophy

Engineering knowledge is divided into two categories.

### Repository Knowledge

Repository-wide knowledge that evolves slowly.

Examples include:

- product.md
- engineering.md
- workspace.md
- verification.md
- agents.md

These documents define enduring knowledge shared across all Initiatives.

### Initiative Knowledge

Engineering knowledge specific to a single Initiative.

Typical artifacts include:

- initiative.yaml
- requirements.md
- architecture.md
- milestone-plan.md
- status.md
- decision-log.md
- review-discussions.md
- technical-debt.md
- architecture-evolution.md
- completion.md
- milestone-reviews/

## Execution Philosophy

The Founder starts Initiatives.

The Orchestrator governs protocol execution.

Specialist AI participants perform engineering work.

Each shell session is bound to one Initiative and uses a separate source working tree. Multiple Initiative sessions may execute concurrently, and their branches are integrated through normal version-control merge operations.

Engineering discussions are expected to converge into repository artifacts.

Conversation history is not considered engineering knowledge.

## Protocol Evolution

ASDP evolves through execution.

Protocol improvements should only be introduced when engineering work exposes concrete limitations.

Avoid speculative protocol design.

Prefer simplification over additional process.

Repository documents should capture enduring engineering decisions rather than general software engineering advice.

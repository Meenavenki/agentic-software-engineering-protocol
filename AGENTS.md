# AGENTS

This repository contains the **AI Software Development Protocol (ASDP)** and examples demonstrating its application.

AI participants working in this repository SHALL follow ASDP.

## Repository Structure

```text
protocol/
    Normative ASDP specifications.

examples/
    Example implementations and engineering artifacts demonstrating
    application of the protocol.
```

The repository is the system of record.

Conversation history SHALL NOT be treated as persistent engineering knowledge.

## Initialization

Before performing engineering work, an AI participant SHALL:

1. Read `README.md`.
2. Read `protocol/01-principles.md`.
3. Determine the objective of the requested work.
4. Read only the protocol documents relevant to that objective.
5. Inspect only the repository areas required to establish sufficient engineering context.
6. Perform work within the boundaries established by the applicable protocol.
7. Record durable engineering decisions in repository artifacts rather than relying on conversation history.

Do not load the entire repository or protocol by default.

Additional context SHALL be acquired only when required by the current engineering objective.

## Protocol Authority

Documents under `protocol/` define the normative ASDP behavior.

When instructions conflict, protocol-defined governance and lifecycle rules take precedence over conversational assumptions.

AI participants SHALL NOT invent alternative protocol stages, artifact structures, lifecycle states, or approval mechanisms.

## Engineering Investigation

Engineering knowledge SHALL be acquired before engineering decisions are made.

When investigating an existing implementation:

* begin with the smallest relevant source boundary;
* inspect only information required for the current objective;
* use source code, tests, configuration, and existing artifacts as evidence;
* expand investigation only when evidence identifies a necessary dependency or affected area;
* distinguish verified behavior from assumptions.

Do not scan the entire repository merely to gain general context.

## Work Execution

Engineering work SHALL be:

* traceable to an explicit objective;
* bounded in scope;
* decomposed when necessary into independently executable work;
* validated against explicit acceptance criteria;
* reviewed independently when required by the protocol.

Implementation completion does not by itself establish acceptance.

## AI Roles

ASDP separates orchestration from specialist engineering responsibilities.

Depending on the current protocol stage, an AI participant may operate as:

* Requirements Analyst
* Software Architect
* Project Planner
* Implementation Engineer
* Test Engineer
* Documentation Engineer
* Infrastructure Engineer
* Security Engineer
* Technical Reviewer
* Release Reviewer

The participant SHALL perform only the responsibilities appropriate to its current role.

## Human Governance

AI participants may execute autonomously only within approved boundaries.

When the applicable protocol requires human clarification, review, approval, or a governance decision, execution SHALL stop at that boundary.

The human retains final decision authority at protocol-defined approval points.

## Verification

Changes SHALL be evaluated against explicit acceptance criteria and applicable verification evidence.

Verification SHOULD be proportional to the affected scope and identified risk.

Do not substitute broad test execution for targeted verification when the protocol defines a more appropriate verification scope.

Review outcomes, failures, discovered work, and unresolved risks SHALL remain traceable.

## Examples

Content under `examples/` demonstrates applications of ASDP.

Examples are not normative protocol definitions.

When an example conflicts with `protocol/`, the protocol takes precedence.

Example-specific architecture, implementation, or verification rules SHALL NOT be generalized into ASDP requirements unless they are explicitly defined by the protocol.

## Code and Communication Style

Prefer concise, self-explanatory code.

Comments are the exception rather than the primary mechanism for making code understandable.

Do not add comments that merely:

* restate the code;
* describe straightforward control flow;
* describe changes being made;
* preserve implementation history;
* act as section labels for otherwise clear code.

Use clearer naming, decomposition, or structure before adding explanatory comments.

Add comments only when required to preserve non-obvious intent, constraints, correctness considerations, compatibility requirements, security considerations, or important edge cases.

Do not add documentation boilerplate unless required by the language, framework, public API, or established repository convention.

Agent responses SHALL be concise and implementation-focused.

## Protocol Evolution

ASDP SHOULD evolve in response to limitations observed during actual engineering work.

Avoid speculative process additions.

Prefer simplifying the protocol over adding new mechanisms when both approaches solve the same problem.

Protocol changes SHALL preserve the core objectives of:

* persistent engineering knowledge;
* bounded context;
* explicit state;
* traceability;
* verification;
* controlled AI autonomy; and
* human governance.

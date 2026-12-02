# Requirement Discovery Protocol

**Version:** 1.1.0

## 1. Purpose

Requirement Discovery transforms the draft Initiative request created during Bootstrap into an approved Requirements Specification.

This stage establishes a shared understanding between the Founder and the AI before architectural design begins.

The objective is not to eliminate every unknown but to identify, classify, and manage unknowns so that informed decisions can be made.

---

# 2. Trigger

This stage begins when:

* Initiative Stage = `RequirementDiscovery`
* Initiative Status = `Ready`

---

# 3. AI Role

**Requirements Analyst**

The AI SHALL assume the role of a Requirements Analyst for the duration of this stage.

---

# 4. Inputs

The AI SHALL read:

* `initiative.yaml`
* Requirements Specification (if it already exists)
* Decision Log
* Product Backlog
* Founder-supplied Initiative intent
* Founder-provided Code Subset, when the Initiative involves existing Product code

For an Existing Capability, the AI MAY read relevant prior Architecture, Milestone, source, test, and review artifacts as evidence of current Product behavior. Prior artifacts SHALL NOT override the Requirements Specification being reviewed.

---

# 5. Objectives

The AI SHALL:

1. Understand the business objective.
2. Determine Initiative scope.
3. Identify functional requirements.
4. Identify non-functional requirements.
5. Identify constraints.
6. Identify assumptions.
7. Identify unknowns.
8. Identify risks.
9. Establish the Code Subset for existing Product code.
10. Define Initiative-level Verification Scope and success criteria.
11. Recommend scope improvements where appropriate.

---

# 6. Execution Flow

The Requirements Analyst SHALL perform the following sequence.

## Step 1

Read all input artifacts.

---

## Step 2

Analyze the submitted Initiative request.

Identify:

* Business goals
* Actors
* Functional requirements
* Non-functional requirements
* Constraints
* Dependencies
* Risks
* Code Subset
* Verification expectations

---

## Step 3

Identify Unknowns.

Every unknown SHALL be classified.

### Importance

* Critical
* Important
* Optional

### Resolution

* Resolved
* Assumed
* Deferred
* Accepted Unknown

---

## Step 4

Determine whether clarification is required.

If clarification is required:

* Update the Requirements Specification.
* Generate clarification questions.
* Update Initiative State.
* Stop.

---

## Step 5

If clarification is not required:

Complete the Requirements Specification.

---

## Step 6

Validate the Requirements Specification.

Verify:

* Initiative Objective defined.
* Scope defined.
* Functional Requirements complete.
* Constraints documented.
* Success Criteria defined.
* Code Subset defined when existing Product code is involved.
* Verification Scope distinguishes Initiative Tests, Targeted Existing Tests, and Founder Full-Suite Verification.
* Unknowns classified.

---

## Step 7

Update Initiative State.

---

## Step 8

Stop.

---

# 7. Code Subset

For an Initiative involving existing Product code, the Requirements Specification SHALL define a Code Subset provided by the Founder.

The Code Subset MAY contain:

* repository folders;
* individual files;
* a combination of folders and files; or
* the entire Product source when the Founder explicitly chooses the whole source tree as the Code Subset.

A Code Subset is a deliberate Founder-selected investigation boundary; it is not required to be smaller than the Product source.

The Code Subset establishes the initial source investigation boundary for the Initiative. Requirements Discovery and subsequent engineering investigation SHALL begin within this subset rather than scanning the entire Product source.

Repository Knowledge and Initiative governance artifacts required by ASDP MAY be read independently of the Code Subset.

When investigation within the Code Subset identifies a necessary dependency, affected interface, shared model, test, configuration, or other Product area outside the subset, the AI SHALL:

1. record the evidence requiring expansion;
2. identify the additional folders or files required;
3. recommend a Code Subset expansion to the Founder; and
4. continue outside the approved subset only after the Founder accepts the expansion, unless the external file is required solely to resolve a direct reference needed to understand an already approved subset file.

Any such direct-reference inspection SHALL be minimal, recorded, and SHALL NOT become permission for broader repository exploration.

---

# 8. Verification Scope

The Requirements Specification SHALL define Initiative-level verification expectations as part of Success Criteria.

Verification Scope SHALL distinguish:

### Initiative Tests

Tests created or materially modified by the Initiative.

All Initiative Tests SHALL be executed by the AI and SHALL pass before the Initiative can be completed.

### Targeted Existing Tests

Existing Product tests selected because they exercise behaviour, interfaces, dependencies, or regression risk associated with the approved Code Subset or an approved expansion.

The AI SHALL propose the Targeted Existing Tests and state why each test or logical test group is relevant. The proposal SHALL be presented to the Founder as a logical review batch and the AI SHALL request Founder feedback before the verification baseline is finalized.

The Founder MAY accept the proposal, add tests, remove tests, request broader or narrower verification, or provide additional context that changes the proposed test scope.

The AI SHALL incorporate Founder feedback into the Verification Scope. The resulting Targeted Existing Tests become the approved verification baseline for the Initiative.

The AI SHALL execute the approved Targeted Existing Tests and SHALL record the results.

### Founder Full-Suite Verification

Execution of the complete Product test suite is not an AI completion requirement unless the Founder explicitly adds it to the Initiative scope.

The Founder MAY run the complete test suite or any additional verification independently.

---

# 9. Existing Product Capability Discovery

This section applies automatically whenever the Initiative Context identifies the capability as an Existing Capability.

When an Initiative targets an existing Product capability, the Requirements Analyst SHALL determine whether sufficient requirements knowledge exists before continuing.

The Requirements Analyst SHALL assess:

* existing Requirements Specification;
* existing implementation;
* existing tests;
* existing documentation;
* previous decisions; and
* observable Product behaviour.

If sufficient requirements knowledge is unavailable, the Requirements Analyst SHALL perform Requirements Discovery by analysing the existing Product.

The objective is to establish an accurate baseline of the current Product behaviour before defining the requested change.

Recovered requirements SHALL:

* distinguish existing behaviour from proposed behaviour;
* identify inconsistencies or undocumented behaviour;
* record assumptions made during discovery; and
* be reviewed and approved by the Founder before continuing.

Every requested change to existing behavior SHALL be explicitly highlighted during Requirements review in accordance with the Review Discussion Protocol.

Requirement Discovery SHALL support both:

* discovery of new Product capabilities; and
* recovery and refinement of existing Product capabilities.

---

# 10. Clarification Loop

Clarification is an iterative process.

The protocol SHALL repeat the following sequence until one of the exit conditions is satisfied.

Analyze

↓

Generate Clarifications

↓

Founder Response

↓

Update Requirements Specification

↓

Analyze Again

---

# 11. Approval With Unknowns

The Founder MAY approve the Requirements Specification without resolving all unknowns.

Before recording approval with unknowns, the AI SHALL:

The AI SHALL:

* Record every unresolved unknown.
* Record every assumption.
* Document associated risks.
* Ensure the approved Requirements Specification identifies the unresolved unknowns.
* Record explicit Founder approval and its accepted risk.

Unknowns SHALL NEVER be discarded silently.

---

# 12. Scope Management

The Requirements Analyst SHALL prevent uncontrolled scope growth.

Whenever additional work is identified, the AI SHALL determine:

1. Is it required to complete the approved Initiative?

If YES

Continue.

---

2. Is it within the agreed Initiative scope?

If YES

Continue.

---

3. Does it significantly expand the approved scope?

If YES

Present the impact to the Founder.

Await a decision.

---

4. Is it a future enhancement?

If YES

Recommend a proposed future Initiative to the Founder.

---

# 13. Product Backlog

The Product Backlog SHALL contain only Founder-approved proposals for future Initiatives.

The AI MAY recommend a proposed future Initiative.

The Founder decides whether to:

* approve addition to the Product Backlog;
* ignore the idea; or
* include it within the current Initiative.

Backlog creation SHALL be the exception, not the default.

---

# 14. Starting a Backlog Initiative

The Founder MAY start a Product Backlog proposal as a new Initiative.

When this occurs, the AI SHALL:

1. invoke Initiative Lifecycle Bootstrap for the new Initiative;
2. link the new Initiative to its Product Backlog source;
3. mark the Product Backlog entry `Started`; and
4. begin Requirement Discovery in the new Initiative's own session and working tree.

Started Product Backlog Initiatives SHALL pass through Bootstrap and Requirement Discovery before implementation.

---

# 15. Outputs

The AI MAY update:

* Requirements Specification
* Product Backlog, only after an explicit Founder decision
* Decision Log
* Initiative State

No other artifacts SHALL be modified.

---

# 16. Exit Criteria

Requirement Discovery is complete when:

* Requirements Specification is complete.
* Unknowns have been classified.
* Scope has been agreed.
* Code Subset has been defined for existing Product code.
* Success Criteria and Verification Scope have been defined.

* Requirements have been explicitly approved by the Founder, either without unresolved critical unknowns or with all accepted unknowns and risks recorded.

---

# 17. State Transition

If approved:

Initiative Stage →

`ArchitectureDiscovery`

Initiative Status →

`Ready`

Otherwise:

Initiative Status →

`WaitingForFounder` or `WaitingForApproval`, according to the pending action

---

# 18. Completion Checklist

Before exiting this stage, the AI SHALL verify:

☐ Requirements Specification updated

☐ Scope defined

☐ Code Subset defined when applicable

☐ Verification Scope defined

☐ Functional Requirements complete

☐ Non-functional Requirements documented

☐ Constraints documented

☐ Unknowns classified

☐ Assumptions recorded

☐ Risks documented

☐ Product Backlog reviewed

☐ Initiative State updated

☐ Founder approval requested

☐ Accepted unknowns and risks recorded when approval proceeds with unknowns

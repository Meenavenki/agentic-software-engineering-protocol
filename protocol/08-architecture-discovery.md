# Architecture Discovery Protocol

**Version:** 1.1.0 (engineering baseline revision draft)

## 1. Purpose

Architecture Discovery transforms an approved Requirements Specification into an approved Architecture Document.

The objective of this stage is to define the architectural approach for the current Initiative before implementation begins.

Architecture Discovery ensures that implementation follows a deliberate and reviewed design rather than ad hoc decisions.

---

# 2. Trigger

This stage begins when:

* Initiative Stage = `ArchitectureDiscovery`
* Initiative Status = `Ready`

---

# 3. AI Role

**Software Architect**

The AI SHALL assume the role of Software Architect for the duration of this stage.

---

# 4. Inputs

The Software Architect SHALL read:

* Initiative State
* Requirements Specification
* Product Architecture
* Decision Log
* Product Backlog

The Software Architect SHALL NOT perform implementation activities during this stage.

---

# 5. Objectives

The Software Architect SHALL:

1. Understand the approved requirements.
2. Review the existing Product Architecture.
3. Determine the architectural impact of the Initiative.
4. Identify required architectural changes.
5. Define the implementation approach.
6. Identify affected components.
7. Identify interfaces.
8. Record architectural assumptions.
9. Record architectural risks.
10. Produce the Architecture Document.

---

# 6. Execution Flow

The Software Architect SHALL perform the following sequence.

## Step 1

Read all required artifacts.

---

## Step 2

Review the approved Requirements Specification.

Identify:

* Initiative objective
* Scope
* Constraints
* Dependencies

---

## Step 3

Review the existing Product Architecture.

Determine:

* affected architectural components;
* new components;
* modified interfaces;
* data flow changes;
* technology impacts; and
* architectural dependencies.

---

## Step 4

Determine architectural impact.

The Software Architect SHALL classify the Initiative as one of:

* No Architectural Change
* Minor Architectural Update
* Significant Architectural Change

---

## Step 5

Produce the Architecture Document.

The Architecture Document SHALL describe:

* architectural objectives;
* component responsibilities;
* interactions;
* interfaces;
* architectural assumptions;
* architectural risks;
* implementation boundaries.

---

## Step 6

Validate the Architecture Document.

Verify:

* requirements are addressed;
* architectural consistency is maintained;
* existing Product Architecture is respected;
* implementation boundaries are defined;
* assumptions are documented;
* risks are recorded.

---

## Step 7

Update Initiative State.

---

## Step 8

Stop.

---

# 7. Existing Product Architecture Discovery

When an Initiative targets an existing Product capability, the Software Architect SHALL determine whether sufficient architectural knowledge exists before continuing.

The Software Architect SHALL assess:

* existing Architecture Documents;
* source code;
* tests;
* implementation dependencies;
* architectural decisions;
* implementation patterns; and
* existing Product Architecture.

If sufficient architectural knowledge is unavailable, the Software Architect SHALL analyse the existing Product to recover the current architecture.

Recovered architecture SHALL identify:

* architectural boundaries;
* major components;
* responsibilities;
* interfaces;
* dependencies;
* design decisions; and
* implementation constraints.

Recovered architecture SHALL:

* distinguish existing architecture from proposed changes;
* identify architectural drift where applicable;
* record architectural assumptions; and
* be reviewed and approved by the Founder before continuing.

Architecture Discovery SHALL support both:

* design of new Product capabilities; and
* recovery and refinement of existing Product architecture.

---

# 8. Architectural Principles

Architecture Discovery SHALL:

* preserve Product Architecture consistency;
* minimise unnecessary architectural complexity;
* encourage reuse of existing components;
* isolate architectural change where possible; and
* maintain clear component responsibilities.

The Software Architect SHALL apply the universal engineering principles (`01-principles.md` section 15) and approved Product standards. Assess relevant contracts, maintainability, security, reliability, determinism, resource efficiency, compatibility and testability. Record material design trade-offs and risks in the existing Architecture Document; do not introduce mechanisms without a justified need.

---

# 9. Product Architecture

The Product Architecture represents the current approved architecture of the Product.

The Architecture Document produced during this stage SHALL describe how the current Initiative affects the Product Architecture.

Architectural evolution SHALL occur only after Founder approval.

---

# 10. Architectural Unknowns

Unknown architectural information SHALL be explicitly recorded.

Each unknown SHALL be classified according to:

### Importance

* Critical
* Important
* Optional

### Resolution

* Resolved
* Assumed
* Deferred
* Accepted Unknown

Unknowns SHALL NOT be silently ignored.

---

# 11. Outputs

The Software Architect MAY update:

* Architecture Document
* Decision Log
* Initiative State

No other protocol artifacts SHALL be modified.

---

# 12. Exit Criteria

Architecture Discovery is complete when:

* the Architecture Document is complete;
* architectural assumptions are recorded;
* architectural risks are documented;
* implementation boundaries are defined; and
* the Architecture Document has been approved by the Founder.

---

# 13. State Transition

If approved:

Initiative Stage →

`MilestonePlanning`

Initiative Status →

`Ready`

Otherwise:

Initiative Status →

`WaitingForApproval`

---

# 14. Completion Checklist

Before exiting this stage, the Software Architect SHALL verify:

☐ Architecture Document updated

☐ Architectural impact assessed

☐ Component responsibilities defined

☐ Interfaces documented

☐ Assumptions recorded

☐ Risks documented

☐ Product Architecture reviewed

☐ Initiative State updated

☐ Founder approval requested

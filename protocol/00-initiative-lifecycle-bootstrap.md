# Initiative Lifecycle Bootstrap

**Version:** 1.3.0 (neutrality revision draft)

# 1. Purpose

Initiative Lifecycle Bootstrap transforms a Founder idea into an initialized Initiative that can enter the AI Software Development Protocol (ASDP).

Bootstrap creates the workspace and seeds the initial engineering context. Requirements discovery, review, and approval occur inside ASDP.

Bootstrap is outside the ASDP lifecycle and SHALL NOT perform implementation work or approve governance artifacts.

---

# 2. Trigger

Bootstrap begins when the Founder requests creation of a new Initiative from an unbound shell session.

An Initiative MAY be initialized using either of the following modes.

## From Scratch

The Founder MAY start a new Initiative by providing an Initiative name or initial intent.

Examples include:

```text
start input-validation-refactor
start accessibility-improvements
start account-recovery
```

In this mode, Bootstrap SHALL create the initial draft Requirements Specification from Founder-provided intent and available engineering context in accordance with this protocol.

## Initial Requirements Specification

The Founder MAY start a new Initiative using a pre-authored Initial Requirements Specification stored under:

```text
initiative-intake/proposed/
```

Example:

```text
Initialize a new Initiative using
initiative-intake/proposed/input-validation-refactor.md
```

In this mode, Bootstrap SHALL use the Founder-selected Initial Requirements Specification to initialize the Initiative's `requirements.md`.

The Orchestrator SHALL use only the file explicitly selected by the Founder.

The Orchestrator SHALL NOT scan `initiative-intake/proposed/` to determine which Initiative should be started.

The supplied Initial Requirements Specification is a draft input to Requirement Discovery and SHALL NOT be considered approved merely because it was supplied by the Founder.

The new Initiative becomes the immutable context of the current session after Bootstrap completes.

---

# 3. Initiative Context

Before creating engineering artifacts, the Orchestrator SHALL determine whether the Initiative concerns:

### New Capability

No existing implementation or engineering knowledge exists.

### Existing Capability

An implementation or engineering knowledge already exists.

Existing source code, architecture, milestones, tests, and documentation MAY be investigated as engineering input. The Orchestrator SHALL summarize the evidence supporting the selected context.

The Founder MAY confirm or correct the proposed Initiative Context.

---

# 4. Objectives

Bootstrap SHALL:

1. establish the Initiative Context;
2. establish the Initiative Branch;
3. create the Initiative workspace;
4. initialize `initiative.yaml`;
5. initialize `status.md`;
6. establish a draft `requirements.md` using the selected Bootstrap initialization mode;
7. register the Initiative in `development/active-initiatives.yaml`;
8. bind the current session to the Initiative; and
9. transfer control to Requirement Discovery.

Bootstrap SHALL NOT approve requirements, design architecture, plan milestones, or perform implementation work.

---

# 4.1 Initiative Branch

Every Initiative SHALL have exactly one Initiative Branch, named according to the convention in `development/workspace.md`. The Initiative Branch is the Initiative's source working tree in every session.

Before creating the Initiative workspace, the Orchestrator SHALL:

1. ask the Founder for the base branch, without assuming or proposing one;
2. create the Initiative Branch from the selected base branch;
3. check out the Initiative Branch; and
4. create every Bootstrap artifact on the Initiative Branch.

When the Founder has already named the base branch, the Orchestrator SHALL NOT ask again.

When a branch with the Initiative Branch name already exists, Bootstrap SHALL stop and ask the Founder.

Bootstrap SHALL NOT merge the Initiative Branch into its base branch or any other branch. Integration remains the Founder's responsibility.

---

# 5. Initiative Workspace

The Orchestrator SHALL create:

```
development/
    initiatives/
        <initiative>/
            initiative.yaml
            status.md
            requirements.md
```

Additional artifacts SHALL be created lazily when required by the Initiative lifecycle.

---

# 6. Initial Requirements

Bootstrap SHALL establish a draft Requirements Specification for Requirement Discovery.

The mechanism used depends on the Bootstrap initialization mode.

## From Scratch

When Bootstrap uses the From Scratch initialization mode, Bootstrap SHALL create a draft Requirements Specification containing the Founder-provided intent, the Founder-provided Code Subset when applicable, and any immediately available engineering context.

The Orchestrator MAY:

* discuss the Initiative objective with the Founder;
* inspect relevant Product knowledge;
* inspect source code, tests, documentation, and existing architecture as permitted by the Code Subset;
* inspect relevant previous Initiatives; and
* invoke the Engineering Investigation Protocol when needed to establish a useful starting point.

## Initial Requirements Specification

When Bootstrap begins from a Founder-selected Initial Requirements Specification, the Orchestrator SHALL validate that the supplied document conforms sufficiently to the canonical Requirements Specification structure to enter Requirement Discovery.

Bootstrap SHALL initialize:

```text
development/initiatives/<initiative>/requirements.md
```

from the supplied Initial Requirements Specification.

Bootstrap SHALL preserve the supplied requirements content and SHALL NOT regenerate it merely because the Initiative is being bootstrapped.

Missing or incomplete information that can appropriately be resolved during Requirement Discovery SHALL NOT prevent Bootstrap.

In both initialization modes, the resulting Requirements Specification is a draft for Requirement Discovery and SHALL NOT be treated as approved during Bootstrap.

The Initiative Objective SHALL describe the enduring business or engineering purpose of the Initiative. Bootstrap, ASDP migration, investigation, and recovery activities SHALL NOT become the objective unless they are themselves the Initiative's purpose.

---

# 7. Initiative Intake

The repository MAY contain Founder-prepared Initial Requirements Specifications under:

```text
initiative-intake/
    proposed/
    initiated/
```

`initiative-intake/proposed/` contains Initial Requirements Specifications that have not yet been used to successfully initialize an Initiative.

`initiative-intake/initiated/` contains Initial Requirements Specifications that have successfully completed the Bootstrap intake operation.

When Bootstrap is initiated from a file under `initiative-intake/proposed/`, the source file SHALL remain unchanged while Bootstrap is in progress.

After all other Bootstrap initialization activities have completed successfully, the Orchestrator SHALL move the source Initial Requirements Specification, on the Initiative Branch, from:

```text
initiative-intake/proposed/
```

to:

```text
initiative-intake/initiated/
```

The move SHALL occur only after:

* the Initiative workspace has been created;
* `initiative.yaml` has been initialized;
* `status.md` has been initialized;
* the governed `requirements.md` has been established;
* the Initiative has been registered in `development/active-initiatives.yaml`; and
* the current session has been bound to the new Initiative.

If Bootstrap fails or stops before completion, the source Initial Requirements Specification SHALL remain under `initiative-intake/proposed/`.

The `initiated/` classification records completion of the intake operation only.

It SHALL NOT represent the current lifecycle Stage or Status of the resulting Initiative.

The governed:

```text
development/initiatives/<initiative>/requirements.md
```

MAY subsequently evolve through Requirement Discovery.

The corresponding file under `initiative-intake/initiated/` SHALL remain the original Founder-prepared Initial Requirements Specification.

---

# 8. Founder Guidance

The Founder MAY provide:

* engineering objective;
* existing capability information;
* a Code Subset consisting of relevant folders, files, both, or the entire Product source;
* relevant tests and documentation;
* architectural constraints;
* implementation notes; and
* investigation hints.

Founder guidance other than the Code Subset is advisory engineering input. The recorded Code Subset is a governed Requirements input and establishes the initial source investigation boundary. The Orchestrator determines the investigation required to seed Requirement Discovery within that boundary and MAY recommend expansion only when evidence identifies a necessary dependency or affected area outside it.

---

# 9. Initiative State Initialization

Bootstrap SHALL initialize `initiative.yaml` with:

* Stage: `RequirementDiscovery`;
* Status: `Ready`;
* Initiative Branch and Base Branch;
* no pending approval; and
* Requirement Discovery as the next action.

`initiative.yaml` is the authoritative execution state. `status.md` SHALL be initialized as its human-readable projection.

---

# 10. Active Portfolio Registration

The Orchestrator SHALL register the Initiative identifier in `development/active-initiatives.yaml`.

Registration makes the Initiative available for future shell-session selection. It SHALL NOT make the Initiative a global current context.

---

# 11. Transfer to ASDP

After initialization, Bootstrap transfers control to Requirement Discovery.

Requirement Discovery SHALL investigate, complete, review, and obtain Founder approval for the Requirements Specification.

---

# 12. Exit Criteria

Bootstrap is complete when:

* the Initiative Context is recorded;
* the Initiative Branch exists, is checked out, and is recorded in `initiative.yaml`;
* the Initiative workspace exists;
* `initiative.yaml` is initialized;
* `status.md` reflects the initialized state;
* a draft `requirements.md` exists;
* when Bootstrap was initiated from `initiative-intake/proposed/`, the source Initial Requirements Specification has been moved to `initiative-intake/initiated/`;
* the Initiative is registered in `development/active-initiatives.yaml`; and
* the current session is bound to the new Initiative.

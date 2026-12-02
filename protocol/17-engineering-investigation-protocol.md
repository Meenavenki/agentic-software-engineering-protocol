# 17 - Engineering Investigation Protocol

Version: 1.1.0

---

# 1. Purpose

The Engineering Investigation Protocol defines how AI Builders acquire engineering knowledge before producing engineering artifacts.

The objective is to establish sufficient understanding of the Product before making engineering recommendations or generating engineering artifacts.

The protocol applies to all Builders, including:

* Requirements Builder
* Architecture Builder
* Milestone Builder
* Implementation Builder
* Test Builder
* Documentation Builder

---

# 2. Guiding Principles

Engineering knowledge SHALL be acquired before engineering decisions are made.

The Builder SHALL investigate the Product rather than relying solely on Founder descriptions.

The Founder is not expected to manually provide complete engineering knowledge.

For Initiatives involving existing Product code, the Founder SHALL provide a Code Subset through the Requirements Specification. The Code Subset identifies the folders, files, combination of both, or the entire Product source that form the initial source investigation boundary. The Founder MAY deliberately choose the entire Product source as the Code Subset.

The Builder SHALL determine what knowledge is required within that boundary before proposing any expansion.

---

# 3. Investigation Lifecycle

Every investigation SHALL follow the same lifecycle.

Objective

↓

Determine Missing Knowledge

↓

Create Investigation Plan

↓

Founder Review (optional)

↓

Perform Investigation

↓

Summarize Findings

↓

Validate Understanding

↓

Generate Engineering Artifact

---

# 4. Investigation Planning

Before investigating the repository, the Builder SHALL identify the information required to complete its objective.

The Investigation Plan SHALL identify:

* investigation objective;
* engineering questions;
* proposed investigation areas within the approved Code Subset;
* any evidence-based request to inspect outside the Code Subset; and
* expected outputs.

The Builder MAY recommend investigation areas based on the Initiative objective.

---

# 5. Founder Guidance

The Founder MAY provide investigation guidance.

Guidance MAY include:

* source code paths;
* modules;
* packages;
* projects;
* tests;
* documentation;
* configuration files;
* generated artifacts;
* previous Initiatives;
* architectural boundaries;
* implementation constraints.

Founder guidance is advisory except for the approved Code Subset recorded in the Requirements Specification.

The approved Code Subset is the starting source boundary for investigation. The Builder SHALL NOT broaden source exploration beyond it merely to gain general context.

---

# 6. Repository Investigation

Within the approved Code Subset, the Builder MAY investigate:

* source code;
* tests;
* documentation;
* architecture artifacts;
* requirements artifacts;
* decision logs;
* review discussions;
* generated code;
* repository structure;
* configuration;
* schemas;
* implementation dependencies.

The Builder SHALL investigate only the information required for the current objective.

Repository Knowledge and current Initiative governance artifacts required by ASDP MAY be read regardless of the Code Subset because they define Product and Initiative context rather than source exploration.

---

# 7. Investigation Scope

The Builder SHALL minimise unnecessary repository exploration.

For existing Product code, investigation SHALL begin with the Founder-approved Code Subset.

The Builder SHALL NOT scan or analyse the entire Product source by default.

If evidence within the Code Subset identifies a necessary dependency, affected interface, shared model, test, configuration, or other Product area outside the subset, the Builder SHALL:

1. record the evidence;
2. identify the smallest additional set of folders or files needed;
3. submit the proposed expansion to the Orchestrator; and
4. obtain Founder acceptance before treating the additional area as part of the Code Subset.

A Builder MAY inspect a directly referenced external file without prior expansion only when that inspection is necessary to understand an already approved subset file. Such inspection SHALL be minimal, recorded in the investigation findings, and SHALL NOT authorize traversal of the external file's surrounding area.

Large Code Subsets SHALL be investigated incrementally.

The Builder SHALL avoid analysing unrelated Product areas.

---

# 8. Investigation Findings

The Builder SHALL summarize its findings before generating engineering artifacts.

Findings SHALL distinguish:

* confirmed observations;
* inferred conclusions;
* assumptions;
* unresolved questions;
* potential risks;
* files or folders inspected outside the Code Subset, if any, and the justification for each.

---

# 9. Validation

The Builder SHALL submit its findings to the Orchestrator. Whenever investigation results materially influence engineering decisions, the Orchestrator SHALL validate the understanding with the Founder.

The Founder MAY:

* confirm findings;
* correct findings;
* expand scope;
* reduce scope;
* request additional investigation.

---

# 10. Engineering Artifact Generation

Engineering artifacts SHALL be generated only after sufficient engineering knowledge has been acquired.

Engineering artifacts SHALL clearly distinguish:

* existing Product behaviour;
* discovered behaviour;
* proposed behaviour.

---

# 11. Investigation Completion

An investigation is complete when the Builder determines that sufficient engineering knowledge exists to safely continue the current protocol stage.

The Builder SHALL avoid unnecessary investigation beyond the needs of the current Initiative.

Investigation is an iterative activity and MAY be repeated whenever additional engineering knowledge is required.

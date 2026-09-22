# Deferred Work Item WI-0017

## Identity

- Original Work Item ID: WI-0017
- Title: Extract Layer orchestration from main.py
- Disposition: Removed from the Orthogonal Test Framework Initiative
- Date Deferred: 2026-08-07

## Original Scope

Refactor `main.py` so it delegates Schema, APPIR, DBIR, DBIR diff, and
PostgreSQL provider Layer invocation to focused Layer-specific modules without
changing established transformation semantics.

## Founder Direction

WI-0017 does not block WI-0019. Execute WI-0019 first and plan the
Layer-orchestration refactor as a separate small Initiative. This artifact is
preserved as historical scope; it is not executable in this Initiative.

## Original Dependencies and Acceptance Criteria

- Original blocked-by dependency: WI-0016.
- Original outputs: focused Layer-specific invocation modules and a simplified
  `main.py` orchestration boundary.
- Original acceptance criteria: `main.py` no longer owns Layer-specific
  invocation logic; extracted modules preserve existing behavior; focused
  regression tests demonstrate equivalent execution before and after refactoring.

# 0013: Monthly automated dependency updates

**Status:** Accepted (2026-12-07).

## Context
Under ADR 0011 automated dependency PRs carry the `milestone` label, so each costs a full CI run. Weekly PRs per ecosystem across the projects used about a sixth of the free hosted minutes.

## Decision
Kits prescribe monthly automated updates, grouped per ecosystem and labelled `milestone`. A fix for a known vulnerability is its own milestone PR and does not wait for the schedule. The engine's own Dependabot is monthly too.

## Consequences
Routine upgrades arrive up to a month later. The dependency audit still runs in every local `make check` and every milestone run. Project ADR 0001 is project-owned, so existing projects supersede its weekly clause with a project ADR.

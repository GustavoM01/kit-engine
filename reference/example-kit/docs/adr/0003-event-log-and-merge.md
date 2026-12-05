# 0003: Signed append-only event log with deterministic replay

**Status:** Proposed (confirm in Phase 0)

## Context
Devices change data offline and exchange files in any order, any number of times. They must converge to the same state with no coordinator.

## Decision
- All changes are immutable events (domain layer, see docs/architecture.md).
- A device's state is `Household.replay(events)`: events sorted by **(lamport, author id, event id)**, then applied. Invalid events are recorded as rejected and skipped, never fatal.
- Merge = set union by event id. Union is commutative, associative and idempotent, and replay is a pure function of the set, so devices with the same set have the same state (a grow-only set CRDT with a deterministic projection).
- New local events use `lamport = max known + 1`, so they sort after everything the author has seen. Wall clock is display-only.
- Concurrent conflicting edits (two assignments of the same chore) resolve to the later one in the total order; same on every device.
- Rules (membership, no self-award, archived chores...) live in `Household.check`, used both when creating and when importing events.

## Alternatives
- Last-write-wins snapshots: loses concurrent changes, depends on clocks.
- General CRDT library: more than we need; adds a dependency.

## Consequences
- History is complete and auditable by design.
- A member could pick a high Lamport value to win conflicts. Events are signed, so this is attributable; acceptable inside a household (see threat model).
- Log grows forever; compaction (signed snapshots) only when size is a real problem.

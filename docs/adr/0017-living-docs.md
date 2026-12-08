# 0017: Living docs at a maturity point

**Status:** Accepted (2026-12-08).

## Context
For beasy and Parapam the owner asked, once each app was usable, for a versioned look-and-design document, a versioned app overview (functionality, version, date, other facts) and a backlog of ideas, kept as artifacts. He wants the same for every project. Copier cannot create artifacts and generation makes no network calls (hard rule 1).

## Decision
Every kit gets project-owned skeletons (`_skip_if_exists`, no CUSTOMIZE slots, so a fresh kit passes kit-check): `docs/overview.md` and `docs/backlog.md` (base) and `docs/look-and-design.md` (nature/app). Template-owned `AGENTS.md` (Living docs) defines:
- the maturity point: end of the first feature phase that gives a usable build, or earlier on request;
- when to update: overview and look and design in each later phase-closing or release PR, backlog whenever an idea is raised, planned or dropped;
- versions: `MAJOR.MINOR` per doc with a dated history row;
- publishing: one artifact per doc, republished as a new version on each update, link kept in the doc header; the repository file stays the source of truth.

## Alternatives
- **Agent instructions only, no skeletons:** each project would invent its own layout.
- **CUSTOMIZE slots filled at kit creation:** nothing to describe yet; the docs would be guesses.
- **Artifacts only:** not versioned with the code, invisible to agents without artifact access.

## Consequences
Three more files in each kit, unused until the maturity point. Agents without artifact tools keep only the repository copy. Existing kits get the skeletons with `copier update`; existing docs and artifacts stay, and the rule says to keep using an artifact that already exists.

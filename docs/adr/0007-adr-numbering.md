# 0007: ADR number ranges in kits

**Status:** Accepted (2026-12-05)

## Context
Template ADRs come from several layers; numbers must never collide, and project ADRs must never collide with template ones.

## Decision
Each layer or area reserves a block of 50 numbers. Template ADRs are below 1000; project ADRs start at 1000.

| Range | Owner |
|---|---|
| 0001-0049 | base |
| 0050-0099 | nature |
| 0100-0149 | stack |
| 0150-0199 | capability: backend |
| 0200-0249 | capability: auth |
| 0250-0299 | capability: sync |
| 0300-0349 | capability: offline_first |
| 0350-0399 | capability: data_sensitivity |
| 0400-0449 | capability: permission_budget |
| 0450-0999 | reserved for future layers/areas, allocated in 50-blocks |
| 1000+ | project ADRs |

Gaps are expected. A new layer or capability takes the next free block in the same PR that adds it.

## Consequences
Template ADR files can be added or removed by updates without renumbering project ADRs.

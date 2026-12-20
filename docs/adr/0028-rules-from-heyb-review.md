# 0028: Five standing rules from the HeyB kit review

**Status:** Accepted (2026-12-20).

## Context
The first build session of HeyB (Flutter, Supabase, health data, an external food database) found five gaps that the kit standards did not prevent. Each was checked against the vendor's own pages on 2026-12-20:

- `sqlcipher_flutter_libs`, the usual Flutter package for an encrypted SQLite database, is deprecated. Its last release, `0.7.0+eol`, removes all code; `sqlite3` 3.x replaces it and selects SQLCipher or SQLite3MultipleCiphers through a build hook option. A build without that option opens a plain database with no error.
- Supabase platform audit logs exist only on the Team and Enterprise plans. The kit's threat-model row "Vendor audit logs enabled" assumed they exist on any plan.
- Supabase's general region "Europe" places a project in any European region with capacity, including London and Zurich, which are outside the EU. The kit said "region pinned" without saying what counts as a region.
- Open Food Facts asks every app for a user agent of the form `AppName/Version (ContactEmail)`. The source register asked for terms and credentials, not for identification, and the contact address can only come from the owner.
- The DPIA template named a sign-off section, but nothing said who signs or what waits for the signature.

## Decision
Template-owned standards gain these rules. They name no vendor, except the Flutter stack file, which names packages as it already does.

1. **Fail-closed encryption** (`capability-data-special.md`): the store is checked as really encrypted at every open and the app refuses to open it otherwise; a test proves it. `stack-flutter.md` names `sqlite3` 3.x with an encrypting build, rules out `sqlcipher_flutter_libs`, and says how to check. `base.md` Supply chain: no deprecated or end-of-life dependency.
2. **Plan matches the controls** (`capability-backend-baas.md`): the vendor ADR names the plan and confirms it includes each feature the threat model relies on; a missing one is paid for or recorded as an accepted risk with a compensating measure. No paid plan is required: a project may stay on a free plan, also after release, with the gaps accepted in the threat model and the upgrade trigger named in the ADR.
3. **Named region** (`capability-backend-baas.md`, `capability-backend-own.md`): an exact region, never a general area, checked in the console after creation.
4. **Identification as the source asks** (`capability-collection-external.md`): recorded in the source register; the contact address comes from the owner; a source whose needs cannot be met is dropped.
5. **Owner sign-off on the DPIA** (`capability-data-special.md`): a person signs, with name and date, before Phase 1 and after every change; an agent never signs; no special-category data is stored or sent before that.

The slot guidance in `docs/dpia.md` and ADRs 0150 and 0450 asks for the same facts in new kits.

## Alternatives
- **Fix each app only:** the next app meets the same gaps.
- **Name the vendor facts in the capability standards** (plans, regions): they go stale; the rule asks each project to read the vendor's current documentation.
- **A `kit_check` test for the DPIA signature:** a text check cannot tell who typed the name; the open question and the review are the control.

## Consequences
Capability standards changed, so kit updates show the threat-model review notice. Existing projects: replace `sqlcipher_flutter_libs` where used and add the open check; name the exact region and the plan in ADR 0150; add identification to the source register; get the DPIA signed. `docs/dpia.md` and the ADR files are project-owned, so existing kits keep their text and apply the new guidance by hand.

# 0001: Dependencies

**Status:** Proposed. Every new dependency is added here with reason, alternatives and cost.

<!-- CUSTOMIZE:dependencies
Table with columns: Package | Why | Permissions or access added | Alternatives considered.
Start from the candidate dependencies in the stack standards, keep only those the brief needs, and prefer the standard library. Then a "Dev:" line for development-only tools.
If the project has no code dependencies, write "Not applicable" and why.
-->
(Dependencies not listed yet.)
<!-- /CUSTOMIZE -->

**Policy:** versions resolved into the committed lockfile; CI installs from the lockfile only; automated updates propose upgrades monthly, grouped and labelled `milestone`; a dependency audit checks the lockfile in CI; an update that adds permissions or network access needs an ADR.

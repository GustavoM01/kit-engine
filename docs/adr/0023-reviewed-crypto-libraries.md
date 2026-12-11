# 0023: Reviewed crypto libraries, cited audits and test vectors

**Status:** Accepted (2026-12-11).

## Context
The Cosmo kit's keys ADR picked the Dart `cryptography` package and called it "audited". Its algorithms (Ed25519, X25519, XChaCha20-Poly1305, HKDF, Argon2id) are standard, but the package's own pure-Dart code has no public audit. Kit standards said only "vetted libraries and algorithms", which did not separate a sound algorithm from a reviewed implementation, and nothing asked for a source behind an "audited" claim. libsodium, by contrast, has a public audit (Private Internet Access, 2017, versions 1.0.12 and 1.0.13) and wide use, and Flutter can use it through `sodium_libs`.

## Decision
Template-owned `docs/standards/base.md` gets a Cryptography section for every kit that uses crypto:
- standard algorithms and constructions only;
- prefer a widely reviewed native library over a pure-language implementation; a less-reviewed implementation needs an ADR that states the risk;
- "audited" only with a cited public report (who, when, which version) in the dependencies ADR;
- every algorithm tested in CI against its published test vectors.

Stack standards name the preferred libraries (Flutter: `sodium_libs` or platform APIs; Kotlin Android: Keystore and platform providers or libsodium bindings; Python: `cryptography` or PyNaCl). `capability-data-special.md` allows no ADR exception for special-category data and adds a threat-model row.

## Alternatives
- **Test vectors only, keep any library:** catches wrong output, not timing leaks or misuse-prone APIs.
- **Require an audited library always:** few libraries have a current audit of the exact version; too strict for low-sensitivity data, and the rule would push projects to overstate audits.
- **Allow-list libraries in the engine:** goes stale; the dependencies ADR in each project already records the choice.

## Consequences
Native libraries add build steps (native binaries per platform) and slightly larger apps. Existing projects check their dependencies ADR for unsupported "audited" claims and add vector tests in their next milestone PR. Capability standards changed, so kit updates show the threat-model review notice.

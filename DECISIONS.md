# Decisions (Proposed, confirm in Phase 0)

| # | Decision | Alternatives | Why |
|---|---|---|---|
| 0001 | **Copier** as the engine | Cookiecutter (no update), Yeoman (Node, imperative), custom script | Re-applies template changes to existing kits (`copier update`), declarative questionnaire, Jinja, plain files |
| 0002 | **Composition by file ownership**: one Copier template whose layer folders render conditionally on `nature`/`stack`; layers never share a file. Fallback if it gets messy: separate Copier templates applied in sequence with per-layer answers files | Merging fragments into shared files | No merge logic; each layer is testable alone |
| 0003 | **Template-owned vs project-owned files**; project-owned via `_skip_if_exists` | Let `copier update` 3-way-merge customized docs | Customization never conflicts with template updates |
| 0004 | **CUSTOMIZE slots** filled by Claude outside the engine; `kit_check` fails while any remain | AI call inside the generator | Keeps generation deterministic and token-free; token use bounded to slots |
| 0005 | Kits are **docs only** (plus `.claude/settings.json`); code scaffolding is Phase 1 of each Code project, guided by the stack standards | Generate code skeletons too | Avoids stale code templates per stack; the Code session builds against current versions |

Write each as `docs/adr/000N-*.md` when accepted.

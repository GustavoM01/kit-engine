# 0009: Toolchain pins

**Status:** Accepted (2026-12-05)

## Decision
- Python 3.13 (Copier 9.19.1 supports 3.10-3.14).
- `copier==9.19.1`, installed from `requirements.txt` with hashes (`pip install --require-hashes`).
- Lint is Python-only: `yamllint` and `pymarkdownlnt`, pinned with hashes in `requirements-dev.txt`. No Node unless a need appears.
- Engine tools (`tools/*.py`) use the Python standard library only.
- CI actions pinned by commit SHA; workflow token read-only.

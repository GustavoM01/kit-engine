# Kit engine task runner. Python 3.13; Copier pinned in requirements.txt.
PYTHON ?= python3.13
VENV   := .venv
PY     := $(VENV)/bin/python

.PHONY: setup new verify kit-check

$(PY): requirements.txt
	$(PYTHON) -m venv $(VENV)
	$(PY) -m pip install --quiet --require-hashes -r requirements.txt
	touch $(PY)

setup: $(PY) ## Create .venv with pinned Copier

new: $(PY) ## Generate a kit: make new DEST=../my-kit
	@test -n "$(DEST)" || (echo "usage: make new DEST=../my-kit" >&2; exit 2)
	$(PY) -m copier copy --vcs-ref=HEAD . "$(DEST)"

verify: $(PY) ## Generate every combination in tests/ and check it
	$(PY) tools/verify.py

kit-check: ## Check a kit: make kit-check DEST=../my-kit [ARGS=--allow-slots]
	@test -n "$(DEST)" || (echo "usage: make kit-check DEST=../my-kit" >&2; exit 2)
	python3 tools/kit_check.py $(ARGS) "$(DEST)"

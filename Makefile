# Kit engine task runner. Python 3.13; Copier and lint tools pinned with hashes.
PYTHON ?= python3.13
VENV   := .venv
PY     := $(VENV)/bin/python
STAMP  := $(VENV)/.installed

.PHONY: help setup new kit-check verify golden lint

help: ## List targets
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | sed 's/:.*## /\t/'

$(STAMP): requirements.txt requirements-dev.txt
	$(PYTHON) -m venv $(VENV)
	$(PY) -m pip install --quiet --require-hashes -r requirements.txt -r requirements-dev.txt
	touch $(STAMP)

setup: $(STAMP) ## Create .venv with pinned Copier and lint tools

new: $(STAMP) ## Generate a kit: make new DEST=../my-kit
	@test -n "$(DEST)" || (echo "usage: make new DEST=../my-kit" >&2; exit 2)
	$(PY) -m copier copy --vcs-ref=HEAD . "$(DEST)"

kit-check: ## Check a kit: make kit-check DEST=../my-kit [ARGS=--allow-slots]
	@test -n "$(DEST)" || (echo "usage: make kit-check DEST=../my-kit" >&2; exit 2)
	$(PYTHON) tools/kit_check.py $(ARGS) "$(DEST)"

verify: $(STAMP) ## Unit tests; generate every combination; kit-check; golden test
	$(PY) tools/verify.py

golden: $(STAMP) ## Rewrite tests/golden snapshots (review the diff!)
	$(PY) tools/verify.py --update-golden

lint: $(STAMP) ## pymarkdownlnt + yamllint on engine docs and golden kits
	$(VENV)/bin/pymarkdown --config .pymarkdown.json scan -r *.md docs tests/golden tests/filled
	$(VENV)/bin/yamllint -s .

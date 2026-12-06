# Kit engine task runner. Python 3.13; Copier and lint tools pinned with hashes.
PYTHON ?= python3.13
VENV   := .venv
PY     := $(VENV)/bin/python
STAMP  := $(VENV)/.installed

.PHONY: help setup new kit-check verify golden lint update-check update update-all

help: ## List targets
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | sed 's/:.*## /\t/'

$(STAMP): requirements.txt requirements-dev.txt
	$(PYTHON) -m venv $(VENV)
	$(PY) -m pip install --quiet --require-hashes -r requirements.txt -r requirements-dev.txt
	touch $(STAMP)

setup: $(STAMP) ## Create .venv with pinned Copier and lint tools

VCS_REF_ARG = $(if $(VERSION),--vcs-ref=$(VERSION))

new: $(STAMP) ## Generate a kit: make new DEST=../my-kit [VERSION=v0.1.0] (default: latest tag)
	@test -n "$(DEST)" || (echo "usage: make new DEST=../my-kit" >&2; exit 2)
	$(PY) -m copier copy $(VCS_REF_ARG) "$(CURDIR)" "$(DEST)"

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

update-check: $(STAMP) ## Report what an update would change: make update-check DEST=../my-kit [VERSION=…]
	@test -n "$(DEST)" || (echo "usage: make update-check DEST=../my-kit" >&2; exit 2)
	$(PY) tools/update_kit.py --check $(VCS_REF_ARG) "$(DEST)"

update: $(STAMP) ## Update a kit (dry run first, stops on deletions): make update DEST=../my-kit [VERSION=…] [YES=1]
	@test -n "$(DEST)" || (echo "usage: make update DEST=../my-kit" >&2; exit 2)
	$(PY) tools/update_kit.py $(if $(YES),--yes) $(VCS_REF_ARG) "$(DEST)"

update-all: $(STAMP) ## Check then update every kit listed in a file: make update-all KITS=kits.txt [YES=1]
	@test -n "$(KITS)" || (echo "usage: make update-all KITS=kits.txt" >&2; exit 2)
	$(PY) tools/update_all.py $(if $(YES),--yes) $(VCS_REF_ARG) "$(KITS)"

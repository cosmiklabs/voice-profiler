BRAND ?= nike
PORT ?= 8000
export BRAND MODEL URLS PORT

CLI := .venv/bin/voice-profiler
PYTHON := .venv/bin/python

.PHONY: help setup generate refresh build serve check test

help:
	@printf '%s\n' \
	  'make setup      Install the CLI into .venv' \
	  'make generate   Generate a profile or return the cached path (BRAND=nike)' \
	  'make refresh    Fetch fresh sources and regenerate the profile' \
	  'make build      Rebuild the static library from saved profiles' \
	  'make serve      Build and serve the library on localhost (PORT=8000)' \
	  'make check      Check that every quotation has a citation' \
	  'make test       Run the tests' \
	  '' \
	  'Options for generate and refresh: BRAND, MODEL, URLS (space-separated URLs)'

setup: $(CLI)

$(CLI): pyproject.toml
	@test -x $(PYTHON) || python3 -m venv .venv
	$(PYTHON) -m pip install -e .
	@if [ -d .git ]; then git config core.hooksPath .githooks; fi

generate refresh: $(CLI)
	@set -f; set -- generate "$$BRAND"; \
	if [ "$@" = refresh ]; then set -- "$$@" --force; fi; \
	if [ -n "$$MODEL" ]; then set -- "$$@" --model "$$MODEL"; fi; \
	if [ -n "$$URLS" ]; then set -- "$$@" --urls $$URLS; fi; \
	exec $(CLI) "$$@"

build: $(CLI)
	@$(CLI) build

serve: build
	@$(PYTHON) -m http.server "$$PORT" --bind 127.0.0.1 --directory dist

check: $(CLI)
	@$(CLI) check

test: $(CLI)
	@$(PYTHON) -m unittest discover -s tests -t .

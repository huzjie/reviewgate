PYTHON ?= python
PIP ?= pip

.PHONY: install install-full test lint build docker docker-up help

help:
	@echo "reviewgate — available targets:"
	@echo "  install       install core (stdlib-only)"
	@echo "  install-full  install with API extras"
	@echo "  test          run the test suite"
	@echo "  lint          compile-check all modules"
	@echo "  build         build the frontend console"
	@echo "  docker        build the docker image"
	@echo "  docker-up     start the stack via docker-compose"

install:
	$(PIP) install -e .

install-full:
	$(PIP) install -e ".[full]"

test:
	$(PYTHON) -m pytest

lint:
	$(PYTHON) -m compileall -q reviewgate

build:
	cd web && npm install && npm run build

docker:
	docker build -t reviewgate:latest .

docker-up:
	docker compose up -d

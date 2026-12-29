.PHONY: check lint types test fmt

check: lint types test  ## everything CI runs

lint:
	uv run ruff check .
	uv run ruff format --check .

types:
	uv run mypy

test:
	uv run pytest -q -m "not integration"

fmt:
	uv run ruff check --fix .
	uv run ruff format .

.PHONY: check fix

check:
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy

fix:
	uv run ruff check --fix .
	uv run ruff format .

#!/bin/bash
set -e

echo "Running format check, lint, and type check..."

uv run ruff format .
uv run ruff check .
uv run mypy src/

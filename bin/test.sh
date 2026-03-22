#!/bin/bash
set -e

echo "Running pytest on Python $(uv run python --version 2>&1 | cut -d' ' -f2)..."

uv run pytest "$@"

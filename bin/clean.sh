#!/bin/bash
set -e

echo "Removing .ruff_cache, .mypy_cache, .tox, .venv, and all __pycache__ directories..."

rm -rf .ruff_cache .mypy_cache .tox .venv
find . -type d -name __pycache__ -exec rm -rf {} +

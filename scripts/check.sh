#!/usr/bin/env bash
# Runs every automated check. Stops at the first failure.
set -euo pipefail
cd "$(dirname "$0")/.."

export UV_ENV_FILE=.env

uv run ruff format --check .
uv run ruff check .
uv run mypy .
uv run python manage.py makemigrations --check --dry-run
uv run pytest

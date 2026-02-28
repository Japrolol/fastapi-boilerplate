#!/usr/bin/env bash
set -euo pipefail

source .venv/bin/activate
alembic -c src/db/alembic.ini upgrade head

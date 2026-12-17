#!/usr/bin/env bash

set -euo pipefail

sudo chown vscode:vscode .venv
uv sync --managed-python --python 3.10
uv run --no-sync prek install --prepare-hooks

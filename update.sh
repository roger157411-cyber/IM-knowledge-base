#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 99_Tools/update_all.py "$@"

#!/usr/bin/env bash
# Run this ONCE inside the Codespace, after the .devcontainer has cloned
# google-research/ple to /workspaces/ple.
set -euo pipefail

PLE=/workspaces/ple
ENTRY=/workspaces/ple-harness

cp "$PLE/sample_submissions/taskbridge.py" "$ENTRY/taskbridge.py"
cp "$PLE/sample_submissions/plan-verify/serve.py" "$ENTRY/serve.py"
python3 "$ENTRY/patch_serve.py" "$ENTRY/serve.py"
python3 -m py_compile "$ENTRY/serve.py" "$ENTRY/taskbridge.py"
echo "OK: serve.py and taskbridge.py are ready."

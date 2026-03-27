#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: scripts/github/bootstrap_repo.sh OWNER/REPO" >&2
  exit 1
fi

REPO="$1"

python3 scripts/github/bootstrap_labels.py "$REPO"
python3 scripts/github/bootstrap_milestones.py "$REPO"
python3 scripts/github/bootstrap_issues.py "$REPO"

echo "Bootstrap complete for $REPO"

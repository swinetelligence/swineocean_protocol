#!/usr/bin/env python3
import pathlib, re, sys, subprocess, yaml

ROOT = pathlib.Path("ops/github/issues")
FRONT_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.S)

if len(sys.argv) != 2:
    print("Usage: bootstrap_issues.py OWNER/REPO", file=sys.stderr)
    sys.exit(1)
repo = sys.argv[1]

for path in sorted(ROOT.glob("*.md")):
    raw = path.read_text(encoding="utf-8")
    m = FRONT_RE.match(raw)
    if not m:
        raise SystemExit(f"Frontmatter missing in {path}")
    meta = yaml.safe_load(m.group(1))
    body = m.group(2).strip() + "\n"
    cmd = ["gh", "issue", "create", "--repo", repo, "--title", meta["title"], "--body", body]
    labels = meta.get("labels", [])
    if labels:
        cmd += ["--label", ",".join(labels)]
    milestone = meta.get("milestone")
    if milestone:
        cmd += ["--milestone", milestone]
    assignees = meta.get("assignees", [])
    if assignees:
        cmd += ["--assignee", ",".join(assignees)]
    print(f"Creating issue from {path.name}")
    subprocess.run(cmd, check=True)

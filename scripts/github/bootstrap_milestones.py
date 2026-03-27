#!/usr/bin/env python3
import json, subprocess, sys, pathlib

if len(sys.argv) != 2:
    print("Usage: bootstrap_milestones.py OWNER/REPO", file=sys.stderr)
    sys.exit(1)
repo = sys.argv[1]
items = json.loads(pathlib.Path('ops/github/milestones.json').read_text(encoding='utf-8'))
for m in items:
    title=m['title']
    desc=m['description']
    due=m['due_on']
    cmd=['gh','api',f'repos/{repo}/milestones','--method','POST','-f',f'title={title}','-f',f'description={desc}','-f',f'due_on={due}']
    print(' '.join(cmd))
    subprocess.run(cmd, check=True)
print(f"Created {len(items)} milestones in {repo}")

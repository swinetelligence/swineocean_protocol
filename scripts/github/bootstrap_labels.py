#!/usr/bin/env python3
import json, subprocess, sys, pathlib

if len(sys.argv) != 2:
    print("Usage: bootstrap_labels.py OWNER/REPO", file=sys.stderr)
    sys.exit(1)
repo = sys.argv[1]
labels = json.loads(pathlib.Path('ops/github/labels.json').read_text(encoding='utf-8'))
for item in labels:
    name=item['name']
    color=item['color']
    desc=item['description']
    cmd=['gh','label','create',name,'--repo',repo,'--color',color,'--description',desc,'--force']
    print(' '.join(cmd))
    subprocess.run(cmd, check=True)
print(f"Applied {len(labels)} labels to {repo}")

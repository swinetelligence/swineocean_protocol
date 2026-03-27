# GitHub Import Runbook

This document turns the repository from a document corpus into a live GitHub project.

---

## 1. Purpose

The goal is not merely to upload files. The goal is to initialize the repository with:
- consistent metadata
- stable labels
- milestone structure
- seeded issues
- seeded discussions
- explicit publish order
- named maintainer roles

That way the repository starts as a protocol process, not a content dump.

---

## 2. What is already prepared

### Machine-readable assets
- `ops/github/labels.json`
- `ops/github/milestones.json`
- `ops/github/issues/*.md`
- `ops/github/discussions/*.md`
- `ops/github/publish_order.json`

### Bootstrap scripts
- `scripts/github/bootstrap_labels.py`
- `scripts/github/bootstrap_milestones.py`
- `scripts/github/bootstrap_issues.py`
- `scripts/github/bootstrap_repo.sh`

---

## 3. Day-zero sequence

1. create `swineocean-protocol`
2. push the repository corpus
3. set repository description and topics
4. enable Issues and Discussions
5. run the bootstrap scripts
6. pin the core docs in README and repo description
7. open the first discussion seeds
8. name maintainers
9. publish the launch note
10. set the first monthly reporting deadline

---

## 4. Suggested repository topics

- protocol
- governance
- research
- marine-systems
- robotics
- welfare
- simulation
- public-infrastructure
- decentralized-governance
- open-source

---

## 5. Example bootstrap commands

```bash
python3 -m pip install -r scripts/github/requirements.txt
chmod +x scripts/github/bootstrap_repo.sh
scripts/github/bootstrap_repo.sh OWNER/swineocean-protocol
```

If milestone creation collides with existing milestones, create them manually or delete duplicates first.

---

## 6. Publish order

### Wave A — doctrine first
Open in this order:
1. Launch-01
2. Launch-04
3. Launch-10
4. Launch-12
5. RFC-0001
6. RFC-0004

### Wave B — research map
7. Launch-02
8. Launch-03
9. RFC-0002
10. RFC-0003

### Wave C — simulation and architecture
11. Launch-06
12. RFC-0006

### Wave D — governance hardening
13. Launch-05
14. Launch-08
15. Launch-11
16. Launch-07
17. RFC-0005
18. RFC-0007
19. Launch-13

### Wave E — external review
20. Launch-09

This ordering ensures the repository first explains what it is, what it refuses to claim, and how it handles criticism.

---

## 7. Maintainer bootstrap

Before community scale, assign at minimum:
- 1 lead maintainer
- 1 doctrine editor
- 1 welfare steward
- 1 governance steward
- 1 repo operations maintainer

No single maintainer should own doctrine, treasury, and merge authority simultaneously.

---

## 8. Discussion seeds to publish manually

Copy from:
- `ops/github/discussions/01-welcome-and-reading-order.md`
- `ops/github/discussions/02-open-objections-thread.md`
- `ops/github/discussions/03-working-group-volunteers.md`
- `ops/github/discussions/04-external-review-call.md`
- `ops/github/discussions/05-monthly-report-expectations.md`

Suggested order:
1. welcome and reading order
2. open objections thread
3. working group volunteers
4. external review call
5. monthly report expectations

---

## 9. Branch protection baseline

Recommended minimum:
- require pull request before merge
- require 1 approval for normal docs
- require 2 approvals for `POSTULATES.md`, `GOVERNANCE.md`, `TOKEN_POLICY.md`, `docs/ethics/*`, `docs/governance/*`
- disallow force pushes on `main`
- require conversation resolution before merge

---

## 10. First pinned items

Pin or highlight:
- README.md
- WHITEPAPER.md
- POSTULATES.md
- one objections thread
- one working group volunteer thread

---

## 11. Definition of successful import

Import is successful when:
- labels exist and are coherent
- milestones exist and map to roadmap phases
- all prepared issues are opened
- at least 2 discussions are live
- maintainers are named
- first monthly report date is visible
- repository description matches doctrine

# Governance of SwineOcean Protocol
## Public v1.0

SwineOcean Protocol is governed as a public, documentation-first, research-first repository.

The goal of governance is not to simulate a state.
The goal is to make authority, responsibility, escalation, and refusal legible enough that the protocol can coordinate difficult work without hiding behind charisma or vague consensus.

---

## 1. Governance objectives

Governance exists to ensure that the repository can:

- distinguish doctrine from enthusiasm
- accept critique without paralysis
- manage red-line constraints visibly
- change carefully
- publish its reasons
- slow down or stop when required

The protocol should be judged by the quality of its constraint management, not by the speed of its expansion.

---

## 2. Governance layers

SwineOcean uses four governance layers.

### Layer A — Constitutional layer
Defines what the protocol is allowed to become.

Files:
- `POSTULATES.md`
- `PRINCIPLES.md`
- `TOKEN_POLICY.md`
- `docs/governance/TREASURY_CONSTITUTION.md`
- `docs/ethics/WELFARE_BASELINE.md`

### Layer B — Doctrine and specification layer
Defines how the protocol currently interprets its thesis.

Files:
- `WHITEPAPER.md`
- `RESEARCH_AGENDA.md`
- `ROADMAP.md`
- architecture and risk documents
- accepted RFCs

### Layer C — Operational layer
Defines how work is triaged, reviewed, assigned, and reported.

Files:
- `COMMUNITY.md`
- `CONTRIBUTING.md`
- `docs/community/MAINTAINER_GUIDE.md`
- release and reporting procedures

### Layer D — Working-layer decisions
Issue triage, RFC review, working-group notes, ADRs, editorial updates, and scoped procedural changes.

These layers are intentionally separated because not all changes should be equally easy.

---

## 3. Governance roles

### 3.1 Lead Maintainer
Responsible for repository coherence, release posture, and final editorial arbitration on non-constitutional matters.

### 3.2 Doctrine Editor
Responsible for claim hygiene, language discipline, and consistency across constitutional and whitepaper documents.

### 3.3 Welfare Steward
Responsible for protecting welfare constraints, stop conditions, and red-line escalation visibility.

### 3.4 Governance Steward
Responsible for proposal process, amendments, recusal logic, and process integrity.

### 3.5 Repo Operations Maintainer
Responsible for issues, labels, templates, milestones, release logistics, and repository hygiene.

### 3.6 External Review Coordinator
Responsible for reviewer outreach, feedback logging, and public summaries of review activity.

### 3.7 Working Group Maintainers
Responsible for scoped workstreams approved by the protocol.

No single person should permanently hold all critical roles.

---

## 4. Separation constraints

The following separation constraints are recommended from day zero and should become stricter as the project grows:

- Lead Maintainer and Welfare Steward should not be the same person for long periods.
- Governance Steward and Repo Ops may be combined temporarily, but not indefinitely if contributor volume grows.
- Treasury-related drafting should never be controlled by a single author without review from governance and doctrine roles.
- Public comms should not be allowed to silently rewrite constitutional meaning.

The point is not bureaucracy.  
The point is to reduce silent power concentration.

---

## 5. Working groups

The repository may create working groups for bounded domains such as:

- protocol doctrine and language
- welfare and bioethics
- marine systems and robotics
- data, telemetry, and simulation
- governance, legal, and treasury
- community and communications

Each working group must have:
- a charter
- named maintainers
- scope boundaries
- explicit deliverables
- public notes or issue links
- a review path back into main doctrine

Working groups may explore.
They may not create de facto doctrine by drift.

---

## 6. Proposal classes

Changes are grouped into five proposal classes.

### Class I — Editorial clarifications
Non-substantive wording improvements that do not change doctrine.

Approval:
- one maintainer review

### Class II — Operational process changes
Changes to templates, cadence, workflow mechanics, or repo operations.

Approval:
- one domain maintainer plus one ops/governance review

### Class III — Specification changes
Changes to architecture, research scope, evidence taxonomy, roadmap logic, or standard operating assumptions.

Approval:
- two maintainers, including relevant domain owner

### Class IV — Constitutional changes
Changes to postulates, welfare boundaries, token policy, treasury constitution, or proposal system fundamentals.

Approval:
- two maintainers minimum
- one must be Governance Steward or Welfare Steward where relevant
- explicit public rationale
- amendment window before merge

### Class V — Escalation decisions
Any move toward external pilot framing, irreversible commitments, or economic mechanisms with public consequences.

Approval:
- formal proposal
- multi-role review
- visible objections period
- explicit external review plan
- no merge-by-fatigue

---

## 7. RFC system

The repository uses RFCs when a proposal is:

- cross-cutting
- difficult to reverse
- likely to alter language discipline
- likely to affect governance or welfare interpretation
- likely to affect public posture

RFCs must include:
- problem statement
- claim taxonomy
- scope boundaries
- alternatives considered
- unresolved objections
- implementation path
- review request list

An RFC is not adopted because it is long.
It is adopted because it survives pressure.

---

## 8. Recusal and conflict rules

A maintainer must recuse from final approval if any of the following apply:

- direct financial interest in the outcome
- material undisclosed relationship relevant to the proposal
- dual role concentration that removes meaningful review
- public comms activity that makes neutral review implausible
- prior authorship combined with absence of independent review on a constitutional file

Recusal is not an accusation.
It is a hygiene mechanism.

See `docs/governance/CONFLICT_OF_INTEREST_POLICY.md`.

---

## 9. Welfare veto logic

The Welfare Steward may trigger a welfare review hold on any proposal that:

- weakens stop conditions
- introduces ambiguous monitoring logic
- treats welfare as an optimization target rather than a gate
- adds pilot language without corresponding welfare instrumentation assumptions
- downgrades reporting obligations around harm or uncertainty

A welfare hold does not automatically kill a proposal.
It prevents silent passage.

---

## 10. Treasury veto logic

Any treasury-related proposal must fail automatically at review if it:

- implies value capture from hypothetical future production
- implies backing by non-existent operations
- introduces reward language detached from validated work
- uses ambiguous “community ownership” language without legal and governance clarity
- attempts to outrun current doctrinal maturity

Treasury is downstream of legitimacy.

---

## 11. Transparency obligations

The repository should maintain visible public records of:

- accepted RFCs
- rejected RFCs of lasting relevance
- major doctrine edits
- unresolved objections
- review requests
- monthly maintainer notes
- material scope changes

Silence is not a neutral governance state.
Silence hides drift.

---

## 12. Amendment procedure

A constitutional amendment is required for changes to:

- postulates
- welfare red lines
- token policy core prohibitions
- treasury constitution principles
- governance role structure at constitutional depth
- rules about escalation beyond simulation and standards work

Minimum amendment path:

1. open amendment issue  
2. draft RFC or amendment note  
3. label as constitutional  
4. allow public comment window  
5. collect explicit objections  
6. publish resolution note  
7. merge only with named maintainers on record  

Constitutional files should change rarely and with visible reasoning.

---

## 13. Reporting cadence

Minimum cadence during active public phases:

- ongoing issue triage
- weekly or biweekly maintainer synthesis during launch
- monthly public protocol note
- explicit changelog for major doctrine revisions

If the project cannot report, it should reduce its outward claims.

---

## 14. Governance failure conditions

Governance should be treated as degraded if any of the following occur:

- major public claims appear without typed evidence status
- constitutional files are edited casually
- welfare concerns are answered with branding rather than mechanism
- treasury discourse dominates unresolved research questions
- critics are filtered out for discomfort rather than bad faith
- important decisions become attributable only to “the team” with no named accountability

When governance degrades, the correct action is to slow the protocol down.

---

## 15. What governance is for

The purpose of governance here is not ceremony.

It is to make sure the protocol remains able to say:
- not yet
- not like this
- not without evidence
- not without review
- not under these incentives

That is what keeps the repository public rather than merely performative.

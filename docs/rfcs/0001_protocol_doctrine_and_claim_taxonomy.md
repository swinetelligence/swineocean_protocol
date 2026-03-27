# RFC-0001 — Protocol Doctrine and Claim Taxonomy

- **Status:** Proposed
- **Authors:** Bootstrap editors
- **Protocol Layer:** constitutional
- **Related Issues:** Launch-01

---

## 1. Summary
This RFC makes the repository doctrine enforceable by introducing a mandatory claim taxonomy that every substantive document, issue, and future public statement must use.

## 2. Problem statement
The founding concept mixed memetics, engineering speculation, welfare language, governance design, and token rhetoric in a way that created reputational and scientific risk. Without a claim taxonomy, contributors can easily present aspiration as validation.

## 3. Proposal
All meaningful assertions must be tagged as one of the following:
- **Vision** — normative direction or civilizational framing
- **Hypothesis** — open claim requiring evaluation
- **Design intent** — desired system property or policy target
- **Evidence-backed** — supported by cited literature, regulation, or field data
- **Simulation-backed** — supported by transparent simulation artifacts and assumptions
- **Prototype-backed** — supported by real prototype work with documented limitations
- **Operationally verified** — supported by real-world operations and external review

## 4. Mandatory rules
1. No document may imply operational validation unless the text is explicitly tagged as such.
2. Public comms must not collapse hypothesis into evidence-backed language.
3. PR reviewers may block merges for untagged or overstated claims.
4. The whitepaper, README, and launch materials must follow the same taxonomy as internal docs.

## 5. Enforcement
- Claim-level tags are required in major RFCs, research summaries, and architecture docs.
- The Research Council reviews evidence-backed and simulation-backed assertions.
- The Risk & Ethics Council can request downgrading or rewording any claim that appears stronger than the support beneath it.

## 6. Risks and tradeoffs
This creates editorial overhead. It may also slow down writing velocity. That cost is acceptable because the alternative is narrative drift and credibility loss.

## 7. Acceptance criteria
- README and whitepaper explicitly use the taxonomy
- issue and RFC templates reference claim levels
- maintainers are authorized to request claim downgrades before merge

## 8. Review trigger
Any future pilot or token authorization attempt automatically reopens this RFC.

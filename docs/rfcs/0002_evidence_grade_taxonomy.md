# RFC-0002 — Evidence Grade Taxonomy

- **Status:** Proposed
- **Authors:** Bootstrap editors
- **Protocol Layer:** research
- **Related Issues:** Launch-02

---

## 1. Summary
This RFC defines how the repository grades evidence so that debates do not reduce to charisma, assertion volume, or selective citation.

## 2. Problem statement
The project depends on claims spanning marine systems, animal welfare, autonomy, feed pathways, regulation, and governance. These domains have different evidence cultures. Without a unified grading scheme, contributors will talk past each other.

## 3. Proposal
Every major evidence note must assign one of the following grades:
- **E0 — speculative**: concept only, no reliable support
- **E1 — suggestive**: weak support, analogies, isolated studies, or incomplete domain transfer
- **E2 — bounded**: multiple sources support part of the claim with explicit caveats
- **E3 — strong**: strong literature or regulatory grounding for the stated scope
- **E4 — operational**: repeated real-world evidence in conditions relevant to the claim

## 4. Additional metadata
Each evidence item should include:
- domain
- scope boundary
- transfer risk
- major objections
- confidence note
- what would falsify the interpretation

## 5. Use rules
1. Unsupported deployment language may not be built on E0 or E1 evidence.
2. Cross-domain analogies must state the transfer risk explicitly.
3. External review is required before using E3/E4 labels in public-facing flagship docs.
4. Evidence grades can go down as well as up.

## 6. Acceptance criteria
- add evidence-grade notation to research workflow
- update bibliography and research issue templates
- publish first annotated evidence map for top ten claims

## 7. Review trigger
When the project begins simulation or prototype work, this RFC must be extended to handle reproducibility artifacts.

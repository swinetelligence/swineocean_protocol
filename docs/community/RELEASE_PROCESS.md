# Release Process

This repository does not use hype-driven release cycles. Releases should mark coherence milestones, not cosmetic churn.

## Release types
### Patch
Editorial or housekeeping release. No semantic shift.

### Minor
Meaningful additions to research, architecture, governance, or launch materials without constitutional change.

### Major
Constitutional shift, governance redesign, stage-gate change, or any move that materially alters public interpretation.

## Release checklist
- changelog drafted
- changed docs cross-linked
- unresolved objections noted
- issue references included
- governance implications checked
- public summary written in plain language

## Suggested cadence
- patch: as needed
- minor: monthly or when a coherent set of work closes
- major: only after review windows

## Naming pattern
Use tags like:
- `v0.4.1` for patch
- `v0.5.0` for minor
- `v1.0.0` only when the protocol corpus is mature enough to survive serious external scrutiny

## Release note structure
1. what changed
2. why it changed
3. what remains unresolved
4. which claims got stronger, weaker, or narrower
5. what contributors should do next

# Welfare Baseline
## Minimum welfare doctrine for SwineOcean

This document defines the ethical minimum.  
If a future design cannot satisfy this baseline in a concrete, auditable way, it should not progress.

---

## 1. Baseline position

The protocol adopts the view that any animal-involving system must meet welfare as a primary system requirement, not as post-hoc compliance.

WOAH’s welfare principles and the broader “Five Freedoms” framing are treated as the minimum starting point, not the final specification. Background sources are listed in `docs/references/SOURCES.md`.

---

## 2. Welfare domains that must be operationalized

### Domain A — nutrition and hydration
The system must be able to specify:
- species-appropriate nutritional sufficiency
- stable access to potable water
- monitoring for underconsumption or abnormal intake
- response pathways when thresholds are crossed

### Domain B — thermal and physical comfort
The system must specify:
- shelter
- cooling / heat mitigation
- resting areas
- environmental stress thresholds
- mitigation logic for extreme conditions

### Domain C — health and disease
The system must specify:
- surveillance indicators
- triage pathways
- quarantine logic if applicable
- veterinary escalation
- humane end-of-life decision logic if ever relevant

### Domain D — behavior and social expression
The system must specify:
- behavioral repertoire considered necessary
- indicators of stress or abnormality
- crowding constraints
- aggression / injury monitoring
- enrichment logic

### Domain E — fear, distress, and handling
The system must specify:
- minimized distress pathways
- alert thresholds
- humane intervention rules
- noise / disruption considerations
- emergency procedures

---

## 3. Hard prohibitions

The protocol rejects progression if any of the following remain undefined:

- no measurable welfare indicators
- no intervention authority
- no emergency humane action path
- no environmental mitigation plan
- no external welfare review mechanism
- no stop conditions

---

## 4. Welfare telemetry concept

A serious system would likely require some mix of:
- computer vision behavior proxies
- environmental sensor streams
- intake and movement data
- alert thresholds
- human review queues
- incident logging

But telemetry is only useful if tied to decisions.

Therefore every welfare metric must map to:
- a threshold
- a severity level
- a response
- an owner
- an audit log

---

## 5. Welfare review questions

Before any live pilot can even be discussed, the following must be answerable:

1. What constitutes normal behavior in the proposed environment?
2. What indicators are reliable enough to act on?
3. What latency is acceptable between alert and intervention?
4. What conditions demand immediate pause or shutdown?
5. Who is authorized to make welfare-critical decisions?
6. How is external review incorporated?

---

## 6. External oversight requirement

The protocol does not consider internal consensus sufficient on welfare questions.

Any move toward live deployment would require:
- external veterinary input
- independent ethics review
- documented incident response pathways
- public transparency about unresolved concerns

---

## 7. Welfare success condition

A welfare section is acceptable only when an informed critic can answer:
- what is being monitored?
- how is it interpreted?
- what happens when it goes wrong?
- who is responsible?

If those answers are absent, the system is not welfare-designed.

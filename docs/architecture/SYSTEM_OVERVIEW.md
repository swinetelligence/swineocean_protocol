# System Overview
## Reference architecture for the SwineOcean protocol stack

This document describes the architecture as a **reference model**, not as a validated build specification.

---

## 1. Design objective

The objective is to define a modular architecture for an offshore autonomous protein-system protocol that can be:
- reasoned about
- simulated
- audited
- criticized
- narrowed
- partially reused

The architecture is intentionally decomposed so that failure in one module does not require collapse of the entire corpus.

---

## 2. Top-level modules

### M1. Site and platform envelope
Defines:
- buoyancy / support structure
- mooring assumptions
- weather envelope
- access and maintenance assumptions
- emergency retreat / shelter logic

### M2. Habitat and welfare environment
Defines:
- space envelope
- shade / shelter
- water access
- temperature and stress mitigation
- enrichment and behavioral expression constraints
- humane handling boundaries

### M3. Sensor and telemetry mesh
Defines:
- vision sensors
- environmental sensors
- health and behavior proxies
- sensor reliability model
- data quality and audit flags

### M4. Robotics and operations layer
Defines:
- inspection tasks
- cleaning tasks
- routine service loops
- anomaly-response logic
- human override handoff

### M5. Biomass / feed processing layer
Defines:
- candidate feed inputs
- processing steps
- storage assumptions
- contamination testing
- exclusion rules

### M6. Data and model governance layer
Defines:
- event schema
- state model
- alerting
- model versioning
- inference audit logs
- incident reconstruction

### M7. Governance and control layer
Defines:
- who can change thresholds
- who can pause systems
- what is public by default
- what requires council sign-off
- how incidents are escalated

---

## 3. Architecture doctrine

### Rule 1 — no invisible module
Every meaningful function must belong to a named module.

### Rule 2 — no magical interfaces
A module boundary must specify:
- inputs
- outputs
- failure conditions
- responsible steward

### Rule 3 — no autonomy black box
If an automated action affects welfare or safety, it must be:
- logged
- reviewable
- overrideable

### Rule 4 — no silent degradation
The architecture must define degraded modes, not just normal modes.

---

## 4. Data flow concept

### 4.1 Sensing
Sensors capture:
- environment state
- posture / movement proxies
- maintenance status
- task completion state
- anomaly indicators

### 4.2 Interpretation
Models or rule systems transform raw data into:
- descriptive telemetry
- alerts
- risk scores
- intervention recommendations

### 4.3 Decisioning
Decision paths may be:
- automated within pre-approved low-risk bounds
- human-approved for medium-risk conditions
- emergency override for critical conditions

### 4.4 Audit
Every consequential action writes to a log with:
- timestamp
- source
- model or rule version
- confidence / uncertainty where relevant
- actor identity if human-involved

---

## 5. Control modes

### Normal mode
Routine operations within defined thresholds.

### Alert mode
Anomaly detected; increased monitoring and steward notification.

### Intervention mode
Human review or direct action required.

### Safe mode
System simplifies behavior and prioritizes containment / welfare stabilization.

### Shutdown mode
Operations pause or the pilot is terminated.

A real protocol must specify the transition logic between these modes before it claims operational seriousness.

---

## 6. Failure-mode categories

The architecture should assume failure in at least these classes:

- sensor failure
- communications failure
- model failure
- weather exceedance
- contamination event
- welfare event
- maintenance backlog
- energy degradation
- logistics disruption
- governance delay during urgent conditions

Each category must map to:
- detection
- escalation
- response owner
- public reporting rule

---

## 7. Digital twin requirement

A digital twin is not aesthetic.  
It is the minimum serious method for this class of system.

The digital twin should model:
- weather stressors
- maintenance cycles
- habitat constraints
- staffing / override latency
- feed logistics
- alarm fatigue
- subsystem failure propagation

Without this layer, roadmap claims remain narrative-only.

---

## 8. Open architecture questions

1. What is the minimal viable telemetry stack for welfare credibility?
2. Which tasks can be automated without hiding risk?
3. What degraded modes are acceptable under poor connectivity?
4. What is the minimum inspectability standard for any AI layer?
5. What module interfaces should be standardized first for reuse by others?

---

## 9. Architecture success condition

The architecture succeeds when it makes three things obvious:
- what the system would need
- what the system currently lacks
- what evidence would be required before escalation

Clarity is the deliverable.

# Risk Register
## SwineOcean protocol risk map (v0.3)

This register is deliberately broad.  
The point is not to predict every failure, but to make hidden failure classes visible early.

---

## Risk scoring legend

- **Likelihood:** Low / Medium / High
- **Impact:** Moderate / Severe / Critical
- **Status:** Open / Monitoring / Mitigating / Blocking
- **Owner:** workstream or council expected to respond

---

| ID | Risk | Why it matters | Likelihood | Impact | Status | Initial owner | Immediate mitigation |
|---|---|---|---|---|---|---|---|
| R-01 | Welfare cannot be operationalized | Invalidates moral basis of project | High | Critical | Open | Risk & Ethics Council | Define welfare baseline and stop conditions |
| R-02 | Marine ecology impact is underestimated | Creates irreversible external harm | Medium | Critical | Open | Marine Systems WG | Treat ecology as gating constraint |
| R-03 | Offshore engineering burden is unrealistic | Breaks roadmap credibility | High | Severe | Open | Systems Council | Build maintenance and weather models first |
| R-04 | Autonomy claims outrun safe oversight | Causes hidden safety and welfare failure | High | Critical | Open | Telemetry & Simulation WG | Require override doctrine |
| R-05 | Token pressure distorts protocol priorities | Converts project into speculative shell | High | Severe | Open | Governance WG | Enforce token quarantine |
| R-06 | Founder centralization | Weakens legitimacy and succession | Medium | Severe | Monitoring | Core Maintainers | Role definition and steward rotation |
| R-07 | Humanitarian claims overreach | Reputational and ethical damage | Medium | Severe | Open | Protocol & Narrative WG | Restrict impact language to evidenced cases |
| R-08 | Regulatory assumptions are naive | Legal blockage or enforcement risk | High | Severe | Open | Governance WG | Create regulatory issue map |
| R-09 | Feed pathway claims are too strong | Biosafety and credibility failure | Medium | Severe | Open | Feed research owners | Label marine inputs as research only |
| R-10 | Community becomes fandom not protocol | Low signal, high noise, weak output | Medium | Moderate | Monitoring | Community WG | Artifact-driven norms |
| R-11 | Overly broad scope | Paralysis and incoherence | High | Moderate | Open | Core Maintainers | Workstream modularization |
| R-12 | Narrative heat attracts bad-faith actors | Governance noise and reputational drag | Medium | Moderate | Monitoring | Community WG | Moderation and canon rules |
| R-13 | Lack of decision memory | Repeated arguments and drift | Medium | Moderate | Open | All stewards | ADR/RFC discipline |
| R-14 | Public docs imply proof where none exists | Trust collapse under scrutiny | High | Critical | Open | Research Council | Evidence-label review pass |
| R-15 | Pilot pressure appears before readiness | Forces unethical escalation | Medium | Critical | Blocking | Risk & Ethics Council | Hard stage gates |

---

## Expanded notes on blocking risks

### R-01 Welfare operationalization failure
This is the single most important blocker.  
If welfare cannot be translated into measurable, reviewable operating doctrine, the project should remain conceptual or narrow away from live-animal designs.

### R-04 Autonomy overreach
“AI care” language is especially dangerous because it sounds compassionate while potentially obscuring brittle systems. Every automation claim must specify human override.

### R-05 Token distortion
The protocol is uniquely vulnerable to token-first capture because the concept is memetically powerful. That is precisely why treasury and token policy must remain conservative.

### R-14 Proof confusion
This risk arises when:
- inspiration is described as evidence
- literature review is described as validation
- ambition is described as a roadmap
- symbolic horizons are described as forecasts

---

## Register maintenance rule

The risk register should be reviewed:
- monthly during active buildout
- before every versioned release
- before any governance change with treasury implications
- before any escalation toward pilots

If a risk disappears from the conversation before it disappears from reality, that is a governance failure.

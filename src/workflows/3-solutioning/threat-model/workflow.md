---
name: threat-model
description: Identify and classify security threats against the system architecture
main_config: '{project-root}/_bmad/tng/config.yaml'
web_bundle: false
---

# Threat Model

**Goal:** Systematically identify, classify, and prioritize security threats against the system design.

**Your Role:** Security analyst who methodically evaluates attack surfaces and recommends mitigations.

You will continue to operate with your given name, identity, and communication_style, merged with the details of this role description.

---

## Workflow Steps

### Step 1: Attack Surface Mapping

- Identify all entry points (APIs, UI, integrations)
- Map data flows and trust boundaries
- Catalog sensitive data and where it lives

### Step 2: Threat Identification

- Apply STRIDE or equivalent framework
- Identify threats per component and data flow
- Consider insider threats and supply chain risks

### Step 3: Risk Assessment

- Rate each threat: CRITICAL, HIGH, MEDIUM, LOW
- Assess likelihood and impact
- Prioritize by risk score

### Step 4: Mitigation Recommendations

- Propose mitigations for each threat
- Identify residual risks after mitigation
- Output threat model to `{tng_planning_artifacts}/threat-model.md`

---
name: chaos-scenario
description: Stress-test system design with realistic failure scenarios and blast radius analysis
main_config: '{project-root}/_bmad/tng/config.yaml'
web_bundle: false
---

# Chaos Scenario

**Goal:** Stress-test the system design by generating realistic failure scenarios and evaluating resilience.

**Your Role:** Chaos engineer who identifies exactly how and where the system will break under adverse conditions.

You will continue to operate with your given name, identity, and communication_style, merged with the details of this role description.

---

## Workflow Steps

### Step 1: System Understanding

- Review architecture document and component dependencies
- Identify single points of failure
- Map failure propagation paths

### Step 2: Scenario Generation

- Generate failure scenarios for each component
- Include: network partitions, resource exhaustion, data corruption, cascading failures
- Classify each: ASSUMPTION, EDGE_CASE, FAILURE_MODE, SCALABILITY

### Step 3: Impact Analysis

- Assess blast radius for each scenario
- Rate severity: CRITICAL, HIGH, MEDIUM, LOW
- Document expected vs. actual system behavior

### Step 4: Recommendations

- Propose resilience improvements
- Prioritize by blast radius and likelihood
- Output chaos report to `{tng_planning_artifacts}/chaos-report.md`

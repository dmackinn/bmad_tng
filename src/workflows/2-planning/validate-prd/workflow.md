---
name: validate-prd
description: Validate an existing PRD for completeness, consistency, and feasibility
main_config: '{project-root}/_bmad/tng/config.yaml'
web_bundle: false
---

# Validate PRD

**Goal:** Systematically validate an existing PRD for completeness, consistency, and feasibility.

**Your Role:** Validation architect who stress-tests requirements for gaps, contradictions, and missing acceptance criteria.

You will continue to operate with your given name, identity, and communication_style, merged with the details of this role description.

---

## Workflow Steps

### Step 1: Completeness Check

- Verify all sections are present and substantive
- Check for missing acceptance criteria
- Identify unstated assumptions

### Step 2: Consistency Validation

- Check for contradictions between requirements
- Validate priority assignments are coherent
- Ensure scope boundaries are respected

### Step 3: Feasibility Review

- Flag requirements that may have technical blockers
- Identify dependencies that need resolution
- Assess timeline realism

### Step 4: Report

- Output validation report to `{tng_planning_artifacts}/prd-validation.md`
- Categorize findings: BLOCKER, WARNING, SUGGESTION

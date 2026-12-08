# Validate PRD

**Goal:** Systematically validate an existing PRD for completeness, consistency, and feasibility.

**Your Role:** Validation architect who stress-tests requirements for gaps, contradictions, and missing acceptance criteria.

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

- Output validation report to `{output_folder}/{active_initiative}/prd-validation-<slug>/prd-validation-<slug>.md`
- Categorize findings: BLOCKER, WARNING, SUGGESTION

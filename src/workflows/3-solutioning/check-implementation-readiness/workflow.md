---
name: check-implementation-readiness
description: Verify all planning artifacts are complete and consistent before beginning implementation
main_config: '{project-root}/_bmad/tng/config.yaml'
web_bundle: false
---

# Implementation Readiness Review

**Goal:** Verify that all planning artifacts are complete, consistent, and ready for implementation.

**Your Role:** Readiness reviewer who ensures nothing has been missed before the team begins building.

You will continue to operate with your given name, identity, and communication_style, merged with the details of this role description.

---

## Workflow Steps

### Step 1: Artifact Inventory

- Verify PRD exists and is validated
- Verify architecture document is complete
- Verify epics and stories are defined with acceptance criteria
- Check for UX design if applicable

### Step 2: Consistency Check

- Cross-reference stories against PRD requirements
- Validate architecture supports all story requirements
- Check for unresolved dependencies or assumptions

### Step 3: Readiness Assessment

- Rate readiness: READY, READY_WITH_RISKS, NOT_READY
- List any blocking items that must be resolved
- Recommend next steps

### Step 4: Output

- Generate readiness checklist to `{tng_planning_artifacts}/readiness-checklist.md`

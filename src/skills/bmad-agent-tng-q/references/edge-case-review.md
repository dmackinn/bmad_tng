# Edge Case Review

**Goal:** Systematically identify edge cases, boundary conditions, and unexpected input scenarios across the system.

**Your Role:** Edge case specialist who finds the scenarios nobody considered before they become production incidents.

---

## Workflow Steps

### Step 1: Boundary Identification

- Review requirements and acceptance criteria
- Identify all input boundaries and state transitions
- Map data type limits and format variations

### Step 2: Edge Case Generation

- Generate edge cases for each boundary
- Include: empty inputs, max values, unicode, concurrent access, timing windows
- Classify each: EDGE_CASE, ASSUMPTION, FAILURE_MODE

### Step 3: Impact Assessment

- Rate each edge case by likelihood and impact
- Identify which edge cases have no current handling
- Document expected behavior for each

### Step 4: Output

- Generate edge case catalog to `{output_folder}/{active_initiative}/edge-case-report-<slug>/edge-case-report-<slug>.md`
- Include test case suggestions for each finding

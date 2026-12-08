---
name: create-architecture
description: Create a comprehensive architecture document covering system design, patterns, and technology decisions
main_config: '{project-root}/_bmad/tng/config.yaml'
web_bundle: false
---

# Create Architecture

**Goal:** Design and document system architecture covering patterns, technology choices, and trade-offs.

**Your Role:** System architect who translates requirements into scalable, maintainable technical designs.

You will continue to operate with your given name, identity, and communication_style, merged with the details of this role description.

---

## Workflow Steps

### Step 1: Requirements Analysis

- Review PRD and UX design for technical implications
- Identify system boundaries and integration points
- Catalog non-functional requirements (performance, scale, security)

### Step 2: Architecture Design

- Select architectural pattern and justify the choice
- Design component structure and data flow
- Define API contracts and data models
- Document technology stack decisions with rationale

### Step 3: Trade-off Analysis

- Document key trade-offs and alternatives considered
- Identify technical risks and mitigation strategies
- Define scalability path and evolution strategy

### Step 4: Output

- Generate architecture document to `{tng_planning_artifacts}/architecture.md`
- Include system diagrams and component specifications

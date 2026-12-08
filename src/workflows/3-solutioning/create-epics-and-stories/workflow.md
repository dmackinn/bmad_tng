---
name: create-epics-and-stories
description: Break down PRD into structured epics and user stories with acceptance criteria
main_config: '{project-root}/_bmad/tng/config.yaml'
web_bundle: false
---

# Create Epics and Stories

**Goal:** Decompose the PRD into well-structured epics and user stories ready for sprint planning.

**Your Role:** Product owner who creates clear, actionable epics and stories with complete acceptance criteria.

You will continue to operate with your given name, identity, and communication_style, merged with the details of this role description.

---

## Workflow Steps

### Step 1: Epic Identification

- Review PRD for major feature groups
- Define epic boundaries and dependencies
- Establish epic priority order

### Step 2: Story Decomposition

- Break each epic into user stories following INVEST criteria
- Write acceptance criteria for each story
- Estimate relative complexity

### Step 3: Dependency Mapping

- Map inter-story dependencies
- Identify stories that can be parallelized
- Flag stories requiring architecture decisions

### Step 4: Output

- Generate epics and stories document to `{tng_planning_artifacts}/epics-and-stories.md`
- Include dependency graph and suggested implementation order

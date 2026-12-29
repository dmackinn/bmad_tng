# 🖖 TNG: The Enterprise Crew for BMad

> *Captain's log, supplemental. The ship's software backlog has outgrown any one officer. I've called the senior staff to the observation lounge. We'll handle it the way we handle everything else on this ship: in a staff meeting, and preferably before Q shows up.*

TNG is a [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD) module that adds the senior staff of the *Enterprise-D* to your project as AI agents. Each officer has a job on the delivery team. Picard is the product owner, Riker runs the sprint, Data writes the code, Worf handles QA and security, and so on down the table. Q is also here, mostly to break your plans.

Each officer is a standalone skill, so they work in any coding agent the skills CLI supports (Claude Code, Cursor, Codex and others). They plug into BMad v7's config, customization and party mode like any other BMad agent, and they do the work with BMad Method's own workflows: PRDs and architecture through `bmad-facilitate`, the ticket tree, builds, `bmad-code-review` and the rest. You get BMad's process with the Enterprise crew doing the talking.

## Why the TNG crew?

My original motivation to build this was because I was having a hard time remembering the names and roles of the built-in BMad agent personas, Amelia, Winston, John, Mary. Yes, I'm working with BMad daily but what each agent's role was by their name was painful. I had just started a year-long re-watch of the Star Trek: TNG box set and realized each member of that crew you knew exactly what their role was. It was pretty easy to map their personas to software development roles and I could now quickly talk to my agents by name and have them perform a task.

I also built it because the TNG crew is very good at the thing I want agents to be good at: walking into a problem nobody has seen before and working it out. Time loops, rogue holograms, a Borg cube parked off the bow. The answer almost never came from one person. Picard would pull everyone into the observation lounge, Geordi would explain what was broken, Worf would argue for raising shields, Troi would point out what everyone else had missed, and then Picard would make a call.

That's roughly how a good delivery team works, and it turns out to be a useful model for AI agents too. One agent on its own tends to agree with itself. A few agents with different jobs and different instincts will poke holes in each other's ideas, which you want to happen before anything gets merged. So the module ships with its own party-mode group, and the personas are written to push back on each other.

A few other things made them a good fit.

The roles line up well. Picard owns the mission and decides what's in scope, which is the product owner's job. Riker keeps the duty roster and the day-to-day running, so he got the scrum master seat. Geordi spends half the series getting something to work under impossible constraints, and that's most of architecture. Worf treats everything as a potential threat, which is a decent qualification for QA and security. Crusher won't treat anything until she knows what's wrong with it, so she does code review and debugging, and Troi's ability to read people makes her the UX and requirements person.

They cover each other's weak spots. Data takes everything literally, and Troi catches what he misses. Riker wants to go in fast while Worf wants the shields up first. Geordi is an optimist and Crusher is a skeptic. Q turns up uninvited to explain why the plan won't work, and when the room is stuck Guinan usually says the thing that gets it moving again.

They're comfortable not knowing yet. A lot of the show is the crew staring at sensor readings that make no sense, coming up with a theory, testing it and getting it wrong a couple of times before they get it right. In "Cause and Effect" the ship is stuck in a time loop, and the way out is Data planting a hint for his future self. Debugging a codebase you didn't write feels a lot like that.

And everyone already knows them, models included. You don't need pages of prompt to get a believable Data or Picard. A few lines will do, and the voice holds up over a long session. It's also easier to remember "have Worf look at this" than the name of a security-audit skill.

## The crew

| | Officer | Role | Menu codes |
|---|---|---|---|
| ☕ | **Picard** | Product Owner | `CP` create a PRD · `VP` validate a PRD · `CE` epics and stories · `IR` implementation readiness · `CC` course correction |
| 🪑 | **Riker** *(Number One)* | Scrum Master | `SP` plan and start the next tickets · `CS` prepare the next story · `SS` status · `ER` epic retrospective · `CC` course correction |
| 🤖 | **Data** | Developer | `DS` build a story or change · `CR` code review |
| 👁️ | **La Forge** *(Geordi)* | Architect | `CA` architecture document · `IR` implementation readiness · `TM` threat model |
| 💜 | **Troi** *(Deanna)* | UX Designer & Analyst | `BP` brainstorm · `RG` requirements gathering · `DX` domain research · `CU` UX design |
| 🛡️ | **Worf** | QA & Security Engineer | `QA` API and end-to-end tests · `SA` security audit · `TM` threat model |
| 🩺 | **Crusher** *(Beverly)* | Code Reviewer & Debugger | `CR` code review · `DG` diagnose a bug · `TD` tech-debt assessment |
| 🌟 | **Wesley** | Junior Developer | `QS` quick spec · `QD` quick dev · `SC` scaffold a project |
| ⚡ | **Q** | Chaos Engineer | `CH` chaos scenario · `EC` edge-case review · `DA` devil's advocate |
| 🎩 | **Guinan** | Mentor & Advisor | `RD` rubber duck · `PS` perspective shift · `DR` decision reflection |

Some of them have habits worth knowing about:

- Data reads the ticket and its plan in full before he says a word about the work, and won't say a test passes unless he actually ran it.
- Worf labels every finding CRITICAL, HIGH, MEDIUM or LOW and won't water any of them down. Code without tests has no honor.
- Q files everything he finds as an ASSUMPTION, EDGE_CASE, FAILURE_MODE or SCALABILITY problem and gives you a scenario that reproduces it.
- Guinan doesn't write code or documents. She'll just keep asking you questions until you work it out.

## BMad's workflows, the crew's voices

The officers don't carry their own copies of BMad's processes. Each menu item hands the work to the BMad Method workflow that does that job, and the officer stays in character while it runs:

| Officer | Runs |
|---|---|
| Picard | PRDs through `bmad-facilitate`; turning a PRD into epics and stories, readiness checks and replanning through BMad's ticket workflow |
| Riker | The ticket workflow's board and story preparation; `bmad-retrospective` |
| Data | BMad's developer workflow for stories and changes; `bmad-code-review` |
| Wesley | The developer workflow for quick specs, small changes and scaffolding |
| Crusher | `bmad-code-review`, then her own diagnosis; debugging and bug fixes through the developer workflow |
| La Forge | Architecture, readiness checks and threat models through `bmad-facilitate` |
| Worf | API and end-to-end tests through the developer workflow; security audits and threat models through `bmad-facilitate` |
| Troi | `bmad-brainstorming`, `bmad-deep-recon`, and requirements and UX design through `bmad-facilitate` |
| Q | `bmad-review` with its edge-case and adversarial lenses; his chaos scenarios are his own |
| Guinan | Nothing. She only talks |

BMad's ticket workflow ships inside Sofia's skill (`bmad-agent-po`). Picard and Riker render it with themselves in her place, so she never shows up. The developer workflow ships inside Amelia's (`bmad-agent-dev`), and Data, Wesley, Crusher and Worf run it the same way. BMad's own agents are still installed with the method module, but the crew never hands you to them: where a workflow would send you to John, Sally or Winston, the officer sends you to Picard, Troi or La Forge instead.

## How a feature moves through the ship

Roughly, from idea to merged code:

```text
  Troi ─────▶ Picard ─────▶ La Forge ─────▶ Picard + La Forge ─────▶ Riker ─────▶ Data ─────▶ Crusher / Worf ─────▶ Riker
 explore      PRD, epics    architecture    readiness check          board,       build       review, audit           retro
 & research   & stories                                              stories
```

You don't have to use every step. Wesley handles small, well-defined jobs like a quick spec, a quick fix or scaffolding when a full story would be overkill. Q can be brought in at any point to stress-test a plan, though he tends to show up whether you ask or not. Guinan is in Ten Forward whenever you need to think out loud.

## Installation

You'll need Node.js, for `npx`, and [uv](https://docs.astral.sh/uv/), which BMad uses to run its scripts.

### 1. Install BMad and the crew

From your project root:

```bash
npx bmad-method install -m method,dmackinn/bmad_tng/src/skills
```

That installs BMad's core tools, the BMad Method workflows the crew runs, and the crew. Add `-t claude-code` (or another agent id from `npx bmad-method --list-tools`) to choose which coding agent gets the skills.

The crew needs BMad v7.3.0 or newer. Already using it? Add the crew on its own:

```bash
npx skills add dmackinn/bmad_tng --skill '*'
```

Or from a local clone, `npx skills add /path/to/bmad_tng --skill '*'`.

### 2. Set up

In your coding agent, say:

```text
bmad setup
```

The BMad Agent records the modules, checks them and lists the crew. If anything the crew needs from BMad Method is missing, it offers to install it. There's nothing else to configure, because TNG writes to the output folder your project already uses for BMad.

### 3. The crew takes over party mode

The first time you talk to any officer, they make the TNG crew party mode's default room, so `party mode` opens in the observation lounge instead of with BMad's own agents. They tell you when they do it. The setting goes in `_bmad/custom/bmad-party-mode.toml`, so your whole team gets the same room:

```toml
[workflow]
default_party = "tng-crew"
```

To bring back every installed agent, set `default_party = ""` in that file, or in `_bmad/custom/bmad-party-mode.user.toml` to change it just for you. The crew never touches the setting once either file has it, including when you've set it to `""`.

## Talking to the crew

Address an officer by name. They also answer to the usual nicknames:

```text
Picard, let's draft a PRD for the subscription billing feature.
Number One, what's our sprint status?
Data, implement the next ready story.
Geordi, can our current architecture handle ten times the traffic?
Q, tear this migration plan apart.
```

Once an officer is active you can use the menu codes from the table above (`CP`, `SS`, `DS` and so on), or ask them what they can do.

To get everyone in one room, start party mode. Once the crew has set the default room, plain `party mode` is enough; before that, or if you've changed the default, name the group:

```text
party mode --party tng-crew
```

The group has memory turned on, so the next meeting picks up where the last one left off, old arguments included.

### Where output goes

The crew writes to your BMad output folder (`_bmad-output/` unless you've changed it), inside the active initiative if you have one:

| What | Where |
|---|---|
| Documents from BMad's templates (PRDs, architecture, UX, security reviews) | `_bmad-output/<initiative>/<template>-<slug>/` |
| Epics, stories and their status | BMad's ticket tree, under `_bmad-output/<initiative>/` |
| Build plans | Beside the ticket they build, or `plan-<slug>.md` for work with no ticket |
| The crew's own notes (Q's chaos scenarios, Crusher's tech-debt assessments) | `_bmad-output/<initiative>/<type>-<slug>/<type>-<slug>.md` |

With no active initiative, the `<initiative>/` part is dropped. The BMad Agent (`bmad`) can set or switch initiatives for you.

### Project context

If your project has a `project-context.md`, every officer reads it when they start and treats it as standing orders. It's a good place for the conventions, constraints and decisions you want the whole crew to follow.

## Customizing

Each officer picks up override files from your project, so you can tweak a persona or add a capability without forking the module:

| File | Scope |
|---|---|
| `_bmad/custom/bmad-agent-tng-<name>.toml` | Team. Committed, applies to everyone |
| `_bmad/custom/bmad-agent-tng-<name>.user.toml` | Personal. Git-ignored |

For example, to give Worf an extra principle and a new menu item:

```toml
[agent]
principles = ["Every dependency upgrade gets a changelog review before it merges."]

[[agent.menu]]
code = "DP"
description = "Dependency Patrol - audit dependencies for known vulnerabilities"
prompt = "Audit the project's dependencies for known vulnerabilities and stale versions, and report each with its severity and a fix."
```

Arrays like `principles` are added to the defaults. A menu item with the same `code` as a shipped one replaces it, and a new code adds an item. If you'd rather not edit TOML by hand, ask the `bmad-customize` skill to write these files for you.

## Updating

```bash
npx skills update -p -y
```

You can also ask the BMad Agent for `bmad update`. If you installed from a local clone, run the same `npx skills add` command again.

## Repository layout

```text
src/skills/
├── bmod-tng/                    # module record (read by BMad, never invoked)
│   ├── bmod.toml                # code, version, member skills, requirements
│   ├── roster.toml              # the crew and the tng-crew party group
│   ├── retired.toml             # skills this module no longer ships
│   ├── help/routing.toml        # how the BMad Agent routes requests to the crew
│   └── scripts/party_default.py # makes tng-crew party mode's default room
└── bmad-agent-tng-<officer>/
    ├── SKILL.md                 # trigger description and activation
    ├── customize.toml           # persona, principles and menu
    ├── bmod.toml                # module membership and help metadata
    ├── assets/                  # how Picard and Riker run BMad's ticket workflow, and
│                            #   Data, Wesley, Crusher and Worf its developer workflow
    └── references/              # Q: the chaos scenario
```

## Upgrading from 2.1

BMad 7.3 retired `bmad-qa-generate-e2e-tests` and deprecated `bmad-build`, so the crew no longer uses either:

- TNG now needs BMad v7.3.0 or newer. Run `npx bmad-method update`, then `bmad setup`.
- Data, Wesley, Crusher and Worf run the developer workflow in `bmad-agent-dev`. A build from a ticket or spec writes `*-result.md` beside it, and Wesley's quick spec writes `spec-<slug>.md`.
- Settings in `_bmad/custom/bmad-build.toml` don't carry over. Ask `bmad-customize` to move them to `bmad-agent-dev.toml`.
- Review depths are now `none` (builds only), `low`, `medium` and `high`. `medium` replaces `quick` and `high` replaces `thorough`.

## Upgrading from 2.0

In 2.1 the crew hands its work to BMad Method's workflows instead of carrying its own copies:

- TNG now needs BMad's method module. `bmad setup` offers to install whatever is missing.
- Picard and Riker keep epics, stories and their status in BMad's ticket tree. `sprint-status.yaml` isn't used anymore, and Riker's sprint planning means ordering and starting the next tickets.
- Data, Wesley and Crusher build and review through BMad's own workflows, so a build writes its result beside its ticket instead of a Dev Agent Record in the story file.
- The first officer you talk to makes the TNG crew party mode's default room. See [The crew takes over party mode](#3-the-crew-takes-over-party-mode).

## Upgrading from 1.x

Version 1.x was built for the BMad v6 installer (`module.yaml`, `_bmad/tng/`). Version 2.0 is a native BMad v7 module, and a few things changed:

- You install it with `npx skills add` and `bmad setup tng` instead of the v6 installer.
- Documents go in the initiative folder instead of `planning-artifacts/` and `implementation-artifacts/`, and the folder settings are gone.
- The `bmad-agent-tng-dispatch` skill is retired, since each officer now answers to their own name. `bmad setup` will offer to remove it.
- The 1.x files in `_bmad/tng/`, such as `config.yaml`, aren't used anymore and can be deleted. From 2.1, `bmad setup` keeps the crew's script in `_bmad/tng/scripts/`, so leave that folder alone.

## License

TNG is licensed under the [Apache License 2.0](LICENSE). You can use it, change it and share it, commercially too. If you redistribute it or something built on it, keep the [NOTICE](NOTICE) file with it so the credit goes along.

## Disclaimer

This is an unofficial fan project. It isn't affiliated with, endorsed by or sponsored by CBS Studios or Paramount. *Star Trek* and related names are trademarks of their respective owners. The crew personas are my own descriptions, written for software-delivery roles.

<p align="center"><em>Make it so.</em> 🖖</p>

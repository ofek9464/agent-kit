# Agent kit

Agent Kit gives Codex and Claude Code the same skills on every PC. GitHub stores the shared copy. The installer links each approved skill into both agents, so one pull updates both.

The goal is simple: keep control of the process while giving agents reliable ways to learn existing projects, clarify ideas, write specs, build, test, review, debug, teach, and hand work to another session.

## How it works

```text
                         GitHub
                            |
                         git pull
                            |
                     local Agent Kit
                      /            \
             Codex skills      Claude skills
                      \            /
                         same skills
```

A **skill** is an instruction package stored in a `SKILL.md` file. A **workflow** is the sequence of steps an agent follows. Some skills contain a complete workflow. Others provide one supporting part.

Approved skills are available for automatic discovery. User-started skills begin when you request their workflow in natural language, name them, or approve a recommendation; a topic mention alone does not start them. They may call supporting skills, but you still control major changes to the work.

```text
rough idea
   |
   +-> grill-me ---------------------------> clear plan
   |
   +-> grill-with-docs -> grilling --------> decisions + project language
                                      |
                                      v
discussion -> to-spec -> implement -> tdd -> code-review
                  |
                  +-> prototype, when a quick experiment is more useful
```

The repository has four reusable parts:

- `skills/approved/` contains reviewed skills installed into both agents.
- `skills/experimental/` holds drafts that the installer ignores.
- `rules/` contains short instructions that should apply in every conversation.
- `mcp/` contains safe configuration templates for outside tools. Credentials stay out of Git.

## Rules the agents follow

The framework includes shared working rules for Codex and Claude Code. They tell the agent to:

- Write clear, natural prose while preserving your meaning, tone, and formatting.
- Suggest one useful primary workflow when it would help, using the framework list and available project or plugin skills. Combine applicable supporting skills within authorized work; a suggestion does not start a manual workflow.
- Use [learn-project](skills/approved/learn-project/SKILL.md) before substantial project work when context is missing or stale. The skill contains the steps for checking evidence, maintaining notes, and handling uncertainty.

Read the full rules for [Codex](rules/codex/AGENTS.md) or [Claude Code](rules/claude/CLAUDE.md). The installer adds them to each agent's personal instruction file.

## Toolbox

| User-started skill | What it does |
| --- | --- |
| `grill-me` | Questions a rough idea until the important choices are clear |
| `grill-with-docs` | Clarifies a project idea and records terms and decisions |
| `ui-design-discovery` | Explore a new or existing UI through questions, image alternatives, and an optional mock-data artifact |
| `to-spec` | Turns an agreed discussion into a buildable specification |
| `prototype` | Builds a disposable experiment to answer a design question |
| `implement` | Builds an approved spec, tests it, and reviews the result |
| `course-teacher` | Runs a multi-session course in a separate learning folder |
| `codebase-teacher` | Explains an existing project or change |
| `small-chunks` | Keeps the conversation to one user-paced step at a time |

`choose-workflow` is the router. It considers useful skills at project start, when a workflow need emerges, and at phase transitions. Recommendations do not start a workflow; an existing user request can already authorize it. Supporting skills such as `domain-modeling`, `grilling`, `how`, `why`, `tdd`, and `code-review` provide reusable steps. `learn-project`, `diagnosing-bugs`, and `writing-for-agents` activate when a task matches them. `unslop` cleans up user-facing prose automatically. Ask `to-tasks` to split an agreed specification into tasks before implementation when the work needs a breakdown.

[handoff](skills/approved/handoff/SKILL.md) quietly maintains per-conversation recovery checkpoints at meaningful milestones during authorized multi-stage work. It continues the active task after saving; transferring work to another session still requires a user request.

[find-skills](skills/approved/find-skills/SKILL.md) adapts Vercel's external skill discovery. It checks the installed toolbox first, searches when you request external options or a concrete capability is missing, and reviews candidate instructions and supporting files before recommending one. Searching does not authorize installation; reviewed personal additions stay in Agent Kit so Codex and Claude share the same source.

[academic-presentations](skills/approved/academic-presentations/SKILL.md) prepares editable coursework and project-defense decks. It asks a short discovery round, plans slide count from speaking time, and shows the sequence and designed samples before full production; it combines the host's available presentation tools.

[sales-presentations](skills/approved/sales-presentations/SKILL.md) builds customer sales decks, product demos, proposals, and internal adoption pitches around buyer value, real product evidence, and a concrete next step. It uses the host presentation tools and shares editable-slide, Hebrew direction, and rendered-output verification with academic-presentations.

[clear-human-editor](skills/approved/clear-human-editor/SKILL.md) edits prose while preserving meaning and evidence. It includes guidance for reader context, authorial voice, developing reasoning, long-document structure, avoiding repetition, and Hebrew/English Word layout. New formatted documents require rendering and visual inspection of every page. Recheck affected pages after local edits, and the whole document after global layout changes or when required; use the relevant document or PDF tools.

[cv-editor](skills/approved/cv-editor/SKILL.md) drafts and tailors CVs from verified career evidence. It combines clear-human-editor with the chosen document or Canva workflow, separates certifications from training, and verifies that the final candidate-specific result is saved.

When substantial work begins in an existing project, `learn-project` performs a lightweight orientation. It verifies documentation against implementation evidence and studies related repositories or external material only when the task needs them. Its maintained notes stay local under `.agents/knowledge/` and are excluded from Git.

See the [approved skill catalog](skills/approved/choose-workflow/references/catalog.md) for every skill, its trigger, and what may call it.

## Using a skill

Ask naturally or name the skill directly:

```text
Use choose-workflow. I have a rough app idea. What should I start with?
Use grill-with-docs to question me about this feature.
Use to-spec to turn our agreed plan into a specification.
Use implement on the approved specification.
Use small-chunks for the rest of this conversation.
```

A request in natural language is enough. Asking about a skill gives advice only. For example, “תתחקר את השיחה הזאת” starts [retro](skills/approved/retro/SKILL.md) for the current conversation. “מה עושה retro?” asks for a description. The retrospective gives findings and checks without editing files or searching unrelated conversations.

<details>
<summary><h2>Technical reference for AI agents ONLY</h2></summary>

### First use on a PC

1. Install Codex and Claude Code normally.
2. Clone this repository somewhere stable, for example `C:\AgentKit`.
3. In PowerShell 7 or later, run:

   ```powershell
   .\scripts\install.ps1
   ```

   This creates links in each agent's personal skill folder. The skills remain in this Git repository, so pulling updates changes what both tools use.
4. Add MCP servers through their normal login flow. The config template helps you keep names and non-secret settings consistent.

### Updating

Run `git pull` inside this folder to update linked skills. Rerun `scripts/install.ps1` when approved skills or global rules change; rules are copied into each agent's instruction file.

Run `scripts/install.ps1 -StatusOnly` to check installed links, copies, missing skills, and rule differences without changing anything. The installer preserves existing skill folders. If a copy differs or a link points elsewhere, compare and back it up before explicitly replacing it. Pulling or rerunning the installer does not refresh an existing copy.

Keep the checkout in a stable folder. Moving or deleting it breaks installed links.

### Optional integrations

- For Gemini and existing T3 Antigravity profiles run `./scripts/install.ps1 -Target Gemini` explicitly. It updates managed files in copies, preserves unrelated files and refreshes the personal rules mirror. Review any local edits first. Use `./scripts/status.ps1 -Target Gemini` to compare the primary Gemini installation. The standard install targets Codex and Claude. Status includes Gemini when it exists.
- Optional local packages are maintained outside the kit. Preview targeted edits with `python scripts/update_personal_skills.py` (Python 3.10+). Check the installed versions and back up customizations. Use `--apply` to update recognized instructions with a backup, then sync Gemini. The updater does not install tools or change sandbox settings. Ruflo examples reference 3.10.13. Check Bash and each helper before use.
- Codex recovery hooks are separate from skill installation. See [hook setup, trust and verification](skills/approved/handoff/references/codex-compaction.md). Existing installations must reference the local Python executable and this checkout's `scripts/handoff_codex_hook.py`.

### Checking changes

Use Python 3.10+ with PyYAML for `python -B tests/validate_skills.py`. Run `python -B -m unittest discover -s tests` for recovery and compatibility tests and `./tests/gemini.ps1` for isolated sync tests. Check [Hebrew routing prompts](tests/routing-he.txt) in fresh sessions. A static check cannot prove which workflow a model will select.

Run `tests/install.ps1` in PowerShell 7 to exercise installation and status checks in isolated temporary profiles. The fixtures remain in the printed temporary folder for inspection. Use [the workflow prompts](tests/workflow-prompts.md) for manual routing and permission checks in each agent.

### Skill approval

Only folders under `skills/approved/` are installed. Drafts stay under `skills/experimental/` until you review them.

The workflows were selected and adapted from ideas in [Matt Pocock's skills](https://github.com/mattpocock/skills) and the [Cursor pstack plugin](https://github.com/cursor/plugins/tree/main/pstack/skills). See [third-party notices](THIRD_PARTY_NOTICES.md) for attribution and licenses.

</details>

## Patch notes

### 2026-09-19

- Added `ui-design-discovery` for new interfaces and redesigns, with image alternatives and an optional lightweight mock-data artifact.
- Updated the global rules for Codex and Claude Code: agents now check for and recommend a useful skill, including manual skills, when starting a project, when a need arises during the conversation, or when moving to the next stage, without waiting for you to ask. For example, they can suggest `grill-me` to clarify a rough idea or `to-spec` to turn an agreed plan into a specification. A suggestion does not start the skill: the agent waits for your approval unless you have already requested that workflow, and skips recommendations that add no value.
- Added a shared rule requiring dated `Patch notes` before GitHub updates, with each change described separately here.

### 2026-09-30

- Clarified that one workflow recommendation can use multiple supporting skills within the authorized scope.
- Refined prose editing to scale planning to the change, preserve technical meaning and reproducibility details, and adapt voice and Word layout to the document. Removed a blanket project-book planning approval gate.
- Added proposed checks for skill composition, scoped editing, terminology, and caption placement.
- Added a shared preference for grouped popup questions with concise choices and free-text input when supported.
- Added `academic-presentations` for editable academic decks, with grouped discovery questions, duration-based pacing, and designed samples before full production.
- Expanded clear-human-editor with reader context, supported authorial voice, reasoning development, and sequential reading checks. Added illustrative Hebrew examples and proposed behavioral checks while preserving edit scope and factual safeguards. Refined concrete wording, vague evaluations, precise measure definitions, paragraph density, and author-approved voice samples. Recorded the author's Hebrew motivation and controller-comparison voice samples, including practical tradeoffs, progressive reasoning, and evidence limits. Refined technical labels and refreshes of the editorial plan before whole-document rewrites.

### 2026-10-02

- Recreated cv-editor after its original source was found missing, and restored local Codex and Claude skill links. Added CV-specific evidence checks, credential distinctions, confidential project naming, and saved-artifact verification.
- Expanded cv-editor with a reusable career evidence record, job requirement mapping, scale discovery, and final readability, link, and PDF text checks. Kept the chosen template and excluded heuristic ATS scores and mandatory quantification.

### 2026-10-03

Published the updated academic presentation, human editing, and CV workflows, including reusable career evidence and final artifact checks. Updated shared skill composition and popup-question guidance for Codex and Claude.

### 2026-10-20

Added a Vercel-based find-skills workflow and connected it to choose-workflow for explicit external searches and concrete gaps in installed capabilities. Candidates are reviewed before recommendation, and installation preserves the selected scope and shared Agent Kit links.

### 2026-10-22

Validated external skill discovery with independent routing and candidate-inspection checks, plus isolated installation tests for Codex and Claude. Recorded the results, standalone CLI model/authentication limitations, and remaining conversation checks in tests/find-skills-results.md.

### 2026-10-31

Added an adapted sales-presentations skill for buyer-focused decks, demos, and adoption pitches, with upstream provenance retained. Connected it to academic-presentations for editable slides, Hebrew reading-order checks, and inspection of the saved slide renders.


### 2026-11-01

Added Diagram Design with its upstream license, pinned source revision, and slide/Hebrew integration. Added visual composition and critique guidance shared by academic and sales presentations, and incorporated scoped interface review and polish guidance into frontend-skill. Kept existing presentation authoring tools, editability requirements, and preview boundaries.


### 2026-11-03

Added Anatomy for detailed isometric technical illustrations and interactive explainers, with its MIT license, pinned upstream revision, and scoped slide/publication integration. Verified the example build and local browser capture before linking the skill into Codex and Claude.


### 2026-11-03

Made natural-language presentation requests automatically select the updated narrative and visual workflows, with Diagram Design and Anatomy used only when the content benefits. Preserved output-format choices, existing preview boundaries, and read-only behavior for skill questions.


### 2026-11-03

Updated handoff to maintain concise project-local recovery checkpoints automatically at meaningful milestones without stopping ongoing work. Added per-conversation isolation, recovery verification, quiet continuation, and honest write-failure handling; explicit transfers remain user-requested.


### 2026-11-03

Added optional Codex pre-compaction recovery hooks that save bounded session-specific state and restore continuity after compaction or resume. Added local event tests and documented hook trust, recovery limits, and non-blocking write failures.

### 2026-12-16

- Added a read-only session retrospective and aligned the catalog with all 32 approved skills.
- Updated routing, glossary support, review coverage, test doubles and source checks.
- Added Gemini sync checks, optional personal skill fixes and Hebrew routing tests.

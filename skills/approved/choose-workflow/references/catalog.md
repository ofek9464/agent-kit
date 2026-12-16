# Framework skill list

This is the maintained list of approved Agent Kit skills. On-request skills start when the user requests the action in natural language or by name. A mention alone is insufficient. Supporting skills can be called directly or combined with a primary skill within authorized work. The one-recommendation limit does not limit the number of applicable skills used. Check actual availability before making a recommendation.

| Skill | When it helps | Starts |
| --- | --- | --- |
| [unslop](../../unslop/SKILL.md) | Make user-facing prose clear and natural | Global writing rule |
| [clear-human-editor](../../clear-human-editor/SKILL.md) | Edit prose for its reader and authorial voice, organize long documents, and visually verify formatted files | Prose editing and document revision requests |
| [cv-editor](../../cv-editor/SKILL.md) | Draft, revise, or tailor CVs using verified career evidence and the chosen format | CV and resume requests |
| [diagram-design](../../diagram-design/SKILL.md) | Create or restyle explanatory diagrams and slide figures | Diagram requests; supporting figure work within presentations |
| [anatomy](../../anatomy/SKILL.md) | Illustrate a mechanism or explain a physical system | Technical illustration requests and relevant slide figures |
| [firecrawl-website-design-clone](../../firecrawl-website-design-clone/SKILL.md) | Extract visual references or branding from a site | Requested extraction, with runtime and fallback checks |
| [frontend-skill](../../frontend-skill/SKILL.md) | Design interfaces and review or polish their actual user flows | Visually led UI work or explicit critique/audit/polish requests |
| [academic-presentations](../../academic-presentations/SKILL.md) | Plan and create editable coursework and project-defense decks with timing and designed samples | Academic presentation requests or an accepted recommendation |
| [sales-presentations](../../sales-presentations/SKILL.md) | Build buyer-focused sales decks, demos, proposals, and adoption pitches with visual evidence and shared Hebrew/render checks | Sales or adoption presentation requests; uses academic-presentations for shared authoring and verification checks |
| [choose-workflow](../../choose-workflow/SKILL.md) | Choose a next skill or list the toolbox | Project starts, emerging workflow needs, phase transitions, or workflow questions |
| [find-skills](../../find-skills/SKILL.md) | Find and review external skills after checking the installed toolbox | Explicit external discovery requests or a concrete capability gap routed by choose-workflow; installation needs authorization |
| [learn-project](../../learn-project/SKILL.md) | Build or refresh context before substantial project work | Missing or stale context |
| [diagnosing-bugs](../../diagnosing-bugs/SKILL.md) | Reproduce a failure and trace its cause | Bug reports or diagnosis requests |
| [writing-for-agents](../../writing-for-agents/SKILL.md) | Create or revise instructions and skills | Agent-facing writing |
| [grill-me](../../grill-me/SKILL.md) | Settle an idea without writing project files | On request; uses [grilling](../../grilling/SKILL.md) |
| [grill-with-docs](../../grill-with-docs/SKILL.md) | Settle a project design and record agreed decisions | On request; uses [grilling](../../grilling/SKILL.md), [domain-modeling](../../domain-modeling/SKILL.md) |
| [ui-design-discovery](../../ui-design-discovery/SKILL.md) | Agree a new or existing UI direction through questions, image alternatives, and an optional mock-data artifact | UI discovery requests or an accepted recommendation |
| [to-spec](../../to-spec/SKILL.md) | Turn settled requirements into an implementation specification | On request |
| [to-tasks](../../to-tasks/SKILL.md) | Break agreed requirements into tasks with dependencies and checks | Task breakdown requests |
| [prototype](../../prototype/SKILL.md) | Answer one design question with a disposable demo | On request |
| [implement](../../implement/SKILL.md) | Build, check, and review an approved request | On request; uses [tdd](../../tdd/SKILL.md) when useful, then [code-review](../../code-review/SKILL.md) |
| [handoff](../../handoff/SKILL.md) | Maintain recovery state and prepare another session or person to continue | Automatic milestone checkpoints during authorized multi-stage work; explicit transfer when requested |
| [course-teacher](../../course-teacher/SKILL.md) | Teach across sessions with a learning record | On request |
| [codebase-teacher](../../codebase-teacher/SKILL.md) | Teach how project code works at the user's pace | On request; uses [how](../../how/SKILL.md) |
| [small-chunks](../../small-chunks/SKILL.md) | Work one user-paced step at a time | On request; stays active until the user exits |
| [domain-modeling](../../domain-modeling/SKILL.md) | Clarify project terms and record settled design choices | Supporting; vague terms or documentation work |
| [grilling](../../grilling/SKILL.md) | Work through dependent decisions in question rounds | Supporting; interview requests |
| [how](../../how/SKILL.md) | Trace a code or data flow with file evidence | Supporting; explanation requests |
| [why](../../why/SKILL.md) | Explain past design choices using history and evidence | Supporting; questions about decisions |
| [tdd](../../tdd/SKILL.md) | Develop behavior through a meaningful failing test | Supporting; TDD requests or suitable regression tests |
| [retro](../../retro/SKILL.md) | Audit session evidence, permissions, efficiency and outcomes without edits | On request |
| [code-review](../../code-review/SKILL.md) | Check a diff against the request and project standards | Supporting; review requests |

External capabilities vary by host. Check availability first. Use `course-creator` for designing a course and `course-teacher` for an ongoing lesson. Prefer `create-2color-3d-models` for two-color printing and `create-3d-model` for general Blender assets. Use `how` for source flow. Packaged artifacts require different tools.

For skills outside this list, use the current session's project and plugin skill descriptions. Missing from the session list does not prove uninstalled; inspect an installed entrypoint when necessary. Treat unavailable skills as setup options, not runnable recommendations.

Keep this table aligned with `skills/approved/` when skills are added, renamed, removed, or change invocation mode. Experimental drafts are not installed.

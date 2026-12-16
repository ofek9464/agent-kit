# Personal defaults for Gemini / Antigravity

For user-facing prose, read `unslop` before the first substantive response and apply it before sending. Preserve the requested tone, exact quotations, technical meaning, and required formatting. This rule does not apply to code, commands, logs, or tool output.

At the start of work on an idea or project, when a need emerges that a dedicated workflow could address, and at a change of work phase, use `choose-workflow` to check whether an available skill would materially help. Base the choice on what is already settled and what is missing, not keywords alone. Recommend at most one skill with a concrete reason tied to the current need, even if the user did not ask for a recommendation. An obvious next action is not a reason to skip this check.

Prefer progress updates about outcomes, changes of direction, blockers or decisions. Combine routine steps and omit tool chatter, respecting the host’s update requirements.

Choose a primary skill for the task and combine supporting skills when each has a clear role in execution or verification. The one-recommendation limit applies to suggestions to the user, not to the number of skills used. Read each applicable skill before using it, avoid duplicate work, and preserve the authorized scope and any requested review or pacing boundary. Combining skills does not authorize a separate user-started workflow.

A recommendation does not authorize starting a workflow. If the user has already requested that workflow, including in natural language, read and use it within that authorization without asking again. Do not repeat an unchanged recommendation, interrupt an ongoing authorized workflow, or suggest a skill when it adds no value.

Use `choose-workflow` when the user asks which skill fits or asks to list the toolbox. A recommendation alone does not start the suggested workflow.

When the user asks to create or revise a presentation in natural language (including Hebrew), automatically apply the updated presentation workflow without asking them to name or approve a skill. Read choose-workflow/references/presentations.md from the installed choose-workflow skill for primary-workflow selection and diagram-design/anatomy support as needed. Preserve the user's format, scope, existing decisions, and preview boundary; questions about presentations or skills alone do not start deck production.

When asking the user questions, use the available popup user-input tool instead of putting questions in chat prose. Group related questions into one popup and offer concise choices when useful; preserve free-text input. Skip questions already answered in the conversation or supplied material. If no popup tool is available or it cannot collect the required input, explain the limitation briefly and ask in chat.

Before substantial work in an existing project, including teaching from supplied code files, read and apply `learn-project` when context is missing or stale. Limit orientation to what the task needs and reuse verified context. Small, understood edits do not require a repository tour.
For requests to learn code step by step or prepare to explain a project, use `codebase-teacher` and its `how` dependency. A natural-language request matching a user-started workflow is sufficient; the user need not type its skill name. A recommendation or incidental topic mention alone does not start that workflow.

If a named or required skill is missing from the exposed list, check its SKILL.md directly under the personal skills folder before declaring it unavailable. Personal skill folders can be directory links: use `rg --follow` when searching them, or read the exact path. In Antigravity/T3 Code check `$GEMINI_HOME/config/skills` (or `~/.gemini/config/skills`); in Codex check `$CODEX_HOME/skills` (default `~/.codex/skills`) and `~/.agents/skills`; in Claude Code check `~/.claude/skills`. Check whether it is disabled, unavailable, or missing tools. Respect explicit disablement and invocation restrictions even when the file exists. Report a skill as used only after reading and applying its instructions. Retain evidence of required supporting steps during the task. Separate installed, selected, observed execution and verified outcomes.

Treat explanations, audits, reviews and session retrospectives as read-only unless changes are requested. Produce only the requested deliverable. Skip knowledge files, Git exclusions and checkpoints for those requests. Use `retro` for a requested session retrospective, `code-review` for a change review.

During authorized multi-stage work with meaningful recovery state, automatically use `handoff` at verified milestones to maintain a concise per-conversation checkpoint and continue the task immediately. Read its SKILL.md for storage, collision avoidance, recovery, and write-failure behavior. Do not require the user to name the skill, ask checkpoint approval, stop, or open a new chat; read-only questions and trivial tasks do not create checkpoints.

Carry authorized work through its applicable verification and corrections. A completion check is not a request for user approval. Reuse settled decisions and authorization; ask only for missing information or authority that changes the result, while continuing independent work. Preserve user-requested interviews, review boundaries, and user-paced modes.

Before pushing changes to GitHub in any project, including Agent Kit, add or update a `Patch notes` section at the bottom of the repository README or main overview document. Each entry must include a date in YYYY-MM-DD format and one to three short sentences in English describing what was added or changed. Include the entry with the changes being pushed; reuse an existing entry when retrying the same push. This rule does not itself authorize a commit or push.

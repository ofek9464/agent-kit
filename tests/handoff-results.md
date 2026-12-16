# Handoff milestone checkpoint verification

Date: 2026-11-03

## Executed checks

- Skill Creator format validation passed for the revised handoff entrypoint.
- The current Codex desktop agent read the revised workflow, saved and read back a real project-local milestone checkpoint, then continued applying the requested update without a handoff-only final response or a checkpoint approval question. This is one in-session smoke check, not an independent comparison or proof of reliable activation in every future task.
- Installed source, links, UI metadata, implicit-invocation policy, router/catalog, and managed personal rules are checked after application for both Codex and Claude. The checks cover installation and consistency; they do not substitute for model behavior.

## Native CLI execution limitations

Both installed command-line hosts were invoked using the existing account/configuration. No model override, new credentials, account changes, or external hook was installed.

- Codex CLI 0.144.0: model execution failed because the configured `gpt-6.1-sol` model was not supported with the signed-in ChatGPT account. This prevented both baseline and updated-skill behavioral execution in that CLI.
- Claude Code 2.1.211: model execution failed with `Failed to authenticate: OAuth session expired and could not be refreshed`. It used zero model tokens and did not reach the skill. This prevented both baseline and updated-skill behavioral execution in that CLI.

Do not report either CLI as a passing behavioral test. After resolving their existing environment issues, run the scenarios in [handoff prompts](handoff-prompts.md) through each host and inspect actual files and tool traces.

## Instruction review

Reviewed the matching milestone scenario, a nearby read-only nonmatch, explicit transfer, recovery from a stale note, parallel conversations, and write failure. The instructions now distinguish automatic checkpointing from explicit transfer, isolate note paths by conversation, preserve the last good note on failed updates, keep verification evidence honest, and continue authorized work after saving.

The scenarios are proposed live-host checks, not executed Codex/Claude conversation tests. In particular, concurrent-agent behavior, enforced write denial, crash recovery, and spontaneous milestone selection have not been independently executed in both hosts.

## Automation boundary

This is model-followed checkpoint guidance triggered by task milestones. It is not a lifecycle hook, a timer, a context-percentage monitor, or a guaranteed save on every crash. Automatic context compaction and explicit creation of a new chat remain separate host/user operations.

A later user-authorized Codex lifecycle adapter adds PreCompact saving and SessionStart recovery. See [hook verification](handoff-hooks-results.md) for installation, direct event tests, and the runtime trust gate; the milestone-only boundary above describes the earlier stage.

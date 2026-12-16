# Live compaction verification and native automatic compaction

Date: 2026-11-08

## Configuration

Updated the user-level Codex configuration, preserving every existing parsed value including hooks and trust:

```toml
model_auto_compact_token_limit = 350000
model_post_turn_compact_threshold_percent = 75
```

The first setting triggers native history compaction during a long run. The second triggers native compaction after a final response at 75% of the usable model window. Defaults for the model's actual window were preserved. The exact byte backup is `config-before.toml` beside this report; no model, authentication, or trust changes were made. There is no project config override in this workspace.

Official schema/reference: https://learn.chatgpt.com/docs/config-file/config-reference (both keys are supported). Configuration file persistence is verified; adoption by the already-running desktop turn has not been observed. Loaded sessions may need to reload configuration; do not promise that editing a file mutates an in-flight session.

## Real lifecycle check

The desktop `/compact` command refused execution with the visible message `Compact is disabled while a chat is in progress`. Its draft was cleared by the app; no normal prompt was sent, no active task was stopped, and no chat was created.

Used installed Codex CLI 0.166.0 with the unchanged configured model `gpt-6.1-sol`, existing authenticated account, and existing approved hook definitions. Ran an ephemeral test in a dedicated workspace, without a persisted chat. Its per-invocation compaction threshold was lowered to 1,000 tokens only for testing; it did not change the saved 350,000-token limit. Allowed one harmless local print command to cross the threshold between model requests. No trust bypass, new credentials, external MCP calls, or file edits by the test model were requested.

Observed a real `PreCompact` event with trigger `auto`, which wrote a fresh session-specific recovery snapshot. After native compaction, the model returned the exact `captured_at` and `session_id` supplied only in the SessionStart recovery developer message. The verifier matched those values against the file. This tests both automatic lifecycle invocation and restored model-visible context, rather than calling the hook script with a fabricated payload.

- Captured: `2026-11-08T19:25:46.572221+00:00`
- Trigger: `auto`
- Native exit code: `0`
- Restored timestamp/session match: passed
- Evidence: `native-result.json`, `native-events.jsonl`, `native-test-reply.txt`, and the ignored snapshot in `native-test-workspace/.agent-handoffs/`.

The initial no-tool control did not cross the threshold between model steps. A subsequent one-print test verified automatic saving; the final test added exact timestamp/session recovery verification. The hook script itself was unchanged.

## Scope and limits

The ephemeral test has no persisted transcript, so the hook honestly recorded `transcript unavailable; no recent events recovered`. This test verifies real event/save/restore wiring; it does not test complete conversation fidelity. Previous installed-script tests cover transcript parsing and exact curated-note selection. No claim is made of a fresh desktop compaction event in the current busy chat, nor of an observed 75% turn-end threshold in that loaded desktop session. Routine future operation uses native compaction and approved hooks, without a timer or periodic UI automation.

Unrelated existing configuration/MCP warnings were left unchanged. No commit or push was requested or performed.

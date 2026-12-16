# Codex compaction recovery hooks

Read when installing or diagnosing the optional Codex lifecycle integration, or explaining what is preserved across compaction. Ordinary checkpoint writes do not install or change hooks.

## Installed behavior

`scripts/handoff_codex_hook.py` at the Agent Kit root is a dependency-free Python command hook. It makes no network/model calls and does not open a new chat or change the compaction threshold.

- **PreCompact, manual or auto:** synchronously save and read back `<project>/.agent-handoffs/codex-<session_id>/recovery.json` before allowing normal compaction to continue. Include the exact-session curated `state.md` when uniquely identified, bounded recent user/assistant messages and tool evidence, timestamps, and the original transcript path. This is a recovery snapshot, not a newly reasoned summary.
- **SessionStart, compact or resume:** load only that session's saved snapshot and give the model a bounded recovery notice, excerpts, and file references. The model uses these alongside the host's own compaction summary and verifies current task state. Other sessions' checkpoints are never substituted.

Use `Conversation ID: <actual session ID>` in curated notes so the hook can identify them. For Codex, `CODEX_THREAD_ID` or `CODEX_SESSION_ID` can provide that actual identity when exposed. Prefer the corresponding `codex-<session_id>/state.md` directory for new notes; preserve existing correctly identified notes.

The transcript parser recognizes common Codex JSONL message, tool-call, and tool-result records. It scans a bounded recent tail and marks unavailable or unsupported content honestly. It is not a complete archive and cannot guarantee compatibility with every future transcript format.

## Fidelity and limits

The curated note preserves decisions, verified work, failures, constraints, and the next action. The automatic snapshot adds recent evidence and pointers; it does not infer every earlier decision. If a detail appears in neither the host compaction summary nor saved state, inspect the original files/transcript or ask instead of claiming to remember it.

Known credential patterns are redacted from excerpts, but this is not a comprehensive secret detector. Keep recovery files local and ignored by Git. The script never copies the full transcript, changes repository-wide Git settings, sends data externally, or reads credentials intentionally.

Writes use a sibling temporary file and atomic replacement. A failed save preserves the previous snapshot, emits a visible limitation, and lets the task continue. Disk/permission failures, hook timeouts, unsupported runtimes, or untrusted hooks can still prevent a save; do not promise guaranteed crash-proof recovery.

## Activation and review

The user-scope hook handlers are merged into the existing Codex hook configuration without replacing unrelated handlers or trust state. They use absolute local Python/script paths, a short synchronous timeout, and a bounded `additionalContextLimit` for restoration.

Codex requires review/trust of new or changed non-managed hooks. Use its hook review UI; never edit trust hashes, bypass hook trust, or mark a new hook active merely because a configuration file exists. Current-chat activation and a real lifecycle event must be verified separately from direct script tests. See the official [hook lifecycle and trust documentation](https://learn.chatgpt.com/docs/hooks).

This adapter is for Codex. The shared milestone checkpoint workflow remains available in Claude; installing this adapter does not install Claude hooks.

# Codex compaction recovery verification

Date: 2026-11-03

- Installed `scripts/handoff_codex_hook.py` and two synchronous user-config command handlers. Existing configuration, SessionStart handler, and trust state were preserved. Original modified files are backed up in this build's `backups` folder.
- All 13 isolated event tests pass against the installed script: both compaction triggers, unrelated event, session isolation, exact curated-note matching, ambiguous-note rejection, malformed/large/missing transcript data, bounded restore, corrupt snapshots, credential-pattern redaction, recent user goal retention, and failed atomic replacement preserving the last good snapshot.
- A subprocess simulation with this conversation's actual transcript saved a snapshot with the matching curated note and eight recent records. SessionStart compact returned 5,950 characters of continuity context. The bounded transcript-tail warning was preserved. Private excerpts are not copied into this report. See `verification.json` for metadata.
- The initial simulation assertion compared a literal Windows path with JSON-escaped text; it was corrected to compare the parsed JSON field and the check passed. The adapter itself did not change.
- Direct event simulation is not a real host compaction event. No compaction was forced and no chat was created.
- Codex desktop Settings > Hooks detected three user-config handlers, of which exactly the two new recovery handlers need review. Their UI labels are `Saving recovery checkpoint` and `Loading recovery checkpoint`. Existing SessionStart remains enabled. New hooks remain untrusted pending action-time user approval because the UI states they execute outside the sandbox.
- Both Codex and Claude installed handoff entrypoints pass Skill Creator format validation. The adapter is only installed in Codex. Claude keeps the earlier milestone checkpoint workflow; its native CLI behavioral checks remain limited by the previously observed expired OAuth session.
- Recovery snapshots are confirmed ignored by project Git rules. No commit or push was made.

Known limits: excerpt-based recovery is incomplete; transcript formats may change; local disk, permissions, timeout, or missing trust can prevent saving. Automatic checkpointing does not promise perfect memory or crash-proof recovery.

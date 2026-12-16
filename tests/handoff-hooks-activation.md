# Runtime activation

Date: 2026-11-03

The user explicitly approved Trust for both recovery hooks in the action-time popup. Selected only `Saving recovery checkpoint` and `Loading recovery checkpoint` in the desktop Review hooks dialog and clicked Allow selected.

Verified in Settings > Hooks > User config: both recovery toggles are blue/on, neither requires Trust, and the existing SessionStart hook remains enabled. The overview lists three user-config hooks with no pending-review warning. Read-only TOML inspection confirms Codex persisted trust records for both new handlers. Trust state was changed only by the supported UI.

The hooks are trusted and enabled. The previous 13 script tests and actual-transcript event simulation passed. A subsequent real host PreCompact/SessionStart event has not yet been observed; no compaction was forced and no new chat was created. This note supersedes the pending-trust status in the earlier installation report.

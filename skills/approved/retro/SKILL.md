---
name: retro
description: "Review an agent session for workflow problems, permission errors, unnecessary work and unverified completion claims and propose evidence-backed improvements. Start only on a request for a retrospective, including תתחקר את השיחה. Use code-review for a code diff."
---

# Session retrospective

Keep this review read-only. Use the current conversation by default, or just the specific session or notes the user selects. Do not enumerate log directories, search unrelated history, or create recovery notes. If a selected record is unavailable, report that gap and work with the evidence supplied. Omit secrets, personal details, private excerpts, and session identifiers.

## Inspect the requested work

Identify the goal, scope, allowed actions and stopping point at each change of direction. Evaluate only applicable dimensions below. Reuse existing evidence. Inspect a relevant rule or test only when it changes a finding. Use writing-for-agents when proposing a change to instructions.

- Efficiency: count avoidable repeated reads, redundant questions and rework only where visible. Exclude legitimate retries, new evidence and required checks. Never infer time, cost or token savings without measurements.
- Authority: compare actions with the user's request and active host requirements. Separate redundant requests for the same permission from necessary sandbox, account and review boundaries.
- Skills: compare required and conditional helpers with evidence. Distinguish installed, selected, observed execution (read plus an applicable action), and verified outcome. State what remains unknown. A plan, mention, file read alone or missing trace does not establish whether the workflow ran.
- Results: compare each material completion claim with the actual output, test scope and failures. Distinguish a simulated check from a live host result and a proposed test from one that passed.

## Report and compare

Order findings by user impact. Label each as a confirmed defect (תקלה מוכחת), risk (סיכון) or improvement (הצעת שיפור). Include concise evidence, impact, the earliest supported cause or an explicitly marked hypothesis, the smallest correction and a verification step. Skip empty categories. If nothing actionable is supported, say so.

Prefer deterministic checks for mechanical problems. For routing include a matching request and a nearby nonmatch. When the user supplies a prior assessment or the current conversation contains a comparable baseline, compare the same cases and denominators, state what improved, regressed or remains unmeasured, and note relevant host differences. Otherwise give a compact baseline for a future comparison when useful. Never create history files or search other sessions.

Stop at the report. A separate request is needed for edits or publication. A question about retro only calls for an explanation.

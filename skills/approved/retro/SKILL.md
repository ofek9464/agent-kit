---
name: retro
description: "Review an agent session for recurring workflow problems and propose evidence-backed improvements. Start only on a request for a retrospective, including תתחקר את השיחה. Use code-review for a code diff."
---

# Session retrospective

Keep this review read-only. Use the current conversation by default, or just the specific session or notes the user selects. Do not enumerate log directories, search unrelated history, or create recovery notes. If a selected record is unavailable, report that gap and work with the evidence supplied. Omit secrets, personal details, private excerpts, and session identifiers.

1. Identify the intended result, authorized actions, and stopping point. Compare them with observed skill loads, questions, tool results, changes, and checks. Separate an observed failure from an inferred cause.
2. Look for the earliest decision that explains repeated work, a missed check, an unnecessary approval, a wrong skill, or a scope change. Inspect only the relevant routing rule, reference, or existing test. Use writing-for-agents when assessing proposed instruction changes.
3. Prefer a deterministic check for a mechanical mistake. For a routing error, give a matching prompt and a nearby nonmatch. For a judgement call, identify the smallest change to the rule that owns the decision. Reuse existing checks and skip advice without evidence.
4. Report findings in order of impact. For each, give evidence, user impact, a scoped correction, and a verification step. State any limits or that no actionable issue was found.

Stop at the report. Editing skills, changing settings, or publishing findings requires a separate request. For a question about this skill, describe it without starting a review.

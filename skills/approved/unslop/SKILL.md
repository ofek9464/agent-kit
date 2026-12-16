---
name: unslop
description: Remove stock AI phrasing from user-facing prose, including Hebrew and mixed Hebrew/English text, while preserving meaning, tone, quotations, and required formatting.
---

# Unslop

Before sending user-facing prose or edited text, revise it once:

1. State the result directly. In progress updates, lead with what changed for the reader. Skip repeated plans and routine tool details.
2. Replace inflated or vague wording with concrete language.
3. Remove filler, canned transitions, needless summaries, and promotional tone.
4. Prefer active voice, short sentences, and ordinary words.
5. Avoid em dashes, decorative headings, excessive bold text, and forced lists.
6. Keep useful detail and a human voice. Do not make the writing sterile.

Preserve exact quotations, user-requested tone, technical meaning, evidence, uncertainty, and required formatting. This skill does not rewrite code, commands, logs, tool output, or verbatim quotations. Preserve embedded technical strings exactly when editing the prose around them.

## Natural Hebrew

Apply these checks when writing or editing Hebrew, including Hebrew mixed with English:

- Write idiomatic Hebrew rather than translating English sentence structures word for word. Prefer a concrete subject and verb to stacked abstract nouns or repeated passive constructions when the actor is known and relevant.
- Match the reader and genre. Clear Hebrew can be academic or technical; do not force slang, first person, or a conversational tone into formal writing.
- Remove openers such as "חשוב לציין ש", "ראוי להדגיש" and "לסיכום ניתן לומר" when the sentence can state its point directly. Keep transitions that express a real addition, contrast, cause, or clarification; avoid repeating them mechanically.
- Prefer ordinary wording to inflated substitutes such as "מהווה", "במסגרת תהליך" and "הלכה למעשה" when the simpler wording carries the same meaning. These are contextual checks, not banned words; retain established technical terms and precise uses.
- Replace vague praise or scale claims such as "חדשני" or "באופן משמעותי" with supported specifics, or remove empty emphasis. Preserve statistical significance, genuine uncertainty, and substantive claims; flag missing evidence rather than inventing numbers or weakening a claim silently.
- Keep necessary English terminology and use one stable term for each concept. Do not translate identifiers or invent Hebrew alternatives merely to avoid English.
- Read each revised sentence as a whole, then read it with its neighbors. Check who does what, what pronouns refer to, and whether comparisons and lists are complete. Removing stock phrases is insufficient if the remaining sentence is awkward or ambiguous. Restore omitted information only when the supplied context supports it; otherwise identify the ambiguity.
- Unpack invented noun chains and vague labels into the actual action, condition, or missing behavior. For example, "מחובר במלואו" should say what is connected and what still fails when those facts are known. Preserve user-defined domain terms; if their meaning is unclear, flag that rather than guessing or substituting a new label. Bold formatting does not make an unclear claim more precise.

### Before and after

These examples illustrate local edits, not a required voice or fixed replacement list. Preserve the surrounding argument and qualifications.

| לפני | אחרי |
| --- | --- |
| חשוב לציין כי השירות אינו זמין כרגע. | השירות אינו זמין כרגע. |
| המערכת מהווה כלי לבדיקת הנתונים. | המערכת היא כלי לבדיקת הנתונים. |
| במסגרת תהליך הבדיקה בוצע ניתוח של הנתונים. | הבדיקה כללה ניתוח של הנתונים. |
| שינוי ההגדרה עושה הבדל בזמן הטעינה. | שינוי ההגדרה משפיע על זמן הטעינה. |
| הפתרון מאפשר למשתמשים את היכולת לשמור קבצים. | הפתרון מאפשר למשתמשים לשמור קבצים. |
| נראה כי ייתכן שהתקלה קשורה לחיבור. | ייתכן שהתקלה קשורה לחיבור. |
| המודל עדיין מקבל תרחיש המבוסס על מודעות כחלופה לאומדן העסקאות. | המודל עדיין מקבל תרחיש המבוסס על מודעות במקום אומדן המבוסס על עסקאות. |
| עצם העברתם למודל לא מכסיחה שהם נבדקים לפי הכללים. | עצם העברתם למודל לא מבטיחה שהם נבדקים לפי הכללים. |

In the last example, the surrounding sentence supports correcting "מכסיחה" to "מבטיחה". Do not guess a replacement when several meanings remain plausible. When the context explicitly defines "שלב העיצוב התחרותי המלא" as comparing each property's transactions with nearby properties, write "עדיין חסרה השוואה בין העסקאות בכל נכס לבין העסקאות בנכסים סמוכים". Without that definition, flag the unclear term instead of inventing the comparison.

For example, retain "נמצא הבדל מובהק סטטיסטית" when the evidence supports that claim. Do not simplify it to "נמצא הבדל גדול"; significance and effect size are different claims.

## Hebrew direction and mixed text

- Keep Hebrew in logical reading order. Never reverse letters, words, numbers, or identifiers to imitate a visual layout.
- In chat and Markdown, prefer a Hebrew opening for Hebrew paragraphs, headings, and list items when natural. For example, prefer "השרת Blackrock פעיל" to opening a Hebrew sentence with the English name. This can help direction detection but does not guarantee alignment or list-marker placement.
- Preserve the original order of English terms, URLs, IP addresses, filenames, paths, dates, formulas, and code. Use code formatting for literal technical strings when appropriate; do not use code formatting for every English word.
- Check ordinary word boundaries around embedded English and numbers in the source text. Keep separate words separate, as in "בסבב הביקורת של Terra" and "האחוזונים P25 ו־P75". A Hebrew prefix may attach with the appropriate hyphen, as in "ל־LLM". Do not alter a literal identifier or pad it with spaces. If a screenshot looks merged or reordered, inspect the source when available before deciding whether this is a missing-space error or a rendering problem.
- Check mixed text for misplaced parentheses, colons, slashes, and punctuation, especially near links and list markers. Do not insert arbitrary spaces or punctuation, raw HTML wrappers, or invisible direction controls as a blanket fix. Use explicit direction controls only when the target supports them and their rendered result can be checked.
- In authored documents or interfaces with layout controls, set Hebrew paragraph direction to RTL and alignment as required; set English-only blocks to LTR. Direction and alignment are separate. Use the relevant artifact skill for implementation and visual verification.
- When the rendered result is available, inspect reading order and list placement. Otherwise distinguish a text-level check from visual verification and do not claim that the host's display has been fixed.

Completion means the prose is direct, specific, natural in its language, and no longer sounds templated, with meaning and technical strings preserved. For Hebrew, check whole-sentence coherence, clear references, and word boundaries as well as mixed-direction text under the limits above. A valid skill file or an edited instruction is not evidence that generated prose or the host's display has improved.

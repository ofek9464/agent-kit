# Ofek’s Hebrew report voice

Distilled on 2026-10-04 from repeated feedback and explicit revisions in a completed engineering project report. Apply to this owner's academic and course-project prose. Adapt to the actual authors and assignment. This is a writing profile, not a source of facts about another project, a required chapter template, or a mandate to lengthen a report.

## What the writing should accomplish

Write as a student who understands the work and explains it to an examiner who has not followed the project. Use ordinary, technically precise Hebrew. Let the reader follow what was attempted, why the consequential choices were made, what the evidence shows, and what was learned. When the source supplies no rationale or result, do not manufacture one to complete that sequence.

Prefer connected explanation over a pile of polished statements. Use “בחרנו”, “בדקנו”, “מצאנו” when the team really performed the action and first-person plural fits the assignment. Do not start every paragraph with these words. Correct spelling and overloaded sentences; typos, slang, and artificial informality are not part of the preferred voice. Keep established technical terms and explain unfamiliar ones through their function or consequence.

## Decisions that matter more than word polish

- **Give details a purpose.** Before retaining a secondary experiment, parameter, screenshot, or table, identify what it helps the reader understand. Keep required detail even when it is not narratively interesting; otherwise explain its contribution, move genuinely useful supporting material, or omit it within the authorized scope. An appendix is not a dumping ground.
- **Explain the comparison.** Identify what is compared, under which conditions, and why that answers the project question. “The baseline”, “this variant”, and “the other measures” need unambiguous referents. Do not switch comparison groups silently or select a flattering baseline just to enlarge a percentage.
- **Make evaluations concrete.** When saying something improved, state the relevant measure, comparator, magnitude and condition if available and needed. Select the few values carrying the argument rather than repeating every table entry. If evidence is qualitative, explain the observed behavior or criterion instead of inventing percentages.
- **Interpret results.** A results section should make the useful pattern and exceptions understandable. Extra theory belongs earlier when needed to interpret the result. Introduce a technical term before making the result depend on it; a glossary alone does not repair a confusing passage.
- **Conclude directly.** Lead with what the project established or achieved, supported by the strongest relevant evidence. Do not replace the conclusion with a recap of activities, tables, or general lessons about good practice. Name the preferred solution and the criterion when the comparison supports a choice. Report mixed results plainly rather than declaring an unsupported winner “in every respect”.
- **Place future work deliberately.** Put proposed extensions and untested combinations in the future-work section. An engineering recommendation may be firm while remaining clearly a recommendation. Do not describe it as a tested result. State material limits near the claims they qualify; avoid repeating defensive disclaimers throughout the document.
- **Open with useful orientation.** Say what this section contributes. Avoid a ceremonial opening, a chapter inventory, or a broad claim about the importance of the field. A brief future-work opening followed by concrete bullets is welcome when it makes the section easier to read.

## Scale to the assignment

Read the supplied requirements and actual project materials before deciding the outline. Distinguish a requested feature, a design choice, an implemented feature, and a verified result. A design-only project can conclude what was designed and checked without implying fabrication or physical testing.

For a small course project, use the shortest structure that covers the required deliverables and explains the work. Do not import thesis-sized literature reviews, executive summaries, extra chapters, or appendices unless required or useful. There is no target page count or universal quota for numbers, sentences, or figures. Preserve the scope of approved passages and user review boundaries; a voice pass does not authorize changing results or requirements.

Keep layout verification separate from prose evaluation. If delivering a paginated document, use the applicable document/PDF workflow. A technically successful export is not evidence of readable pages, and better prose alone does not verify layout.

## Editorial priorities after a course-report trial

Added 2026-10-05 after reviewing a smaller course report. Apply these as editorial decisions, not mandatory phrases or a ban on technical detail.

**Prioritize engineering meaning over audit bookkeeping.** The main text should explain the system, consequential choices, useful verification outcomes, and what the project achieved against the assignment. Timestamps, raw counts, file-comparison mechanics, export history, and defensive descriptions of how warnings were handled belong only when they establish something the reader needs. Keep supporting records outside the narrative when appropriate; do not create an appendix merely to retain everything. Preserve required verification evidence and reproducibility details that change the interpretation.

**Use limitations proportionally.** State the overall scope once where it frames the work, then retain local qualifications only when their omission would materially mislead. Group repetitions such as “not measured”, “not guaranteed”, or “not physically tested” when they convey the same boundary. Do not end every technical paragraph with a disclaimer. A design-and-quotation assignment can report successful completion of design and manufacturer acceptance without apologizing repeatedly for the absence of fabrication. Acceptance still must not be presented as proof of measured physical performance.

**Let an experiment's contribution determine its space.** Lead with the question, result, and consequence. Keep model assumptions, anomalous behavior, and processing choices needed to interpret that result. Condense secondary run settings and debugging history. Never conceal failed convergence, excluded samples, contradictory results, or other material limits merely to make the result sound clean.

**Make the conclusion fit the project.** For a design project, the main achievement may be a completed design, checked deliverables, and accepted manufacturing files. Explain the engineering lesson behind important corrections or rejected component alternatives. Do not force the conclusion to claim measured performance improvements, and do not let a list of checks displace the achievement.

Before finalizing, inspect the opening, results and conclusion together: do they answer the assignment without repeating the same summary? Review each repeated caveat and each bookkeeping detail for its actual contribution. Preserve the evidence, not the agent's work log.

For this owner's requested project-book appearance, read [Project-report visual reference](ofek-report-layout.md) when formatting a report.

## Approved examples and what to transfer

The quoted text below was explicitly supplied by the user as replacement wording. These are style exemplars from the traffic project only. Do not carry their numbers, algorithms, simulation claims, authors, institution, or proposed architecture into another project. The “weak” examples are illustrative contrasts, not quotations from rejected drafts.

### 1. State the achievement and support it

Weak: “הפרויקט הוכיח את חשיבות השימוש בטכנולוגיות מתקדמות לשיפור הביצועים.”

User-supplied revision:

> הראינו בפרויקט כי למידת מכונה יכולה לייעל את התנועה בצמתים בסימולציה, לקצר את ההמתנה של כלי רכב והולכי רגל ולהפחית את מספר העצירות. בקר DQN המעודכן קיצר את המתנת הרכב לעומת הטיימר בכל ששת התרחישים בעומס הבסיס, ובתרחיש הבוקר השיג קיצור של כ־20.7%.

Why it works: the first sentence states a concrete achievement and its setting. The next names the solution, comparator, coverage, and an informative magnitude. Transfer that relationship when the new project has corresponding evidence; do not force a measured-improvement story onto a project without measurements.

### 2. Explain why a comparison was made

Raw author wording, retained as a voice sample rather than verified new evidence:

> בכל בדיקה הבקרים התמודדו עם אותם תרחישים ואתם seeds בכדי לצמצם משתנים ולראות את התוצאות האמיתיות של האלגוריטם בקרה

Transfer: explain the team's action and its purpose in one connected thought. Correct the spelling and calibrate “התוצאות האמיתיות” to the scope supported by the experiment. Preserve the reason for the procedure rather than replacing it with an abstract claim that the evaluation was rigorous.

### 3. Separate a conclusion from the next step

User-supplied wording:

> על בסיס תוצאות אלה, אנו רואים בבקר DQN את הבסיס המועדף להמשך הפיתוח. המסקנה ההנדסית שלנו היא להתקדם לבקרה המשלבת למידת מכונה ותזמון קבוע בהתאם לתנאי התנועה, תוך בחינת השיפור בהמתנת כלי הרכב לצד השירות להולכי הרגל ומספר העצירות.

Later feedback moved the forward-looking material to the future-work section. Transfer both lessons: make a clear engineering judgment, and put the proposed next step where the reader expects future development. The earlier approval of wording does not freeze its placement or turn a proposal into a finding.

## Completion check

Read the section in sequence and answer, internally:

- Can an unfamiliar examiner identify what was done and why the retained details matter?
- Do claims such as “better”, “improved”, or “preferred” have the right evidence and explicit referents?
- Does the conclusion answer what was achieved or learned, rather than merely list activities?
- Is required substance present without repeated theory, unnecessary data, or inflated structure?
- Were facts and approved passages preserved, with unresolved evidence gaps kept separate from polished prose?

If a passage fails, repair the reasoning or missing referent before substituting nicer words. Stop after the requested scope and relevant checks pass. This profile improves consistency; it does not guarantee quality without understanding the new project's materials.

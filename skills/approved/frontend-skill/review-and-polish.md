# Review and polish an interface

Read for a requested design critique, audit, redesign, or substantial finishing pass. For a small styling fix, inspect only its affected surface. This is guidance for the available browser and project tools; no external binary, hook, service, or extra agent is required.

## Resolve the work

Identify the concrete page, component, or flow and its primary user task. Reuse the accepted brief, DESIGN.md, tokens, and implementation. Distinguish the requested operation:

- **Critique:** inspect and report the design problems; do not silently implement a redesign.
- **Technical audit:** verify accessibility, responsive behavior, states, or performance through suitable evidence. Screenshots cannot establish all of these.
- **Polish:** finish the existing design and flow while preserving its identity and function.
- **Redesign:** reconsider the requested surface's visual system and composition within the authorized scope. Preserve real claims, behavior, and content unless the request changes them.

Choose emphasis from the surface's purpose. Marketing needs a clear promise, evidence, and action. An operational screen needs scanability and efficient work. Reading surfaces need hierarchy and a comfortable measure. A showcase should make its actual work visible. A product can contain all of these; do not apply its marketing composition to every screen.

## Inspect before changing

Look at the rendered target with realistic copy and data, including narrow and intermediate widths when relevant. Follow the actual task rather than assessing an isolated screenshot alone. If the app cannot run, use available current screenshots or fixtures and disclose that limitation.

Form the visual assessment before looking at automated style findings, so the detector does not become the definition of good design. Then use relevant existing project checks. An empty detector result does not establish visual quality, accessibility, or performance.

Assess these together:

- Task and hierarchy: what users notice first, where they act, and how they know the current state.
- Composition: grouping, density, alignment, and whether containers clarify relationships or merely repeat the same card pattern.
- Type and assets: readable contrast, actual font loading, coherent icon treatment, sensible line lengths, accurate imagery, and useful crops.
- Continuity: navigation, form submission, loading, empty results, errors, success, disabled controls, and recovery for the requested path.
- Use conditions: keyboard focus, zoom, longer localized text, RTL, overflow, sticky elements, and supported themes or sizes.

## Prioritize and repair

Report or fix in this order, according to the request: blocked or misleading tasks and inaccessible controls; missing state and recovery; hierarchy and responsive defects; visual inconsistencies and finishing detail.

For a critique, give a small prioritized set of findings. Each needs a concrete location, observed evidence, user consequence, and proposed correction. Distinguish measured facts from visual judgment and untested concerns. Avoid numeric quality scores without a defined, useful rubric.

For authorized fixes, batch related corrections from a rendered inspection, then recheck the affected task and layouts. Preserve established patterns that help users. Do not import blanket bans on cards, fonts, gradients, shadows, or animations; the brief and user task decide whether a treatment belongs. Do not rewrite factual product claims or add decorative motion as a side effect of polish.

Finish by inspecting the rendered result again, verifying relevant interactions and project checks, and reviewing the diff for unrelated churn. State any checks that could not run. A source-only review is not a verified live-interface review.

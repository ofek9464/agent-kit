---
name: frontend-skill
description: Design, refine, critique or audit visually led websites and app interfaces, following the brief and existing design system.
---

# Frontend Skill

Use this skill for interface work that needs deliberate hierarchy, composition, typography, imagery, and interaction. Routine styling fixes need only the relevant guidance, not a new design process.

The user's brief, accessibility needs, and existing design system govern all preferences below. Choose a visual language that fits the product, audience, and task. No particular palette, card treatment, image format, or animation is required.

## Before implementation

When substantial interface work has no agreed visual direction, consider `ui-design-discovery` for focused questions, image alternatives, and an optional mock-data illustration. A recommendation alone does not start its interview. If the user requested that exploration, use it within the request. Reuse accepted briefs and selected images; do not restart discovery for routine styling fixes, scoped changes, or approved designs. Honor explicit requests to proceed directly to implementation.

## Plan only what is missing

For substantial new designs, record a compact plan in the existing design brief or working notes. For scoped edits, cover only affected decisions:

- Purpose: the audience, primary task, content, and actions on this surface.
- Direction: the visual character and why it fits this product.
- Color: named roles and exact values, including action, status, text, and surfaces as needed.
- Typography: font families, role sizes, weights, and readable spacing; check support for the interface language.
- Layout: hierarchy, alignment, density, navigation, and narrow-screen behavior. A small wireframe is useful when structure is unsettled.
- Interaction: necessary feedback, loading, empty and error states, and motion when it explains a change.

Reuse established tokens and decisions rather than creating a competing system. Before coding, check the plan against the brief: can each major choice be explained by the content, user task, or selected direction? Revise unsupported choices. This check does not require another user approval of settled decisions.

## Choose a route

Read [landing-page direction](landing-pages.md) for branded, editorial, or marketing pages. Read [app-interface direction](app-interfaces.md) for dashboards, operational workspaces, and product controls. Apply the branch for the actual surface; a product's landing page and its working interface have different needs.

For a requested critique, technical audit, redesign, or substantial finishing pass, read [review and polish](review-and-polish.md). It distinguishes review from implementation, prioritizes observed defects, and verifies the actual user path. Reuse that review during substantial builds rather than creating a second checklist.

## Composition preferences

- Establish information hierarchy before adding containers or decoration.
- Use spacing, alignment, scale, and contrast to clarify relationships.
- Use cards when they group meaningful content or define an interaction; use lists, tables, columns, or sections when those fit better.
- Keep the typography and palette coherent. Additional families or colors need a role; status colors need not be limited to a single accent.
- Let content and purpose determine the main visual emphasis. A photograph, headline, data view, or interactive demonstration can each lead.
- Preserve useful text and context. Brevity should not remove instructions, qualifications, or information needed to act.

## Interface copy

- Use the user's vocabulary, with specific action labels.
- Keep action names consistent across controls, confirmation messages, and related screens.
- Explain errors and the available recovery action. Empty states should explain what belongs there and how to begin when an action is available.
- Keep implementation details and design commentary out of product copy unless users need them to decide.
- Match the interface language and direction, including mixed-language labels and RTL layouts where relevant.

## Motion

Use motion to explain feedback, transitions, or hierarchy when it helps. There is no minimum motion count, and no requirement to make effects conspicuous. Keep automatic movement restrained and honor reduced-motion preferences. Prefer existing project tools; simple CSS is sufficient for simple effects. Use Framer Motion when already available and useful for coordinated or shared-layout transitions.

## Verify the result

For substantial visual work, inspect the rendered result at representative desktop and mobile widths using available browser or screenshot tools. For scoped fixes, inspect the affected surface and states. Check:

- The main task, information hierarchy, and actions are clear, and the result matches the accepted direction.
- Text remains readable over imagery and at narrow widths; long labels and realistic data do not break layout.
- Navigation and actions have appropriate keyboard access and visible focus. Check contrast and reduced-motion behavior with suitable tools rather than assuming screenshots prove accessibility.
- Relevant loading, empty, error, and success states explain what happened and what the user can do.
- Sticky elements do not hide content or focused controls, and the layout has no unintended overflow.
- Demonstrated interactions actually work; static images are not evidence of working behavior.

Fix observed issues and recheck affected behavior. If rendering or interaction tools are unavailable, perform the available source checks and state which visual or behavioral checks were not run. Completion means the requested scope is implemented and checked, with remaining limitations explicit; it is not a request for another approval.

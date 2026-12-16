# Source and local adaptation

Upstream: https://github.com/cathrynlavery/diagram-design
Revision: 0cf73c3fcc56667ad91a9a04c439ac6ccfabc9d1
Imported directory: skills/diagram-design
Retrieved: 2026-11-01. License: MIT; see LICENSE.

Retained the upstream assets, references, and six Python helpers. Local changes narrow discovery metadata, reuse already authorized styling instead of repeated first-run questions, and add slide/Hebrew integration. No installer hooks or remote execution components are included. Checks and SVG export use Python's standard library; PNG export uses Python Playwright/Chromium. Fonts are requested from Google Fonts unless the system-font route is used.

Review covered the complete instruction entrypoint, the style/profile/onboarding/export procedures, helper imports and I/O paths, and the complete PNG helper. This is a scoped integration review, not an exhaustive security audit of every template or parser. The upstream HTML self-check and SVG export are exercised locally before activation; visual Hebrew checks must be performed on generated figures.

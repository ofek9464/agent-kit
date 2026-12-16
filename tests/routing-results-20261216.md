# Agent Kit verification, 2026-12-16

## Scope and setup

The local starting point was main at b4f8517 plus the existing working copy, including five locally installed packages. The staged snapshot contains 32 approved packages. A fresh temporary profile was installed from that snapshot. Codex and Claude each had 32 links, Gemini had 32 matching copies, and all four rule checks matched. On the actual PC Gemini has one existing link and 31 matching copies. The two T3 profile entrypoints and rule mirrors were also checked.

## Behavior

The same [15 Hebrew cases](routing-he.txt) were submitted as one routing-only batch in a fresh, ephemeral, read-only Codex CLI session before the update and again after it. The prompt requested skill names, first action and stopping boundary, with no execution of the example tasks. These are model selections, not 15 full task executions or a success-rate estimate.

| Cases | Observed after installation |
| --- | --- |
| 1–3 | Recommend an interview, conduct a requested interview without writing, or draft the agreed spec. |
| 4–7 | Implement a clear change, review a diff without editing, trace a flow, or teach one step at a time. |
| 8–10 | Repair a single slide, preserve the preview boundary on a sales deck with a figure, or illustrate a physical mechanism. |
| 11–12 | Select brand extraction for site assets and find-skills for discovery without installation. |
| 13–14 | Before installation the agent reported no dedicated retrospective. Afterward it chose retro for a retrospective and only explained it for a question about the skill. |
| 15 | Recommend a spec only if warranted, without drafting one. |

The short routing answer for case 11 omitted the runtime check. A separate read-only readiness test loaded the Firecrawl guidance, detected the missing CLI on PATH and identified a browser fallback without installation. No site was scraped. A separate synthetic retrospective loaded retro, identified an unnecessary palette question for an approved slide template and gave a positive and negative verification case. No real conversation logs were supplied.

A fresh Codex inventory check listed retro, swarm-orchestration, anatomy and firecrawl-website-design-clone. It omitted disabled hatch-pet and explicit-only teach. Claude CLI authentication had expired. Claude and Gemini checks cover installation and files only.

## Repeatable checks

- Python 3.11 with PyYAML, 4 catalog, metadata, link and instruction checks in tests/validate_skills.py and 16 unit tests through unittest discovery.
- PowerShell 7, tests/install.ps1 and tests/gemini.ps1 including repeated install, drift detection, isolation of existing user content and a profile-specific mirror.
- A bundled architecture example passed diagram-design/scripts/self_check.py. Git Bash syntax checks passed for all eight local Ruflo helpers. No Ruflo job was started.
- The optional updater changed 13 installed personal packages with backup. A second preview reported zero changes. Those packages are external to the kit. The repository distributes the updater, not the user's personal folders.

These checks do not exercise every third-party service, browser integration or presentation renderer.

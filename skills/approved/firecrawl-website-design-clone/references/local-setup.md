# Local setup and output safeguards

## Runtime

Check whether a Firecrawl CLI is available and identify its version before running extraction. Use a previously reviewed, pinned installation; do not run an unpinned npx command to obtain one implicitly. If no suitable runtime exists, report the missing dependency and continue only with adequate supplied evidence or an explicitly identified host-supported fallback. Do not claim Firecrawl performed an extraction that was not run.

Installing this instruction skill does not authorize installing the CLI, logging in, purchasing credits, or changing other agents' settings. Do not run the broad init wizard, setup-defaults, or make-default as part of a reference lookup. Preserve native web tools and install only the selected skill. Recheck dependency advisories before a later CLI installation; the original review found a Zod advisory in firecrawl-cli 1.26.24, and downgrading to 1.18.5 did not remove it.

Hosted requests send the requested URL and options to Firecrawl. Use an account/API key when required; do not promise keyless branding or screenshot access without testing it. Use an existing credential mechanism or an environment-provided key. Do not print keys, add them to project files, or pass them in command arguments. Browser login can store credentials in a local JSON file. Respect the user's telemetry settings; FIRECRAWL_NO_TELEMETRY=1 disables the inspected login metadata path but does not imply all request attribution is disabled.

## Captures and Windows downloads

Create a distinct directory for the task under the project's ignored `.firecrawl/` directory or the host's local deliverables directory. Do not overwrite another task's JSON or screenshots. Keep raw captures and expiring signed URLs out of shared documentation; include stable source URLs, capture dates, and deliberately selected reference assets instead. Add a project-local ignore entry for raw captures when appropriate; do not change global Git settings.

On PowerShell, use `curl.exe` explicitly rather than the ambiguous `curl` command. Create the output directory first. When the host permits downloading the screenshot for inspection, use:

```powershell
curl.exe --fail --show-error --location "<screenshot-url>" --output "<capture-dir>/design-reference.png"
if ($LASTEXITCODE -ne 0) { throw 'Screenshot download failed' }
```

On other platforms use `curl --fail --show-error --location` or a suitable native download API. Check the result before claiming a download succeeded, and inspect the image before describing its layout. Do not download media to bypass host presentation restrictions. If screenshot inspection is unavailable, state that limitation and base claims only on evidence actually inspected.

## Existing design decisions and handover

Read an existing DESIGN.md before writing. Preserve accepted product decisions. Merge only changes authorized by the request; for a new external reference, default to a separate `docs/design/references/<reference-name>.md` (or the project's established location) rather than replacing the product's design system. Distinguish reference observations, estimates, and proposed product decisions.

Pass extracted evidence to ui-design-discovery when the user has requested visual exploration, or to frontend-skill for authorized implementation. Do not start an interview, redesign, or production implementation solely because a reference was collected. Completion is the requested evidence-backed reference document or compact asset list, with missing evidence explicit.

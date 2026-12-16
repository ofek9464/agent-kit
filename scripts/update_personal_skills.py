"""Preview narrow compatibility edits to optional personal packages. Opt in with --apply."""
import argparse
import json
from pathlib import Path
import re
import shutil
from tempfile import mkdtemp

RUFLO = {
    'memory-management': 'Use AgentDB only for an explicitly requested persistent memory operation. Confirm the intended scope and omit private data.',
    'security-audit': 'Use only for an authorized defensive security review within its stated scope. An API mention alone does not trigger a scan.',
    'sparc-methodology': 'Use only when the user requests the SPARC methodology. A complex feature alone does not select SPARC.',
    'swarm-orchestration': 'Use only for explicitly requested and permitted Ruflo orchestration. File counts and implementation requests alone do not authorize delegation.',
}


def section(text, start, end, value):
    left = text.index(start)
    right = text.index(end, left + len(start))
    return text[:left] + value.rstrip() + '\n\n' + text[right:]


def adjust(name, text):
    if name == 'codebase-memory':
        return re.sub(r'^description: (Use the codebase knowledge graph .*Triggers on: .*)$',
                      lambda m: 'description: ' + json.dumps(m[1]), text, flags=re.M)
    if name in RUFLO and '.agents/scripts/' in text:
        text = section(text, 'description: >', '---', 'description: >-\n  ' + RUFLO[name])
        text = section(text, '## When to Trigger', '## Commands', f"""## Scope and runtime

{RUFLO[name]} Separate permission for a review from permission to modify files or publish results.
Resolve each helper relative to this SKILL.md, independent of the project directory.
Check Bash availability first (including Git Bash on Windows) and inspect helper prerequisites before execution.
The reference installation uses Ruflo 3.10.13. Check the locally installed CLI and command help before relying on an example.
Do not fetch a missing package, initialize storage or start services merely to check availability.""")
        text = text.replace('.agents/scripts/', './')
        text = text.replace('## Default Progress Reporting', '## Progress reporting only for explicitly requested, persisted Ruflo tasks')
    elif name == 'ponytail' and 'Use on any coding task' in text:
        text = section(text, 'description: >', 'argument-hint:', 'description: "Use for requested simplification, reducing overengineering, or explicit Ponytail mode. Ordinary coding tasks do not select this mode."')
        text = text.replace('Active for the whole session until', 'A simplification request applies to that task only. Explicit session mode stays active until')
    elif name == 'playwright-interactive' and 'danger-full-access' in text:
        text = section(text, '- ' + chr(96) + 'js_repl' + chr(96) + ' must be enabled', '## One-time setup', """Check for the actual persistent JS runtime, compatible browser tools and installed dependencies. Keep sandbox and global settings unchanged. If this runtime is unavailable, use an available host browser tool or supported CLI and follow its own instructions. Report unsupported Electron or interactive checks explicitly. Apply the remaining REPL examples only with the required runtime. Install dependencies only within authorized setup.""")
        text = re.sub(r'^- Browser launch or network operations fail immediately:.*$', '- For launch or network failures, diagnose the specific dependency or permission and use a supported fallback.', text, flags=re.M)
    elif name == 'playwright' and 'pause and ask the user to install Node.js' in text:
        text = section(text, 'Before proposing commands', 'Once ' + chr(96) + 'npx', """Check for npx and a compatible shell before invoking the wrapper. On Windows check Get-Command npx and Git Bash. With missing prerequisites use a supported host browser tool or report the missing dependency. Keep global configuration unchanged.""")
    elif name == 'gh-address-comments' and 'elevated network access' in text:
        text = section(text, 'Guide to find', '## 1)', 'Use the available GitHub connection or authenticated gh. Escalate only the operation that needs it. Preserve the selected PR and comment scope.')
        text = text.replace('Run scripts/fetch_comments.py', 'When using gh, run scripts/fetch_comments.py')
        text = text.replace('Ask the user which numbered comments should be addressed', 'Reuse comments already selected or a request for all. Ask only if the intended set is unclear.')
        text = text.replace('If gh hits auth/rate issues mid-run, prompt the user to re-authenticate with ' + chr(96) + 'gh auth login' + chr(96) + ', then retry.', 'Distinguish rate limits from expired authentication. Use another authorized connection when available.')
    elif name == 'gh-fix-ci' and 'implement only after explicit approval' in text:
        text = text.replace('implement only after explicit approval', 'implement only when a fix was requested')
        text = section(text, 'Use gh to locate', '## Inputs', 'Use an available GitHub connection or gh. Diagnose only for an explanation request. An explicit fix request authorizes the scoped repair and verification. Keep publication separate. The following commands apply to the gh route.')
        text = section(text, '6. Create a plan.', '## Bundled Resources', """6. Report the cause and stop for diagnosis alone. For a requested fix, make the scoped change without asking again.
7. Run relevant checks and report verification limits. Publish only when requested.""")
    elif name == 'course-creator' and 'Verify each cited URL' not in text:
        text = text.replace('## Writing and teaching standards', '## Writing and teaching standards\n\nVerify each cited URL by opening it during the session and checking the claim. Omit unverified citations and identify material gaps.')
    elif name == 'notebooklm' and 'If missing, install package' in text:
        text = section(text, '2. If missing, install package', '## Run Standard Workflow', """2. Treat installation, authentication, and sending sources as separate operations. Use each only within the user's authorization. A readiness check requires no install or login.
3. For authorized account work verify the existing session with notebooklm list --json and reuse it.""")
        text = text.replace('Add sources only when requested or needed', 'Add only sources authorized for upload')
    elif name == 'netlify-deploy':
        text = text.replace('default for existing sites', 'default when only a preview is requested')
        text = text.replace('for new sites or explicit production deployments', 'only for explicitly authorized production deployments, including new sites')
        text = text.replace('# 5. Deploy to production (when ready)', '# 5. Deploy to production only when explicitly requested')
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--profile', type=Path, default=Path.home())
    args = parser.parse_args()
    changes = {}
    names = list(RUFLO) + ['ponytail', 'playwright', 'playwright-interactive', 'gh-address-comments',
                            'gh-fix-ci', 'course-creator', 'notebooklm', 'netlify-deploy', 'codebase-memory']
    for name in names:
        host = '.claude' if name == 'codebase-memory' else '.codex'
        path = args.profile / host / 'skills' / name / 'SKILL.md'
        if not path.is_file():
            continue
        if path.resolve() != path.absolute():
            raise ValueError(f'Unexpected redirected package: {path}')
        raw = path.read_bytes()
        old = raw.decode('utf-8-sig').replace('\r\n', '\n')
        new = adjust(name, old)
        if new == old and not (name == 'swarm-orchestration' and raw.startswith(b'\xef\xbb\xbf')):
            continue
        if not new.startswith('---\n') or adjust(name, new) != new:
            raise ValueError(f'Unsupported package version: {name}')
        if name in RUFLO:
            scripts = re.findall(r'\./([\w-]+\.sh)', new)
            if len(scripts) != 2 or not all((path.parent / script).is_file() for script in scripts):
                raise ValueError(f'Missing local helper for {name}')
        print('Update:', name)
        changes[path] = raw, new
    if changes and args.apply:
        backup = Path(mkdtemp(prefix='agent-kit-originals-'))
        print('Originals:', backup)
        for path, (raw, new) in changes.items():
            if path.read_bytes() != raw:
                raise RuntimeError(f'Changed during preview: {path}')
            shutil.copy2(path, backup / (path.parent.name + '.md'))
            path.write_text(new, encoding='utf-8', newline='\n')
    print(len(changes), 'applied' if args.apply else 'proposed')


if __name__ == '__main__':
    main()

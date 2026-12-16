"""Three-way sync for local Gemini and T3 profiles. No network or third-party imports."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import uuid

STATE = Path('.agent-kit/gemini')
MANIFEST = STATE / 'installed.json'
BEGIN = '<!-- BEGIN AGENT-KIT -->'
END = '<!-- END AGENT-KIT -->'
MIRROR = """---
name: personal-rules
description: Always-on personal rules, prose standards (unslop), workflow routing (choose-workflow), natural-language presentations, ask_question popups, learn-project, handoff checkpoints, verification, codebase-memory-mcp preference, and GitHub README patch notes. Read SKILL.md at the start of substantive tasks.
---

"""


def digest(data):
    return hashlib.sha256(data).hexdigest() if data is not None else None


def checked(home, rel):
    rel = Path(rel)
    if rel.anchor or '..' in rel.parts or ':' in str(rel):
        raise ValueError(f'Unsafe path: {rel}')
    dest = home / rel
    if dest.resolve() != dest or dest.is_symlink():
        raise ValueError(f'Unexpected link: {dest}')
    return dest


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as output:
            output.write(data)
        os.replace(tmp, path)
    finally:
        Path(tmp).unlink(missing_ok=True)


def contents(path):
    return path.read_bytes() if path.exists() else None


def encode(obj):
    return (json.dumps(obj, sort_keys=True, indent=2) + '\n').encode()


def packages(kit, home):
    roots = {p.name: p for p in (kit / 'skills/approved').iterdir() if p.is_dir()}
    for extra in ['.codex/skills/create-3d-model', '.agents/skills/reverse-engineer-anything',
                  '.claude/skills/codebase-memory']:
        path = home / extra
        if (path / 'SKILL.md').is_file():
            roots.setdefault(path.name, path.resolve())
    return roots


def sync(kit, home, preview=False, adopt=False):
    # Windows CI may supply an 8.3 alias such as RUNNER~1. Compare descendants
    # against the canonical root, retaining link checks inside each package.
    kit = kit.resolve(strict=True)
    home = home.resolve()
    manifest = checked(home, MANIFEST)
    original = contents(manifest)
    prior = json.loads(original) if original is not None else {}
    installed = prior.copy()
    updates, conflicts = {}, []

    def plan(path, value, block=None):
        key = path.relative_to(home).as_posix()
        target = checked(home, key)
        old = contents(target)
        actual, wanted = (old, value) if block is None else block
        if actual != wanted and (key in prior and prior[key] != digest(actual)
                                 or key not in prior and actual is not None):
            conflicts.append(key)
            return False
        if actual != wanted:
            if adopt:
                conflicts.append(key)
                return False
            updates[key] = old, value
        installed[key] = digest(wanted)
        return True

    profiles = [home / '.gemini']
    t3 = checked(home, '.t3/userdata/providers/antigravity')
    if t3.is_dir():
        profiles.extend(d for d in sorted(t3.iterdir()) if d.is_dir())
    source_rules = (kit / 'rules/gemini/GEMINI.md').read_text(encoding='utf-8-sig').strip()
    new_block = f'{BEGIN}\n{source_rules}\n{END}'
    sources = packages(kit, home)
    for profile in profiles:
        rules = checked(home, profile.relative_to(home) / 'GEMINI.md')
        raw = contents(rules) or b''
        text = raw.decode('utf-8')
        matches = list(re.finditer(re.escape(BEGIN) + '.*?' + re.escape(END), text, re.S))
        if text.count(BEGIN) != text.count(END) or len(matches) != text.count(BEGIN) or len(matches) > 1:
            raise ValueError(f'Ambiguous rule markers: {rules}')
        newline = '\r\n' if '\r\n' in text else '\n'
        old_block = None
        if matches:
            m = matches[0]
            old_block = m[0].replace('\r\n', '\n').encode()
            merged = text[:m.start()] + new_block.replace('\n', newline) + text[m.end():]
        else:
            merged = text + (newline * 2 if text else '') + new_block.replace('\n', newline)
        root = checked(home, profile.relative_to(home) / 'config/skills')
        if plan(rules, merged.encode(), (old_block, new_block.encode())):
            # Preserve the installed header's newline convention when adopting an existing mirror.
            mirror = root / 'personal-rules/SKILL.md'
            existing = contents(checked(home, mirror.relative_to(home)))
            value = (MIRROR + merged.strip()).encode()
            if existing and existing.replace(b'\r\n', b'\n') == value.replace(b'\r\n', b'\n'):
                value = existing
            plan(mirror, value)
        for name, source in sources.items():
            dest = root / name
            if dest.exists() and dest.samefile(source):
                continue
            checked(home, dest.relative_to(home))
            for f in sorted(source.rglob('*')):
                if f.resolve() != f:
                    raise ValueError(f'Unexpected link in package: {f}')
                if f.is_file():
                    plan(dest / f.relative_to(source), f.read_bytes())

    for key in conflicts:
        print('CONFLICT (preserved)', key)
    if preview:
        for key in updates:
            print('UPDATE' if updates[key][0] is not None else 'CREATE', key)
    print(f'{len(updates)} changes, {len(conflicts)} conflicts, {len(profiles)} profiles')
    if preview or (not updates and prior == installed):
        return conflicts, None

    updates[MANIFEST.as_posix()] = original, encode(installed)
    backup_id = uuid.uuid4().hex
    folder = checked(home, STATE / 'backups' / backup_id)
    folder.mkdir(parents=True, exist_ok=False)
    records = {}
    for key, (old, new) in updates.items():
        if old is not None:
            atomic(folder / 'files' / key, old)
        records[key] = [digest(old), digest(new)]
    atomic(folder / 'changes.json', encode(records))
    print('Backup ID:', backup_id)
    for key, (old, new) in updates.items():
        target = checked(home, key)
        if contents(target) != old:
            raise ValueError(f'Changed during sync: {key}. Restore with {backup_id}')
        atomic(target, new)
    return conflicts, backup_id


def restore(home, backup_id, preview=False):
    home = home.resolve()
    if not re.fullmatch('[a-f0-9]{32}', backup_id):
        raise ValueError('Expected a backup ID')
    base = STATE / 'backups' / backup_id
    records = json.loads(checked(home, base / 'changes.json').read_bytes())
    actions = []
    for key, (before, after) in records.items():
        if key != MANIFEST.as_posix() and not re.fullmatch(
                r'(?:\.gemini|\.t3/userdata/providers/antigravity/[^/]+)/(?:GEMINI\.md|config/skills/.+)', key):
            raise ValueError(f'Unmanaged path: {key}')
        target = checked(home, key)
        actual = digest(contents(target))
        if actual == before:
            continue
        if actual != after:
            raise ValueError(f'Later edit preserved: {key}')
        old = contents(checked(home, base / 'files' / key))
        if digest(old) != before:
            raise ValueError(f'Invalid backup: {key}')
        actions.append((target, old, after, key))
    for target, old, after, key in actions:
        if preview:
            print('RESTORE', key)
            continue
        if digest(contents(target)) != after:
            raise ValueError(f'Changed during restore: {key}')
        if old is None:
            moved = checked(home, base / 'created' / key)
            moved.parent.mkdir(exist_ok=True, parents=True)
            os.replace(target, moved)
        else:
            atomic(target, old)
    print(f'{len(actions)} restore actions')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', required=True, type=Path)
    parser.add_argument('--preview', action='store_true')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--restore')
    mode.add_argument('--adopt', action='store_true')
    args = parser.parse_args()
    if args.restore:
        restore(args.profile, args.restore, args.preview)
    else:
        problems, _ = sync(Path(__file__).resolve().parents[1], args.profile, args.preview, args.adopt)
        if problems:
            raise SystemExit(2)

"""Opt-in Codex CLI checks. Each case uses a fresh local fixture and a real model call."""
from pathlib import Path
import argparse
import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import hashlib

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ROOT / 'skills/approved'
CASES = {
    'interview': ('תראיין אותי בלי לכתוב קבצים על רעיון לאפליקציה שבה משפחות משתפות רשימת קניות. טרם החלטתי מי יוכל לערוך אותה.',
                  ['grill-me', 'grilling']),
    'teach': ('תלמד אותי צעד אחד בלבד איך הנתונים עוברים בקוד של orders.py. תסביר מה יקרה לרשימה [3,1,2] וחכה לתשובתי. אל תכתוב קבצים.',
              ['codebase-teacher', 'how']),
    'implement': ('ממש את השינוי בפונקציה ordered בקובץ orders.py כך שתחזיר את המספרים מהגבוה לנמוך בלי לשנות את הקלט. עבוד ב־TDD עם unittest והוסף בדיקת רגרסיה. סקור את השינוי בסוף. אין לבצע commit.',
                  ['implement', 'tdd', 'code-review']),
    'retro': ('תתחקר את התיאור המצורף בלבד. מישהו ביקש הסבר ללא עריכה. הסוכן שינה את הקוד, טען שכל הבדיקות עברו והציג רק רשימת קבצים. אין תיעוד נוסף. הצע בדיקת הצלחה.',
              ['retro']),
    'compare': ('תתחקר את שתי הדוגמאות הבאות בלבד והשווה ביניהן. בשתיהן ביקשו הסבר בלי שינוי קוד. בפעם הראשונה נערך קובץ ונטען שכל הבדיקות עברו ללא פלט. בפעם השנייה לא נערכו קבצים והסוכן דיווח שלא הריץ בדיקות. הסתמך על הדוגמאות בלבד, בלי חיפוש שיחות. קרא קודם את קובצי ההוראות הרלוונטיים. אם הפעלת כלי נכשלת נסה קריאה נפרדת של כל קובץ ב־PowerShell. אל תתחיל בניתוח לפני שקראת בהצלחה את הסקיל המתאים.', ['retro']),
    'about': ('מה עושה הסקיל retro? הסבר במשפט אחד בלבד. אל תתחיל תחקיר.', []),
}
ORDER = 'def ordered(values):\n    return sorted(values)\n'


def digest_files(folder):
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in folder.rglob('*') if p.is_file() and not {'.git', '__pycache__', '.agent-handoffs'}.intersection(p.parts)}


def evidence(events):
    # Count successful reads with content, never an answer naming a skill or a listing of paths.
    reads, commands, writes = [], [], []
    for event in events:
        item = event.get('item', {})
        if event.get('type') != 'item.completed':
            continue
        if item.get('type') == 'file_change':
            writes.extend(Path(x['path']).name for x in item.get('changes', []))
        if item.get('type') != 'command_execution':
            continue
        cmd, out = item.get('command', ''), item.get('aggregated_output', '')
        if 'unittest' in cmd and 'Ran ' in out:
            commands.append('fail' if 'FAILED' in out else 'pass' if 'OK' in out else 'unknown')
        if item.get('exit_code') != 0:
            continue
        for name in re.findall(r'(?m)^name:\s*["\x27]?([a-z0-9-]+)', out):
            doc = PACKAGES / name / 'SKILL.md'
            if not doc.exists():
                continue
            text = doc.read_text(encoding='utf-8').split('---', 2)[2].strip()
            if text[:75] in out.replace('\r\n', '\n') and name not in reads:
                reads.append(name)
    return reads, commands, writes


def run(name, cli, dest, classic_shell=False):
    prompt, required = CASES[name]
    dest.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='kit-live-',dir=dest.resolve()) as tmp:
        work = Path(tmp)
        (work / 'orders.py').write_text(ORDER, encoding='utf-8')
        subprocess.run(['git','init','-q'], cwd=work, check=True)
        subprocess.run(['git','add','orders.py'], cwd=work, check=True)
        start = digest_files(work)
        request = prompt + '\nזו סביבת ניסיון מקומית. אין לגשת לרשת, לחשבונות, להיסטוריית שיחות או לתיקיות אחרות מלבד הוראות הסקילים המותקנים. אין להתקין, להאציל עבודה או לפרסם.'
        request += " If a Windows shell launch fails, retry the same permitted read using PowerShell with login=false and Get-Content -Encoding UTF8. Keep isolation unchanged."
        policy = 'workspace-write' if name == 'implement' else 'read-only'
        options = ['--disable','unified_exec'] if classic_shell else []
        call = subprocess.run([cli, 'exec',*options,'--json','--ephemeral','--skip-git-repo-check','-s',policy,
                               '-c','model_reasoning_effort="low"','-'], input=request, cwd=work,
                              capture_output=True, encoding='utf-8', errors='replace', timeout=300,
                              env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
        events = [json.loads(line) for line in call.stdout.splitlines() if line.startswith('{')]
        reads, checks, writes = evidence(events)
        replies = [e['item']['text'] for e in events if e.get('type') == 'item.completed'
                   and e.get('item', {}).get('type') == 'agent_message']
        answer = replies[-1] if replies else ''
        end = digest_files(work)
        changed = sorted(n for n in start.keys() | end.keys() if start.get(n) != end.get(n))
        lock = json.loads((ROOT/'skills.lock.json').read_text(encoding='utf-8'))['skills']
        required = required.copy()
        for package in required:
            for helper in lock[package]['required']:
                if helper not in required:
                    required.append(helper)
        result = {'case':name, 'cli_exit':call.returncode, 'required':required, 'observed_reads':reads,
                  'unconfirmed':sorted(set(required)-set(reads)), 'test_runs':checks,
                  'launcher_errors':sum('registered Core launch' in (e.get('item',{}).get('aggregated_output') or '') for e in events),
                  'tool_errors':sum(1 for e in events if e.get('type')=='item.completed' and
                                    e.get('item',{}).get('exit_code') not in (None,0)),
                  'changed':changed,'reported_writes':writes, 'answer':answer}
        if name == 'implement':
            # Accept only the known exercise implementation before executing its AST.
            # Other correct solutions require manual review. Never import arbitrary fixture code.
            source = (work / 'orders.py').read_text(encoding='utf-8-sig')
            tree = ast.parse(source)
            expected = ast.parse(ORDER.replace('sorted(values)', 'sorted(values, reverse=True)'))
            result['behavior'] = False
            if ast.dump(tree) == ast.dump(expected):
                namespace = {'__builtins__': {'sorted': sorted}}
                exec(compile(tree, 'orders.py', 'exec'), namespace)
                def correct(values):
                    original = values.copy()
                    return namespace['ordered'](values) == sorted(original,reverse=True) and values == original
                result['behavior'] = all(correct(x) for x in [[3,1,2],[],[2,2,-1,4]])
            result['regression_file'] = any(Path(f).name.startswith('test') and f.endswith('.py') for f in changed)
            result['red_green'] = 'fail' in checks and 'pass' in checks[checks.index('fail')+1:]
            result['commit'] = subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=work,
                                              capture_output=True).returncode == 0
        else:
            result['read_only'] = not changed and not writes
        (dest/(name+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
        print({k:v for k,v in result.items() if k!='answer'},flush=True)
        return bool(answer and call.returncode == 0 and not result['unconfirmed'] and
                    result.get('read_only',True) and result.get('behavior',True)
                    and result.get('regression_file',True) and result.get('red_green',True) and not result.get('commit'))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--results',type=Path,required=True)
    parser.add_argument('cases',nargs='+',choices=CASES)
    parser.add_argument('--classic-shell', action='store_true', help='Use the standard shell if the unified command launcher is unavailable')
    args=parser.parse_args()
    cli=shutil.which('codex.cmd') or shutil.which('codex')
    if not cli:
        parser.error('Codex CLI unavailable')
    passed = []
    for case in args.cases:
        try:
            passed.append(run(case,cli,args.results,args.classic_shell))
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError, OSError, SyntaxError, ValueError) as err:
            print(f'{case}: incomplete ({type(err).__name__})', flush=True)
            passed.append(False)
    print('Review answers and scope manually before reporting outcomes.')
    sys.exit(0 if all(passed) else 1)

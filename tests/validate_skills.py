"""Run with Python 3.10+ and PyYAML from any directory."""
from pathlib import Path
import re
import unittest

import yaml

KIT = Path(__file__).resolve().parents[1]
APPROVED = KIT / 'skills/approved'
PACKAGES = {d.name: d for d in APPROVED.iterdir() if d.is_dir()}


def read(path):
    return path.read_text(encoding='utf-8')


class Skills(unittest.TestCase):
    def test_catalog(self):
        table = read(PACKAGES['choose-workflow'] / 'references/catalog.md')
        entries = re.findall(r'^\| \[([\w-]+)\]\(\.\./\.\./([\w-]+)/SKILL.md\)', table, re.M)
        self.assertCountEqual(entries, [(name, name) for name in PACKAGES])

    def test_entrypoints(self):
        for name, folder in PACKAGES.items():
            with self.subTest(name=name):
                body = read(folder / 'SKILL.md')
                self.assertTrue(body.startswith('---\n'))
                header, content = body[4:].split('\n---\n', 1)
                meta = yaml.safe_load(header)
                self.assertEqual(meta['name'], name)
                self.assertRegex(name, r'^[a-z0-9]+(-[a-z0-9]+)*$')
                self.assertTrue(1 <= len(meta['description'].strip()) <= 1024)
                self.assertTrue(content.strip())
                config = folder / 'agents/openai.yaml'
                if config.exists():
                    opts = yaml.safe_load(read(config))
                    self.assertIsInstance(opts.get('policy', {}).get('allow_implicit_invocation', True), bool)
                if name in {'retro','grill-me','grill-with-docs','to-spec','codebase-teacher',
                            'implement','prototype','course-teacher','small-chunks'}:
                    self.assertFalse(meta.get('disable-model-invocation'))
                    self.assertTrue(config.exists() and opts['policy']['allow_implicit_invocation'])

    def test_relative_links(self):
        for doc in APPROVED.rglob('*.md'):
            if 'upstream' in doc.name:
                continue
            for link in re.findall(r'\]\(([^) #]+)', read(doc)):
                if ':' not in link:
                    self.assertTrue((doc.parent / link).exists(), f'{doc}: {link}')

    def test_routing_contract(self):
        for host, file in [('codex','AGENTS'),('claude','CLAUDE'),('gemini','GEMINI')]:
            rules = read(KIT / 'rules' / host / (file + '.md'))
            for phrase in ['choose-workflow', 'disabled', 'read-only', 'natural language', 'Patch notes']:
                self.assertIn(phrase, rules)
        for name, words in {
            'retro': ['current conversation', 'evidence', 'read-only', 'writing-for-agents'],
            'code-review': ['untracked', 'session'],
            'domain-modeling': ['GLOSSARY.md', 'CONTEXT.md'],
            'tdd': ['Mock drift'],
            'grilling': ['unverified'],
            'diagram-design': ['skip the first-time gate'],
        }.items():
            for phrase in words:
                self.assertIn(phrase, read(PACKAGES[name] / 'SKILL.md'), name)


    def test_lock(self):
        import json
        from datetime import date
        lock = json.loads(read(KIT / 'skills.lock.json'))
        self.assertEqual(lock['version'], 1)
        skills = lock['skills']
        self.assertEqual(skills.keys(), PACKAGES.keys())
        notices = read(KIT / 'THIRD_PARTY_NOTICES.md')
        for name, item in skills.items():
            folder = PACKAGES[name]
            doc = read(folder / 'SKILL.md')
            helpers = item['required'] + list(item['conditional'])
            self.assertEqual(len(helpers), len(set(helpers)))
            for helper in helpers:
                self.assertIn(helper, skills, name)
                self.assertNotEqual(helper, name)
                self.assertIn(helper, doc, name)
            for reason in item['conditional'].values():
                self.assertTrue(reason.strip())
            local = [f for f in [folder/'SOURCE.md', folder/'references/design-sources.md'] if f.exists()]
            if local or f'`{name}`' in notices:
                self.assertTrue(item['sources'], name)
            for source in item['sources']:
                date.fromisoformat(source['last_reviewed'])
                self.assertRegex(source['source'], r'^[\w.-]+/[\w.-]+$')
                self.assertTrue(source['license'] and source['path'] and source['scope'])
                self.assertIsInstance(source['locally_modified'], bool)
                rev = source['upstream_commit']
                if rev is None:
                    self.assertIn('unknown', source['scope'])
                else:
                    self.assertRegex(rev, r'^[0-9a-f]{40}$')
                    self.assertTrue(any(rev in read(f) and source['source'] in read(f) for f in local), name)
        catalog = read(PACKAGES['choose-workflow'] / 'references/catalog.md')
        for line in catalog.splitlines():
            if 'uses ' not in line or not line.startswith('| ['):
                continue
            parent, *linked = re.findall(r'\[([\w-]+)\]\(\.\./\.\./[\w-]+/SKILL.md\)', line)
            if linked:
                self.assertCountEqual(linked, skills[parent]['required'] + list(skills[parent]['conditional']), parent)
        for parent, helper in [('sales-presentations', 'academic-presentations'),
                               ('implement', 'code-review'), ('clear-human-editor', 'unslop')]:
            self.assertIn(helper, skills[parent]['required'])
        for root in skills:
            def visit(name, path):
                self.assertNotIn(name, path)
                for dep in skills[name]['required']:
                    visit(dep, path+[name])
            visit(root, [])

    def test_retro_contract(self):
        body = read(PACKAGES['retro'] / 'SKILL.md')
        for text in ['Efficiency', 'Authority', 'Skills', 'Results', 'confirmed defect',
                     'risk', 'improvement', 'verified outcome', 'comparable baseline']:
            self.assertIn(text, body)



if __name__ == '__main__':
    unittest.main()

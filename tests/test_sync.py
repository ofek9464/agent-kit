import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from gemini_sync import sync, restore


class SyncTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.home, self.kit = root/'user', root/'kit'
        self.source = self.kit/'skills/approved/sample/SKILL.md'
        self.rules = self.kit/'rules/gemini/GEMINI.md'
        self.dest = self.home/'.gemini/config/skills/sample/SKILL.md'
        self.extra = self.source.with_name('helper.md')
        for path in (self.source, self.rules, self.extra):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('initial')

    def run_sync(self, **kw):
        return sync(self.kit, self.home, **kw)

    def test_alternate_spelling_of_kit_root(self):
        # Normalizing the root must not turn a relative or Windows short path into a link.
        self.kit = self.kit / 'skills' / '..'
        self.assertFalse(self.run_sync()[0])
        self.assertEqual(self.dest.read_text(), 'initial')

    def test_preview_and_restore(self):
        self.run_sync(preview=True)
        self.assertFalse(self.home.exists())
        self.run_sync()
        self.source.write_text('v2')
        self.run_sync(preview=True)
        self.assertEqual(self.dest.read_text(), 'initial')
        conflicts, backup = self.run_sync()
        self.assertFalse(conflicts)
        self.assertEqual(self.dest.read_text(), 'v2')
        restore(self.home, backup)
        self.assertEqual(self.dest.read_text(), 'initial')
        self.assertFalse(self.run_sync()[0])

    def test_local_edit_survives_repeated_sync_and_other_files_update(self):
        self.run_sync()
        self.dest.write_text('custom')
        self.source.write_text('v2')
        self.extra.write_text('updated')
        for _ in range(2):
            self.assertTrue(self.run_sync()[0])
            self.assertEqual(self.dest.read_text(), 'custom')
            self.assertEqual(self.dest.with_name('helper.md').read_text(), 'updated')

    def test_unknown_first_copy(self):
        self.dest.parent.mkdir(parents=True)
        self.dest.write_text('untracked local')
        self.assertTrue(self.run_sync()[0])
        self.assertEqual(self.dest.read_text(), 'untracked local')

    def test_restore_respects_later_edits(self):
        self.run_sync()
        self.source.write_text('second')
        _, backup = self.run_sync()
        self.dest.write_text('new user work')
        with self.assertRaises(ValueError):
            restore(self.home, backup)
        self.assertEqual(self.dest.read_text(), 'new user work')

    def test_deleted_file_is_preserved(self):
        self.run_sync()
        self.dest.unlink()
        self.assertTrue(self.run_sync()[0])
        self.assertFalse(self.dest.exists())

    def test_local_rule_edits_and_custom_preamble(self):
        self.run_sync()
        rules = self.home/'.gemini/GEMINI.md'
        rules.write_text('private\n'+rules.read_text())
        self.rules.write_text('v2')
        self.assertFalse(self.run_sync()[0])
        self.assertTrue(rules.read_text().startswith('private\n'))
        rules.write_text(rules.read_text().replace('v2', 'my rules'))
        self.assertTrue(self.run_sync()[0])
        self.assertIn('my rules', rules.read_text())

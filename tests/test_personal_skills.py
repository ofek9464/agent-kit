import importlib.util
import unittest
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "scripts/update_personal_skills.py"
spec = importlib.util.spec_from_file_location("personal", source)
personal = importlib.util.module_from_spec(spec)
spec.loader.exec_module(personal)


class PersonalSkills(unittest.TestCase):
    def test_quote_description_once(self):
        raw = "description: Use the codebase knowledge graph for structural code queries. Triggers on: explore"
        value = personal.adjust("codebase-memory", raw)
        self.assertIn('description: "Use', value)
        self.assertEqual(personal.adjust("codebase-memory", value), value)

    def test_scope_and_helper(self):
        for name in personal.RUFLO:
            raw = f"---\nname: {name}\ndescription: >\n  old\n---\n## When to Trigger\n3+ files\n## Commands\n.agents/scripts/helper.sh"
            value = personal.adjust(name, raw)
            self.assertIn("./helper.sh", value)
            self.assertNotIn("3+ files", value)
            self.assertEqual(personal.adjust(name, value), value)

    def test_preserve_unrelated_content(self):
        self.assertEqual(personal.adjust("gh-fix-ci", "custom version"), "custom version")

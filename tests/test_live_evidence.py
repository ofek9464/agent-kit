import unittest
from live_skills import evidence, PACKAGES


def result(output, code=0):
    return {'type':'item.completed', 'item':{'type':'command_execution',
            'command':'read fixture', 'aggregated_output':output, 'exit_code':code}}


class EvidenceTests(unittest.TestCase):
    def test_plan_or_failed_read_never_counts(self):
        doc = (PACKAGES/'retro/SKILL.md').read_text(encoding='utf-8')
        events = [result('name: retro\nI will read retro'), result(doc, 1),
                  {'type':'item.completed','item':{'type':'agent_message','text':doc}}]
        self.assertEqual(evidence(events)[0], [])

    def test_real_content_and_combined_reads(self):
        output = '\n'.join((PACKAGES/n/'SKILL.md').read_text(encoding='utf-8')
                           for n in ['grill-me','grilling'])
        self.assertEqual(evidence([result(output),result(output)])[0], ['grill-me','grilling'])

    def test_no_false_test_success_from_answer(self):
        self.assertEqual(evidence([result('Ran 10 tests\nOK')])[1], [])

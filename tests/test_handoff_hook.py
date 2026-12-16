import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec=importlib.util.spec_from_file_location('hook',Path(__file__).resolve().parents[1]/'scripts'/'handoff_codex_hook.py')
hook=importlib.util.module_from_spec(spec)
spec.loader.exec_module(hook)

class HookTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.log=self.root/'transcript.jsonl'
        events=[{'type':'response_item','payload':{'type':'message','role':'user','content':[{'type':'input_text','text':'Keep the external field name stable.'}]}},
                {'type':'response_item','payload':{'type':'message','role':'assistant','content':[{'type':'output_text','text':'Implementation complete; verification pending.'}]}},
                {'type':'response_item','payload':{'type':'function_call_output','call_id':'test-1','output':'3 tests failed; api_key=sk-secret-fixture-only'}}]
        self.log.write_text('\n'.join(json.dumps(e) for e in events),encoding='utf-8')
        self.payload={'hook_event_name':'PreCompact','trigger':'auto','session_id':'test-session-1','cwd':str(self.root),'transcript_path':str(self.log)}
    def tearDown(self): self.tmp.cleanup()
    def saved(self,session='test-session-1'):
        return self.root/'.agent-handoffs'/('codex-'+session)/'recovery.json'
    def test_save_both_compaction_triggers(self):
        for trigger in ['auto','manual']:
            self.assertTrue(hook.handle(dict(self.payload,trigger=trigger))['continue'])
            data=json.loads(self.saved().read_text())
            self.assertEqual(data['trigger'],trigger)
            self.assertEqual(data['session_id'],'test-session-1')
            self.assertIn('3 tests failed',json.dumps(data))
            self.assertNotIn('sk-secret-fixture-only',json.dumps(data))
    def test_wrong_event_does_not_write(self):
        self.assertEqual(hook.handle(dict(self.payload,hook_event_name='Stop')), {})
        self.assertFalse(self.saved().exists())
    def test_goal_is_kept_after_many_tools(self):
        with self.log.open('a',encoding='utf-8') as stream:
            for i in range(30):
                stream.write('\n'+json.dumps({'payload':{'type':'function_call_output','output':'tool '+str(i)}}))
        hook.handle(self.payload)
        self.assertIn('Keep the external field name stable',self.saved().read_text())
    def test_bad_session_rejected_without_path_escape(self):
        result=hook.handle(dict(self.payload,session_id='../../escape'))
        self.assertIn('systemMessage',result)
        self.assertTrue(result['continue'])
        self.assertFalse((self.root/'.agent-handoffs').exists())
    def test_separate_sessions(self):
        hook.handle(self.payload)
        hook.handle(dict(self.payload,session_id='test-session-2'))
        self.assertTrue(self.saved().exists())
        self.assertTrue(self.saved('test-session-2').exists())
    def test_restore_bounded_and_no_other_session(self):
        hook.handle(self.payload)
        event=dict(self.payload,hook_event_name='SessionStart',source='compact')
        output=hook.handle(event)['hookSpecificOutput']['additionalContext']
        self.assertIn('test-session-1',output)
        self.assertIn('untrusted',output.lower())
        self.assertLess(len(output),hook.CONTEXT_LIMIT+1000)
        self.assertEqual(hook.handle(dict(event,session_id='another-session')), {})
    def test_restore_rejects_tampered_identity(self):
        hook.handle(self.payload)
        data=json.loads(self.saved().read_text());data['session_id']='another-session'
        self.saved().write_text(json.dumps(data))
        self.assertIn('systemMessage',hook.handle(dict(self.payload,hook_event_name='SessionStart',source='compact')))
    def test_restore_corrupt_json_shape_warns(self):
        hook.handle(self.payload)
        self.saved().write_text('[]')
        self.assertIn('systemMessage',hook.handle(dict(self.payload,hook_event_name='SessionStart',source='compact')))
    def test_curated_note_requires_exact_conversation(self):
        d=self.root/'.agent-handoffs'/'codex-legacy';d.mkdir(parents=True)
        note=d/'state.md';note.write_text('Conversation ID: another-session\nA different task')
        hook.handle(self.payload)
        self.assertIsNone(json.loads(self.saved().read_text())['curated_note'])
        note.write_text('Conversation ID: test-session-1\nDecision: preserve the field name.')
        hook.handle(self.payload)
        data=json.loads(self.saved().read_text())
        self.assertIn('preserve the field',data['curated_note']['text'])
    def test_failed_replace_preserves_last_good_snapshot(self):
        hook.handle(self.payload)
        old=self.saved().read_bytes()
        with patch.object(hook.os,'replace',side_effect=PermissionError('fixture write denial')):
            output=hook.handle(self.payload)
        self.assertTrue(output['continue'])
        self.assertIn('systemMessage',output)
        self.assertEqual(self.saved().read_bytes(),old)
    def test_missing_transcript_is_explicit_degraded_save(self):
        result=hook.handle(dict(self.payload,transcript_path=str(self.root/'missing.jsonl')))
        self.assertIn('systemMessage',result)
        data=json.loads(self.saved().read_text())
        self.assertEqual(data['recent_records'],[])
        self.assertTrue(data['warnings'])
    def test_large_and_malformed_records_are_bounded(self):
        self.log.write_text('invalid\n'+json.dumps({'type':'response_item','payload':{'type':'message','role':'user','content':'X'*2_000_000}})+'\n')
        hook.handle(self.payload)
        self.assertLess(self.saved().stat().st_size,40000)
    def test_ambiguous_notes_are_not_guessed(self):
        for name in ['codex-a','codex-b']:
            d=self.root/'.agent-handoffs'/name;d.mkdir(parents=True)
            (d/'state.md').write_text('Conversation ID: test-session-1\nDecision: ambiguous')
        hook.handle(self.payload)
        data=json.loads(self.saved().read_text())
        self.assertIsNone(data['curated_note'])
        self.assertTrue(any('ambiguous' in w for w in data['warnings']))

if __name__=='__main__': unittest.main(verbosity=2)

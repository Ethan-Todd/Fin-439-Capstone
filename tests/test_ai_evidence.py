"""Development fixtures only: no live API calls and no actual student judgment."""
import io,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
import ai_review as ai
import engine
from test_finance import synthetic_review

class FakeResponse:
    status=200
    def __init__(self,raw,model='fixture-model'):self.body=json.dumps({'model':model,'choices':[{'message':{'content':raw}}]}).encode()
    def __enter__(self):return self
    def __exit__(self,*args):pass
    def read(self,n):return self.body[:n]

class AIEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.report=engine.build_report()
    def test_api_capture_exact_prompt_raw_and_guard_without_secret(self):
        raw=json.dumps(synthetic_review(self.report),indent=2)
        with tempfile.TemporaryDirectory() as d,patch.dict('os.environ',{'GENAI_API_KEY':'synthetic-secret-never-a-real-key','GENAI_MODEL':'fixture-model'}),patch('ai_review.request.urlopen',return_value=FakeResponse(raw)) as call:
            saved=ai.request_purdue(self.report,d)
            self.assertEqual(call.call_count,1)
            self.assertEqual(saved['raw_response'],raw);self.assertEqual(saved['prompt'],ai.make_prompt(self.report))
            self.assertEqual(saved['machine_validation']['status'],'PASS')
            text=(Path(d)/saved['saved_filename']).read_text()
            self.assertNotIn('synthetic-secret-never-a-real-key',text)
            self.assertNotIn('Authorization',text)
            self.assertEqual(json.loads(text)['returned_model'],'fixture-model')
    def test_failed_credentialed_attempt_retains_safe_error_and_manual_link(self):
        with tempfile.TemporaryDirectory() as d,patch.dict('os.environ',{'GENAI_API_KEY':'synthetic-secret-never-a-real-key','GENAI_MODEL':'fixture-model'}),patch('ai_review.request.urlopen',side_effect=HTTPError(ai.API_URL,401,'synthetic-secret-never-a-real-key',{},None)):
            with self.assertRaises(ai.PurdueRequestFailure) as caught:ai.request_purdue(self.report,d)
            failure=caught.exception.record
            self.assertEqual(failure['http_status'],401);self.assertEqual(failure['machine_validation']['status'],'NOT_RUN')
            self.assertNotIn('synthetic-secret-never-a-real-key',json.dumps(failure))
            manual=ai.save_manual_response(self.report,json.dumps(synthetic_review(self.report)),'fixture-model','Synthetic test time',failure,True,d)
            self.assertEqual(manual['api_failure_evidence'],failure['saved_filename'])
            self.assertEqual(manual['machine_validation']['status'],'PASS')
            self.assertEqual(len(list(Path(d).glob('*.json'))),2)
    def test_invalid_response_still_preserved(self):
        raw='This is deliberately invalid model JSON for a software test.'
        with tempfile.TemporaryDirectory() as d,patch.dict('os.environ',{'GENAI_API_KEY':'synthetic-secret-never-a-real-key','GENAI_MODEL':'fixture-model'}),patch('ai_review.request.urlopen',return_value=FakeResponse(raw)):
            saved=ai.request_purdue(self.report,d)
            self.assertEqual(saved['raw_response'],raw);self.assertEqual(saved['machine_validation']['status'],'FAIL')
    def test_credential_echo_suppressed(self):
        secret='synthetic-secret-never-a-real-key'
        with tempfile.TemporaryDirectory() as d,patch.dict('os.environ',{'GENAI_API_KEY':secret,'GENAI_MODEL':'fixture-model'}),patch('ai_review.request.urlopen',return_value=FakeResponse(secret)):
            with self.assertRaises(ai.PurdueRequestFailure) as caught:ai.request_purdue(self.report,d)
            self.assertIsNone(caught.exception.record['raw_response'])
            self.assertNotIn(secret,(Path(d)/caught.exception.record['saved_filename']).read_text())
    def test_human_reasoning_verbatim_and_original_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            raw=json.dumps(synthetic_review(self.report));doc=Path(d)/'validation.md';doc.write_text('# Test only\n')
            original=ai.archive_record({'route':'Purdue GenAI Studio API','status':'response_received','model':'fixture-model','raw_response':raw,'context_sha256':self.report['context_sha256']},d)
            before=(Path(d)/original['saved_filename']).read_bytes()
            reasoning='Synthetic test reasoning only. This is not the student’s assessment.'
            saved=ai.save_human_review(original,self.report,'rejected',reasoning,directory=d,doc_path=doc)
            self.assertEqual(saved['reasoning_verbatim'],reasoning);self.assertIn(reasoning,doc.read_text())
            self.assertFalse(saved['qualitative_gate_accepted'])
            self.assertEqual(before,(Path(d)/original['saved_filename']).read_bytes())
    def test_accepted_evidence_cannot_override_price_or_mandate(self):
        # Regenerate synthetic review per context: stale evidence never passes.
        cases=[('both qualify',180.,0.,True,'OPEN PAPER RESEARCH'),
               ('price fails',319.77,0.,True,'KEEP HD ON WATCH'),
               ('mandate fails',180.,.02,True,'KEEP HD ON WATCH'),
               ('analyst does not accept',180.,0.,False,'KEEP HD ON WATCH')]
        for name,price,cost,accept,expected in cases:
            with self.subTest(name=name):
                report=engine.build_report(price=price,cost=cost)
                raw=json.dumps(synthetic_review(report))
                approved=ai.accepted_review(raw,report,accept,'Synthetic development fixture; no student judgment is asserted.')
                decision=engine.decide(price,report['transfer'],report['portfolios']['85/15 paper reference'],approved)
                self.assertEqual(decision['action'],expected);self.assertEqual(decision['direct_HD_weight'],0.)

if __name__=='__main__':unittest.main()

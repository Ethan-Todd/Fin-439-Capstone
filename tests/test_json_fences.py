"""Parser-only compatibility; all substantive review checks remain mandatory."""
import json,unittest
from copy import deepcopy
import ai_review as ai
import engine
from test_finance import synthetic_review

class FenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=engine.build_report()
        cls.review=synthetic_review(cls.report)
    def test_plain_and_single_fence_same_result_raw_unchanged(self):
        raw=json.dumps(self.review)
        for wrapped in [raw,'```json\n'+raw+'\n```',' \n```JSON\r\n'+raw+'\r\n```\n ']:
            original=wrapped
            self.assertEqual(ai.validate_review(wrapped,self.report),self.review)
            self.assertEqual(wrapped,original)
    def test_prose_multiple_nested_wrong_language_and_broken_json_rejected(self):
        good='```json\n'+json.dumps(self.review)+'\n```'
        for raw in ['Here is the output:\n'+good,good+'\nExtra prose',good+'\n'+good,
                    '```json\n'+good+'\n```',good.replace('```json','```python'),
                    '```json\n{bad json}\n```',good[:-3]]:
            with self.subTest(raw=raw[:30]),self.assertRaises(ValueError):ai.validate_review(raw,self.report)
    def test_fence_does_not_bypass_existing_checks(self):
        for change in ['stale','quote','numeric','kpi','schema','assessment']:
            r=deepcopy(self.review)
            if change=='stale':r['context_sha256']='wrong'
            elif change=='quote':r['concerns'][0]['quote']='This quote is not present in the source.'
            elif change=='numeric':r['summary']='The portfolio will earn 99 percent annually.'
            elif change=='kpi':del r['proposed_kpi']['definition']
            elif change=='schema':r['unexpected']=True
            elif change=='assessment':r['assessment']='buy_now'
            with self.subTest(change=change),self.assertRaises(ValueError):
                ai.validate_review('```json\n'+json.dumps(r)+'\n```',self.report)

if __name__=='__main__':unittest.main()

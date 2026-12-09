import unittest
from streamlit.testing.v1 import AppTest
from pathlib import Path

class AppTests(unittest.TestCase):
    def test_default_and_mandate_failure_flow(self):
        app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=20).run()
        self.assertEqual(len(app.exception),0)
        text='\n'.join(x.value for x in app.markdown)
        self.assertIn('KEEP HD ON WATCH',text)
        self.assertIn('Direct HD weight',text)
        next(x for x in app.checkbox if x.label=='Use hypothetical HD price').check().run()
        next(x for x in app.number_input if x.label=='Hypothetical HD price (USD/share)').set_value(180.).run()
        next(x for x in app.number_input if x.label=='Additional annual ETF cost (basis points)').set_value(200).run()
        self.assertEqual(len(app.exception),0)
        text='\n'.join(x.value for x in app.markdown)
        self.assertIn('ETF paper reference fails mandate',text)
        self.assertIn('KEEP HD ON WATCH',text)
    def test_purdue_missing_configuration_fails_safely(self):
        from unittest.mock import patch
        import ai_review,engine
        with patch.dict('os.environ',{},clear=True):
            with self.assertRaisesRegex(ValueError,'No API call made'):ai_review.request_purdue(engine.build_report())

if __name__=='__main__':unittest.main()

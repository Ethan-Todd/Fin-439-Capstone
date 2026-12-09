"""Post-run checks only; never executes the locked runner."""
import json,unittest,math
from pathlib import Path
from streamlit.testing.v1 import AppTest
import engine,development_stress as stress

class PreRecordingTests(unittest.TestCase):
    def test_stress_known_answers_and_cost(self):
        self.assertAlmostEqual(stress.one_year_stress(0,-.35)['net_scenario_return'],-.0525)
        self.assertAlmostEqual(stress.one_year_stress(-.01,-.35)['net_scenario_return'],-.061)
        self.assertAlmostEqual(stress.one_year_stress(0,-.35,.002)['loss_on_initial_100000_usd'],5450)
        for bad in [float('nan'),-1.01,True]:
            with self.assertRaises(ValueError):stress.one_year_stress(bad,-.35)
        with self.assertRaises(ValueError):stress.one_year_stress(0,-.35,-.01)
    def test_current_text_and_inputs_update(self):
        app=AppTest.from_file(str(engine.ROOT/'app.py'),default_timeout=20).run()
        self.assertFalse(app.exception)
        initial=next(m.value for m in app.metric if m.label=='Proposed paper-review ceiling')
        next(s for s in app.slider if s.label=='DCF WACC shift (percentage points)').set_value(1.).run()
        changed=next(m.value for m in app.metric if m.label=='Proposed paper-review ceiling')
        self.assertNotEqual(initial,changed)
        current=engine.build_report(wacc_shift=.01)['decision']['review_ceiling']
        text='\n'.join(m.value for m in app.markdown)
        self.assertIn(f'current ceiling of ${current:.4f}',text)
        self.assertNotIn('unrounded $187.8381 ceiling',text)
        next(c for c in app.checkbox if c.label=='Use hypothetical HD price').check().run()
        next(n for n in app.number_input if n.label=='Hypothetical HD price (USD/share)').set_value(180.).run()
        next(n for n in app.number_input if n.label=='Additional annual ETF cost (basis points)').set_value(200).run()
        text='\n'.join(m.value for m in app.markdown)
        self.assertIn('ETF paper reference fails mandate',text)
        self.assertIn('**200 bp**',text)
        next(c for c in app.checkbox if c.label=='Use last 36 completed monthly returns').check().run()
        self.assertTrue(any('**36 returns**' in m.value for m in app.markdown))
        self.assertFalse(app.exception)
    def test_saved_review_order_uses_recorded_time(self):
        import ai_review
        responses=[r for r in ai_review.saved_records() if r.get('status')=='response_received']
        self.assertEqual(responses[0]['saved_filename'],'review-14b6e5e53480422b9cf89ead69f193d9.json')
    def test_original_evidence_hashes(self):
        import hashlib
        p=engine.ROOT/'outputs/submission-evidence-preservation.json'
        for name,digest in json.loads(p.read_text())['unchanged_sha256'].items():
            self.assertEqual(hashlib.sha256((engine.ROOT/name).read_bytes()).hexdigest(),digest,name)

if __name__=='__main__':unittest.main()

"""Post-run development checks only. Never invokes the locked runner."""
import ast,io,json,unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
import committee_analysis as c
import engine
from vendor import hd_model as hd,portfolio as pf

class CommitteeTests(unittest.TestCase):
    def test_reused_solver_unchanged(self):
        def function(path):
            tree=ast.parse(Path(path).read_text())
            return ast.dump(next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='solve_growth_shift'))
        self.assertEqual(function('vendor/reverse_dcf.py'),function('evidence/project1/part3_analysis.py'))
    def test_reprices_and_changes_only_growth(self):
        r=c.reverse_dcf();self.assertEqual(r['status'],'solved')
        inp=c.scenario_inputs('Base');original=deepcopy(inp)
        shifted=deepcopy(inp);shifted['growth']=r['implied_growth_path']
        forecast=hd.run_forecast(shifted)
        value=hd.value_fcff(forecast['FCFF'],inp['wacc'],inp['terminal_growth'])
        self.assertLessEqual(abs(value['value_per_share']-319.77),r['price_tolerance_usd'])
        self.assertEqual(inp,original)
        for key in inp:
            if key!='growth':self.assertEqual(inp[key],shifted[key])
        for old,new in zip(inp['growth'],shifted['growth']):self.assertAlmostEqual(new-old,r['shift_percentage_points']/100)
    def test_no_bracket_and_invalid_range(self):
        r=c.reverse_dcf(lower=-.01,upper=.01)
        self.assertIsNone(r['implied_growth_path']);self.assertIsNone(r['repriced_value'])
        self.assertEqual(len(r['endpoint_prices']),2)
        self.assertGreater(319.77,max(r['endpoint_prices']))
        for lo,hi in [(1,0),(-2,.1),(float('nan'),.1)]:
            with self.assertRaises(ValueError):c.reverse_dcf(lower=lo,upper=hi)
    def test_cost_boundary_both_windows(self):
        text,_=engine.historical_prices()
        for name,row in c.cost_headroom().items():
            sleeves,corr=pf.estimate_from_price_csv(io.StringIO(text),last_36=row['sample_returns']==36)
            threshold=row['cost_headroom_bps']/10000
            for delta,verdict in [(-.000001,'PASS'),(0,'PASS'),(.000001,'FAIL')]:
                result=engine.evaluate(engine.REFERENCE,sleeves,corr,threshold+delta)
                self.assertEqual(result['verdict'],verdict,name)
            self.assertAlmostEqual(threshold,row['gross_estimated_return']-.05)
    def test_zero_cost_shortfall(self):
        # Synthetic estimate below target tests presentation branch, not a historical result.
        row=c.cost_headroom_row(.049,36)
        self.assertEqual(row['zero_cost_verdict'],'FAIL')
        self.assertAlmostEqual(row['zero_cost_shortfall_bps'],10)
        self.assertEqual(row['cost_headroom_bps'],0)
        self.assertIsNone(row['cost_threshold_bps'])
    def test_committee_panels(self):
        app=AppTest.from_file(str(engine.ROOT/'app.py'),default_timeout=20).run()
        self.assertFalse(app.exception)
        titles=[x.value for x in app.subheader]
        self.assertIn('What would change the decision?',titles)
        self.assertTrue(any('System verdict: DEFER' in x.value for x in app.markdown))
        self.assertIn('Reverse DCF — historical $319.77 price',titles)
        self.assertIn('ETF annual cost headroom — fixed 85% SGOV / 15% VOO',titles)
        self.assertTrue(any('KEEP HD ON WATCH' in x.value for x in app.markdown))
        # Exercise no-root rendering without a new financial/locked run.
        no_root=c.build_diagnostics();no_root['reverse_dcf']=c.reverse_dcf(lower=-.01,upper=.01)
        with patch('committee_analysis.build_diagnostics',return_value=no_root):
            app=AppTest.from_file(str(engine.ROOT/'app.py'),default_timeout=20).run()
            self.assertFalse(app.exception)
            self.assertTrue(any('No solution in the tested range' in x.value for x in app.warning))

if __name__=='__main__':unittest.main()

import csv,io,json,math,tempfile,unittest
from copy import deepcopy
from pathlib import Path
import numpy as np
import engine as e
import ai_review as ai
from vendor import portfolio as p,hd_model as h


def synthetic_review(report):
    cards=ai.evidence_cards(report)
    return {'context_sha256':report['context_sha256'],'assessment':'supports_review',
        'summary':'Paper review requires scrutiny of causal assumptions and model limitations.',
        'concerns':[{'source_id':key,'quote':cards[key]['text'],
                     'implication':'This limitation needs analyst challenge before relying on the price signal.'} for key in ['DOWNSIDE_CAUSE','UPSIDE_CAUSE']],
        'proposed_kpi':{'name':'Synthetic test indicator','definition':'A synthetic definition for testing the schema only.',
            'downside_expectation':'Synthetic downside expectation for software testing.',
            'upside_expectation':'Synthetic upside expectation for software testing.',
            'why_discriminates':'This fixture tests software and is not real financial evidence.',
            'limitation':'It is not a real model proposal or a student conclusion.'}}


class FinanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.report=e.build_report()
    def test_source_snapshots_and_transcription(self):
        e.verify_reused_files();self.assertLess(e.verify_yahoo_transcription()['max_absolute_rounding_error'],.00000051)
    def test_monthly_cutoff_and_shortfall(self):
        text,meta=e.historical_prices()
        self.assertEqual(meta['return_count'],59)
        self.assertEqual(meta['excluded_month_labels'],['2026-09-01'])
        self.assertEqual(list(csv.reader(io.StringIO(text)))[-1][0],'2026-08-01')
        with self.assertRaisesRegex(ValueError,'only 59'):e.historical_prices(require_returns=60)
    def test_independent_numpy_portfolio(self):
        text,_=e.historical_prices();rows=list(csv.reader(io.StringIO(text)))
        prices=np.array([[float(x) for x in r[1:]] for r in rows[1:]])
        ret=prices[1:]/prices[:-1]-1;w=np.array([.85,0,0,.15]);mu=ret.mean(axis=0)*12
        cov=np.cov(ret,rowvar=False,ddof=1)*12
        result=self.report['portfolios']['85/15 paper reference']
        self.assertAlmostEqual(float(w@mu),result['net_estimated_return'],places=12)
        self.assertAlmostEqual(float(np.sqrt(w@cov@w)),result['volatility'],places=12)
    def test_known_two_asset_risk(self):
        sleeves={'A':{'expected_return':.04,'volatility':.1},'B':{'expected_return':.08,'volatility':.2}}
        corr={'A':{'A':1.,'B':0.},'B':{'A':0.,'B':1.}}
        w={'A':.5,'B':.5}
        self.assertAlmostEqual(p.portfolio_expected_return(w,sleeves),.06)
        self.assertAlmostEqual(p.portfolio_volatility(w,p.build_covariance_matrix(sleeves,corr)),math.sqrt(.0125))
    def test_independent_dcf_and_bridge(self):
        value=self.report['corporate_cases']['Downside'];f=value['fcff_usd_millions'];r=value['wacc'];g=value['terminal_growth']
        ev=sum(x/(1+r)**(i+1) for i,x in enumerate(f))+f[-1]*(1+g)/(r-g)/(1+r)**5
        price=(ev-h.bridge_debt()+h.VALUATION['excess_cash'])/h.VALUATION['shares']
        self.assertAlmostEqual(price,value['value_per_share'],places=9)
        self.assertAlmostEqual(e.review_ceiling(e.transfer_downside(200)),170)
        self.assertAlmostEqual(h.value_fcff(f,r,g,debt=50000)['equity_value']-h.value_fcff(f,r,g,debt=51000)['equity_value'],1000)
    def test_operating_scenarios_and_balances(self):
        c=self.report['corporate_cases'];self.assertLess(c['Downside']['value_per_share'],c['Base']['value_per_share']);self.assertLess(c['Base']['value_per_share'],c['Upside']['value_per_share'])
        for v in c.values():self.assertLess(v['balance_gap_max'],1e-6);self.assertLess(v['cash_gap_max'],1e-6)
    def test_cross_component_mandate_veto(self):
        case=e.routine_cross_component()
        self.assertTrue(case['stressed']['price_qualifies']);self.assertEqual(case['stressed']['action'],'KEEP HD ON WATCH')
        self.assertEqual(case['control']['action'],'OPEN PAPER RESEARCH')
        self.assertEqual(case['stressed']['direct_HD_weight'],0)
    def test_all_gates_and_exact_boundary(self):
        payload=e.transfer_downside(200);ref=self.report['portfolios']['85/15 paper reference']
        self.assertEqual(e.decide(170,payload,ref,True)['action'],'OPEN PAPER RESEARCH')
        self.assertEqual(e.decide(170.01,payload,ref,True)['action'],'KEEP HD ON WATCH')
        self.assertEqual(e.decide(169,payload,ref,False)['action'],'KEEP HD ON WATCH')
        bad=deepcopy(ref);bad['reserve_weight']=.09
        self.assertFalse(e.decide(169,payload,bad,True)['mandate_passes'])
        bad=deepcopy(ref);bad['net_estimated_return']=.049
        self.assertFalse(e.decide(169,payload,bad,True)['mandate_passes'])
    def test_contract_mismatch(self):
        for key,value in [('issuer','LOW'),('unit','USD millions'),('decision_date','2026-10-01'),('diluted_shares_millions',995)]:
            data=deepcopy(self.report['transfer']);data[key]=value
            with self.assertRaises(ValueError):e.review_ceiling(data)
    def test_invalid_financial_inputs(self):
        for value in [float('nan'),float('inf'),-1,True]:
            with self.assertRaises(ValueError):e.decide(value,self.report['transfer'],self.report['portfolios']['85/15 paper reference'])
        with self.assertRaises(ValueError):e.build_report(cost=-.01)
        with self.assertRaises(ValueError):e.build_report(wacc_shift=float('nan'))
        self.assertIsNone(h.value_fcff([100]*5,.025,.025))
    def test_frequency_missing_and_insufficient_data(self):
        source=(e.ROOT/'data/etf_prices_original.csv').read_text().splitlines()
        for rows in [source[:15],source[:3]+source[4:]]:
            with tempfile.TemporaryDirectory() as d:
                path=Path(d)/'bad.csv';path.write_text('\n'.join(rows)+'\n')
                with self.assertRaises(ValueError):e.historical_prices(path)
    def test_bad_risk_matrix(self):
        sleeves={n:{'expected_return':.05,'volatility':.1} for n in 'ABC'}
        vals=[[1,.9,.9],[.9,1,-.9],[.9,-.9,1]]
        corr={a:{b:vals[i][j] for j,b in enumerate('ABC')} for i,a in enumerate('ABC')}
        with self.assertRaisesRegex(ValueError,'positive semidefinite'):p.validate_inputs(sleeves,corr)
        corr={a:{b:float(a==b) for b in 'ABC'} for a in 'ABC'};corr['A']['A']=.5
        with self.assertRaisesRegex(ValueError,'diagonal'):p.validate_inputs(sleeves,corr)
    def test_sensitivities_and_fixed_weights(self):
        stressed=e.build_report(return_shift=-.01,cost=.0025,wacc_shift=.01,growth_shift=-.01,last_36=True)
        self.assertLess(stressed['transfer']['value'],self.report['transfer']['value'])
        for n in self.report['portfolios']:
            self.assertEqual(stressed['portfolios'][n]['weights'],self.report['portfolios'][n]['weights'])
    def test_ai_missing_invalid_stale_unsupported_claim(self):
        for raw in ['', '{}', 'Not JSON']:
            with self.assertRaises(ValueError):ai.validate_review(raw,self.report)
        r=synthetic_review(self.report)
        self.assertTrue(ai.accepted_review(json.dumps(r),self.report,True,'I reviewed the causal interpretation against the supplied cards.'))
        self.assertFalse(ai.accepted_review(json.dumps(r),self.report,False,''))
        changed=e.build_report(price=180)
        with self.assertRaisesRegex(ValueError,'stale'):ai.validate_review(json.dumps(r),changed)
        r['concerns'][0]['quote']='This quotation was fabricated and is not in the source.'
        with self.assertRaisesRegex(ValueError,'does not match'):ai.validate_review(json.dumps(r),self.report)
        r=synthetic_review(self.report);r['summary']='Expected return is 99% and guaranteed.'
        with self.assertRaisesRegex(ValueError,'Numerical'):ai.validate_review(json.dumps(r),self.report)
    def test_ai_hold_cannot_advance(self):
        r=synthetic_review(self.report);r['assessment']='hold_review'
        self.assertFalse(ai.accepted_review(json.dumps(r),self.report,True,'The evidence still leaves an unresolved model concern.'))

if __name__=='__main__':unittest.main()

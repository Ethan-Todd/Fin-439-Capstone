"""Post-run committee diagnostics; does not change decision or AI context."""
from copy import deepcopy
import io,json,math
import engine
from vendor import hd_model as hd,portfolio as pf
from vendor.reverse_dcf import solve_growth_shift

PRICE_TOLERANCE=0.0001  # USD per diluted share; original Project 1 tolerance.


def scenario_inputs(name):
    spec=json.loads((engine.ROOT/'data/operating_scenarios.json').read_text())[name]
    inputs=deepcopy(hd.BASE_INPUTS)
    inputs.update(growth=[a+b for a,b in zip(spec['organic'],spec['acquisition'])],
                  gross_margin=spec['gross_margin'],sga_gp=spec['sga_gp'],capex=spec['capex'])
    return inputs


def price_for_shift(inputs,shift):
    engine.finite(shift,'Uniform growth shift')
    changed=deepcopy(inputs)
    changed['growth']=[g+shift for g in inputs['growth']]
    if any(g<=-1 for g in changed['growth']):raise ValueError('Annual revenue growth must exceed -100%')
    value=hd.value_fcff(hd.run_forecast(changed)['FCFF'],changed['wacc'],changed['terminal_growth'])
    if value is None or not math.isfinite(value['value_per_share']):raise ValueError('Invalid reverse-DCF valuation')
    return value['value_per_share']


def reverse_dcf(target=319.77,lower=-.05,upper=.10):
    engine.finite(target,'Reverse DCF target',.01,10000)
    engine.finite(lower,'Lower shift');engine.finite(upper,'Upper shift')
    if lower>=upper:raise ValueError('Lower shift must be below upper shift')
    inputs=scenario_inputs('Base')
    endpoints=[price_for_shift(inputs,x) for x in [lower,upper]]
    shift,status=solve_growth_shift(inputs,target,lower,upper)
    repriced=None if shift is None else price_for_shift(inputs,shift)
    if repriced is not None and abs(repriced-target)>PRICE_TOLERANCE:
        raise ValueError('Reverse DCF did not converge within stated price tolerance')
    paths={name:scenario_inputs(name)['growth'] for name in ['Downside','Base','Upside']}
    implied=None if shift is None else [g+shift for g in inputs['growth']]
    return {'target_price':target,'anchor_scenario':'Base','status':status,
            'tested_shift_range_percentage_points':[lower*100,upper*100],
            'endpoint_prices':endpoints,'shift_percentage_points':None if shift is None else shift*100,
            'implied_growth_path':implied,'original_growth_paths':paths,'years':list(hd.YEARS),
            'repriced_value':repriced,'absolute_price_error':None if repriced is None else abs(repriced-target),
            'price_tolerance_usd':PRICE_TOLERANCE,'fixed_wacc':inputs['wacc'],
            'fixed_terminal_growth':inputs['terminal_growth'],
            'fixed_assumptions':'Base margins, SG&A ratios, capex, tax, working-capital conventions, financing and valuation bridge. Only explicit total revenue growth shifts; terminal growth is unchanged. Not a forecast or approval rule.'}


def cost_headroom_row(gross,count):
    engine.finite(gross,'Estimated gross return')
    signed=(gross-.05)*10000
    return {'sample_returns':count,'gross_estimated_return':gross,'target_return':.05,
            'cost_headroom_bps':max(0.,signed),'zero_cost_shortfall_bps':max(0.,-signed),
            'zero_cost_verdict':'PASS' if gross+1e-12>=.05 else 'FAIL',
            'cost_threshold_bps':signed if signed>=0 else None}


def cost_headroom():
    text,meta=engine.historical_prices()
    rows={}
    for label,short in [('Full eligible sample',False),('36-month sample',True)]:
        sleeves,corr=pf.estimate_from_price_csv(io.StringIO(text),last_36=short)
        value=engine.evaluate(engine.REFERENCE,sleeves,corr)
        rows[label]=cost_headroom_row(value['gross_estimated_return'],36 if short else meta['return_count'])
    return rows


def build_diagnostics():
    engine.verify_reused_files()
    return {'scope':'Post-run development diagnostics; not a rerun of the locked experiment',
            'reverse_dcf':reverse_dcf(),'etf_cost_headroom':cost_headroom(),
            'cost_convention':'Additional annual arithmetic-return deduction: net = historical gross estimate minus cost. Adjusted-price estimates already reflect fund expenses. No turnover, taxes or annual rebalancing simulated. Exact threshold meets 5%; greater cost fails (numerical tolerance 1e-12).'}

if __name__=='__main__':
    print(json.dumps(build_diagnostics(),indent=2,allow_nan=False))

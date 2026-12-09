"""Capstone integration. Routine analysis only; no locked experiment entry point."""
from copy import deepcopy
from datetime import date, datetime
from zoneinfo import ZoneInfo
from pathlib import Path
import calendar, csv, hashlib, io, json, math
from vendor import hd_model as hd, portfolio as pf

ROOT = Path(__file__).resolve().parent
DECISION_DATE = date(2026, 9, 1)
DECISION_CUTOFF = '2026-09-01 after US market close (date-level reconstruction, not intraday proof)'
REFERENCE = {'SGOV': .85, 'IEF': 0., 'LQD': 0., 'VOO': .15}
BENCHMARK = {'SGOV': 1., 'IEF': 0., 'LQD': 0., 'VOO': 0.}
MARGIN_OF_SAFETY = .15  # User-proposed policy, not a historical Lab 13 requirement.


def finite(value, name, minimum=None, maximum=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f'{name} must be a finite number')
    if minimum is not None and value < minimum or maximum is not None and value > maximum:
        raise ValueError(f'{name} outside permitted range')
    return value


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def verify_reused_files():
    manifest = json.loads((ROOT/'evidence/reuse-manifest.json').read_text())
    for entry in manifest['files']:
        if file_hash(ROOT/entry['destination']) != entry['sha256']:
            raise ValueError(f'Reused source differs from recorded snapshot: {entry["destination"]}')


def historical_prices(path=None, require_returns=None):
    path = path or ROOT/'data/etf_prices_original.csv'
    rows = list(csv.reader(io.StringIO(Path(path).read_text())))
    if not rows or rows[0] != ['date', *pf.UNIVERSE]:
        raise ValueError('Expected date,SGOV,IEF,LQD,VOO monthly CSV')
    # Validate full source, including order/frequency/missing/nonpositive values.
    pf.estimate_from_price_csv(path)
    keep, exclude = [], []
    for row in rows[1:]:
        if not row or not any(x.strip() for x in row): continue
        label = date.fromisoformat(row[0])
        if label.day != 1: raise ValueError('Monthly source labels must be first-of-month period labels')
        end = label.replace(day=calendar.monthrange(label.year,label.month)[1])
        # Even on month-end, do not assume the closing bar available before close.
        (keep if end < DECISION_DATE else exclude).append(row)
    if len(keep) < 37:
        raise ValueError('Need at least 37 completed monthly prices for the 36-return comparison')
    if require_returns is not None and len(keep)-1 < require_returns:
        raise ValueError(f'Requested {require_returns} returns; only {len(keep)-1} completed returns available by decision date')
    buf=io.StringIO();csv.writer(buf,lineterminator='\n').writerows([rows[0],*keep])
    return buf.getvalue(), {'cutoff':DECISION_CUTOFF,'first_month_label':keep[0][0],
        'last_complete_month_label':keep[-1][0],'last_complete_period_end':'2026-08-31',
        'price_count':len(keep),'return_count':len(keep)-1,'excluded_month_labels':[r[0] for r in exclude],
        'five_year_requirement_satisfied':len(keep)-1>=60,'original_sha256':file_hash(path),
        'filtered_sha256':hashlib.sha256(buf.getvalue().encode()).hexdigest(),
        'availability':'Period-complete reconstruction using later-retrieved adjusted prices; not a September 1 vintage archive.'}


def verify_yahoo_transcription():
    rows=list(csv.DictReader(io.StringIO((ROOT/'data/etf_prices_original.csv').read_text())))
    worst=0.
    for ticker in pf.UNIVERSE:
        raw=json.loads((ROOT/f'evidence/project2/price_sources/yahoo_{ticker}_monthly_2021-09_to_2026-09.json').read_text())['chart']['result'][0]
        if raw['meta']['symbol'] != ticker or raw['meta']['dataGranularity'] != '1mo':
            raise ValueError('Wrong source ticker or frequency')
        mapping={datetime.fromtimestamp(t,ZoneInfo('America/New_York')).date().isoformat():p for t,p in zip(raw['timestamp'],raw['indicators']['adjclose'][0]['adjclose'])}
        for row in rows:
            delta=abs(float(row[ticker])-mapping[row['date']]);worst=max(worst,delta)
            if delta>0.00000051:raise ValueError('CSV does not reconcile to retained adjusted closes')
    return {'rows':len(rows),'tickers':list(pf.UNIVERSE),'max_absolute_rounding_error':worst}


def valuation_cases(wacc_shift=0., growth_shift=0.):
    finite(wacc_shift,'WACC shift',-.03,.03);finite(growth_shift,'Revenue growth shift',-.03,.03)
    if not all(hd.near_zero(x) for x in hd.historical_checks().values()):
        raise ValueError('Corporate historical accounting reconciliation failed')
    if abs(hd.calculate_wacc()[0]-hd.BASE_INPUTS['wacc'])>1e-6:
        raise ValueError('Reused WACC does not reconcile')
    specs=json.loads((ROOT/'data/operating_scenarios.json').read_text());result={}
    for name,s in specs.items():
        inp=deepcopy(hd.BASE_INPUTS)
        inp.update(growth=[a+b+growth_shift for a,b in zip(s['organic'],s['acquisition'])],gross_margin=s['gross_margin'],sga_gp=s['sga_gp'],capex=s['capex'])
        forecast=hd.run_forecast(inp);wacc=inp['wacc']+wacc_shift
        finite(wacc,'WACC',0.,1.)
        value=hd.value_fcff(forecast['FCFF'],wacc,inp['terminal_growth'])
        if value is None or not math.isfinite(value['value_per_share']) or value['value_per_share']<=0:
            raise ValueError('DCF requires WACC above terminal growth and positive finite equity value/share')
        result[name]={**value,'fcff_usd_millions':forecast['FCFF'],'wacc':wacc,'terminal_growth':inp['terminal_growth'],
                      'scenario_cause':s['cause'],'balance_gap_max':max(abs(x) for x in forecast['Balance-sheet gap']),
                      'cash_gap_max':max(abs(x) for x in forecast['Cash-flow-to-cash gap'])}
    return result


def transfer_downside(value):
    return {'issuer':'HD','metric':'downside_dcf_per_diluted_share','unit':'USD/share',
            'decision_date':DECISION_DATE.isoformat(),'diluted_shares_millions':hd.VALUATION['shares'],'value':value}


def review_ceiling(payload):
    required={'issuer','metric','unit','decision_date','diluted_shares_millions','value'}
    if not isinstance(payload,dict) or set(payload)!=required or payload['issuer']!='HD' or payload['unit']!='USD/share' or payload['metric']!='downside_dcf_per_diluted_share' or payload['decision_date']!=DECISION_DATE.isoformat():
        raise ValueError('Corporate/investment interface rejects entity, date, metric or unit mismatch')
    finite(payload['value'],'Downside DCF per diluted share',0.000001)
    finite(payload['diluted_shares_millions'],'Diluted shares (millions)',0.000001)
    if payload['diluted_shares_millions'] != hd.VALUATION['shares']:raise ValueError('Inconsistent diluted-share denominator')
    return (1-MARGIN_OF_SAFETY)*payload['value']


def evaluate(weights,sleeves,corr,cost=0.):
    finite(cost,'Annual cost deduction',0.,.1)
    pf.validate_inputs(sleeves,corr);pf.validate_weights(weights,sleeves)
    gross=pf.portfolio_expected_return(weights,sleeves);net=gross-cost
    violations=[]
    if net+1e-12<.05:violations.append('Estimated annual return below 5%')
    if weights['SGOV']+1e-12<.1:violations.append('SGOV reserve below 10%')
    return {'weights':dict(weights),'gross_estimated_return':gross,'annual_cost':cost,'net_estimated_return':net,
        'volatility':pf.portfolio_volatility(weights,pf.build_covariance_matrix(sleeves,corr)),
        'reserve_weight':weights['SGOV'],'verdict':'FAIL' if violations else 'PASS','violated_rules':violations}


def decide(price,payload,portfolio,qualitative_accepted=False):
    finite(price,'HD observed/scenario price',.01,10000.)
    ceiling=review_ceiling(payload)
    # Recheck the material scalar fields rather than trusting a supplied PASS string.
    ret=finite(portfolio['net_estimated_return'],'ETF return')
    reserve=finite(portfolio['reserve_weight'],'SGOV reserve',0.,1.)
    qualified=price<=ceiling
    mandate=ret+1e-12>=.05 and reserve+1e-12>=.1 and portfolio['verdict']=='PASS'
    reasons=[]
    if not qualified:reasons.append('HD price exceeds proposed paper-review ceiling')
    if not mandate:reasons.append('ETF paper reference fails mandate')
    if qualitative_accepted is not True:reasons.append('Qualitative evidence review not accepted by analyst')
    return {'action':'OPEN PAPER RESEARCH' if not reasons else 'KEEP HD ON WATCH','direct_HD_weight':0.,
        'price_qualifies':qualified,'mandate_passes':mandate,'qualitative_accepted':qualitative_accepted is True,
        'review_ceiling':ceiling,'reasons':reasons,
        'meaning':'Paper research only; no HD purchase, no change to ETF reference, no live capital authorization.'}


def build_report(price=None,cost=0.,return_shift=0.,wacc_shift=0.,growth_shift=0.,last_36=False):
    verify_reused_files()
    finite(return_shift,'ETF estimate shift',-.1,.1)
    text,timing=historical_prices();sleeves,corr=pf.estimate_from_price_csv(io.StringIO(text),last_36=last_36)
    for s in sleeves.values():s['expected_return']+=return_shift
    portfolios={n:evaluate(w,sleeves,corr,cost) for n,w in {'85/15 paper reference':REFERENCE,'100% SGOV policy benchmark':BENCHMARK,'Equal weight':pf.equal_weights(sleeves)}.items()}
    # Freeze inverse-vol weights to eligible full sample, regardless of window controls.
    full,full_corr=pf.estimate_from_price_csv(io.StringIO(text))
    portfolios['Inverse volatility (fixed eligible full sample)']=evaluate(pf.inverse_volatility_weights(full),sleeves,corr,cost)
    cases=valuation_cases(wacc_shift,growth_shift);payload=transfer_downside(cases['Downside']['value_per_share'])
    actual_price=hd.VALUATION['price'] if price is None else price
    decision=decide(actual_price,payload,portfolios['85/15 paper reference'])
    short,short_corr=pf.estimate_from_price_csv(io.StringIO(text),last_36=True)
    opt_full=pf.find_lowest_risk_mix(full,full_corr,.05,{'SGOV'},.1)
    opt_short=pf.find_lowest_risk_mix(short,short_corr,.05,{'SGOV'},.1)
    delta=None if not opt_full or not opt_short else max(abs(opt_full['weights'][t]-opt_short['weights'][t]) for t in pf.UNIVERSE)
    report={'scope':'Routine AI-assisted historical reconstruction; NOT a Locked Changed-Input Record',
        'decision_date':DECISION_DATE.isoformat(),'cutoff':DECISION_CUTOFF,'data':timing,
        'sample_returns_used':36 if last_36 else timing['return_count'],'hd_price':actual_price,
        'price_basis':'Reused Project 1 September 1 close; source audit retained, exchange-quality archive incomplete' if price is None else 'Hypothetical user scenario, not observed historical price',
        'proposed_margin_of_safety':MARGIN_OF_SAFETY,'corporate_cases':cases,'transfer':payload,'portfolios':portfolios,
        'decision':decision,'controls':{'annual_cost':cost,'etf_return_shift':return_shift,'wacc_shift':wacc_shift,'operating_growth_shift':growth_shift,'last_36':last_36},
        'stability':{'full_eligible_optimum':opt_full,'last_36_optimum':opt_short,'largest_weight_change':delta,'passes_five_point_condition':delta is not None and delta<=.05+1e-12},
        'system_recommendation':'REVISE / DEFER approval for decision use; permit historical paper demonstration only',
        'limitations':['59 eligible monthly returns, not the mandate five years of 60 returns.',
            'Later-retrieved adjusted prices are not a frozen September 1 vintage; no historical point-in-time safety claim.',
            'The 85/15 reference and proposed policy are reused retrospectively, not proven to have been selected by September 1.',
            'Historical arithmetic estimates are not forecasts guaranteed to occur or realized portfolio performance. Annual rebalancing, turnover and taxes are not simulated.',
            'WACC beta/debt/tax proxies, dilution and excess cash remain provisional; original end-year five-period DCF convention retained, not a stub-period September valuation.',
            'No authenticated Purdue AI execution or manual-fallback evidence is supplied yet; no locked experiment has been run.',
            'VOO may include indirect HD exposure; direct HD weight remains zero, no look-through weight has been measured.']}
    report['context_sha256']=hashlib.sha256(json.dumps(report,sort_keys=True,allow_nan=False).encode()).hexdigest()
    return report


def routine_cross_component():
    report=build_report();payload=report['transfer'];ceiling=review_ceiling(payload)
    price=round(ceiling*.95,2)
    # Controlled, synthetic acceptance tests the other gate; NOT a real analyst attestation.
    good=decide(price,payload,report['portfolios']['85/15 paper reference'],True)
    stressed=build_report(price=price,cost=.02)
    blocked=decide(price,payload,stressed['portfolios']['85/15 paper reference'],True)
    assert good['action']=='OPEN PAPER RESEARCH'
    assert blocked['price_qualifies'] and not blocked['mandate_passes'] and blocked['action']=='KEEP HD ON WATCH'
    return {'scope':'Routine engineering test, not locked evidence or actual analyst approval',
        'qualitative_acceptance':'Synthetic True only to isolate the mandate gate',
        'price':price,'annual_cost_stress':.02,'control':good,'stressed':blocked,
        'stressed_reference':stressed['portfolios']['85/15 paper reference']}


def render(report):
    d=report['decision']; lines=['# Historical committee result','',report['scope'],'',f"Decision date: {report['cutoff']}",
        f"\n**Action: {d['action']}; direct HD weight 0%.**",f"\n**System: {report['system_recommendation']}**",
        f"\nHD price ${report['hd_price']:.2f}; downside DCF ${report['transfer']['value']:.4f}/diluted share; proposed 85% ceiling ${d['review_ceiling']:.4f}.",
        '\n15% margin of safety is the user-proposed policy assumption, not a sourced investment fact.',
        f"\nEligible data: {report['data']['price_count']} prices / {report['data']['return_count']} returns; excluded {report['data']['excluded_month_labels']}.",
        '\n| Comparison | Estimated annual return | Annualized volatility | Reserve | Verdict |','|---|---:|---:|---:|---|']
    for name,p in report['portfolios'].items():lines.append(f"| {name} | {p['net_estimated_return']:.4%} | {p['volatility']:.4%} | {p['reserve_weight']:.0%} | {p['verdict']}: {'; '.join(p['violated_rules']) or 'return/reserve rules'} |")
    lines+=['','## Limitations','']+['- '+x for x in report['limitations']]
    return '\n'.join(lines)+'\n'


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');args=parser.parse_args()
    report=build_report()
    if args.write:
        (ROOT/'outputs').mkdir(exist_ok=True)
        (ROOT/'outputs/historical-analysis.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
        (ROOT/'outputs/historical-analysis.md').write_text(render(report))
        (ROOT/'outputs/cross-component-test.json').write_text(json.dumps(routine_cross_component(),indent=2,allow_nan=False)+'\n')
        (ROOT/'outputs/source-reconciliation.json').write_text(json.dumps(verify_yahoo_transcription(),indent=2)+'\n')
        text,_=historical_prices();(ROOT/'outputs/eligible-monthly-prices.csv').write_text(text)
    print(render(report))

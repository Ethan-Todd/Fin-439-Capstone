"""Separate post-locked-run development stress, not a historical backtest."""
import json
import engine


def one_year_stress(sgov_return,voo_return,cost=0.):
    for name,value in [('SGOV total return',sgov_return),('VOO total return',voo_return)]:
        engine.finite(value,name,-1.,10.)
    engine.finite(cost,'Annual cost deduction',0.,.1)
    gross=engine.REFERENCE['SGOV']*sgov_return+engine.REFERENCE['VOO']*voo_return
    net=gross-cost
    return {'sgov_total_return':sgov_return,'voo_total_return':voo_return,'annual_cost':cost,
            'gross_scenario_return':gross,'net_scenario_return':net,
            'loss_on_initial_100000_usd':max(0.,-net)*100000}


def build_stress(cost=0.):
    scenarios={name:one_year_stress(s,v,cost) for name,s,v in [
        ('Equity shock: -20%; SGOV flat',0.,-.20),
        ('Equity shock: -35%; SGOV flat',0.,-.35),
        ('Equity shock: -50%; SGOV flat',0.,-.50),
        ('Joint shock: SGOV -1%; equities -35%',-.01,-.35)]}
    return {'scope':'Post-run development stress; separate from locked price case, cross-component test and allocation stability',
        'weights':engine.REFERENCE,'assumptions':'One-year hypothetical total returns including distributions; fixed initial 85/15 weights, no intra-year trades or rebalancing, no leverage, zero IEF/LQD/direct HD. Linear initial-weight return less annual cost; no taxes. $100,000 is an illustrative normalization, not an actual account.',
        'shock_origin':'Developer-selected diagnostic shocks, not historical observations, forecasts, probabilities or a new client mandate.',
        'limitation':'These scenarios are not maximum loss, VaR, drawdown paths or proof of capital preservation; SGOV is not risk-free. No decision gate or allocation is changed.',
        'scenarios':scenarios}

if __name__=='__main__':print(json.dumps(build_stress(),indent=2,allow_nan=False))

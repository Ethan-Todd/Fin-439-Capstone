# Post-run committee diagnostics

**Author and project owner: Ethan Todd.**

I used Codex for implementation, tests and documentation; the final analysis and decision are my responsibility. Educational analysis, not investment advice.

These are development additions after the locked price experiment. They do not rerun it or change its decision rules, prediction, attempt, result or reflection. `engine.py`, the guarded runner and the existing AI-review context remain unchanged. The committee panels use fixed historical inputs independently of sidebar controls.

## Reverse DCF

`vendor/reverse_dcf.py::solve_growth_shift` copies the Project 1 function from the retained `evidence/project1/part3_analysis.py` unchanged, adapting only imports to the existing vendored FCFF model. An AST test verifies function equality. `committee_analysis.py` adds input validation, endpoint reporting and a convergence check. The source model and original projects are untouched.

The anchor is the original **Base** scenario, consistent with Project 1's reverse DCF. The uniform shift applies to total organic-plus-acquisition revenue growth in each explicit year. Base margins, SG&A ratios, capex, tax and working-capital assumptions, WACC (8.1984346%), terminal growth (2.5%), debt/cash bridge and diluted shares stay fixed. Dollar operating outcomes change mechanically with sales. This is a conditional implied-growth calculation, not a forecast.

At $319.77, the solution is **+6.232748 percentage points**. The tested shift range is −5 to +10 percentage points, whose endpoint values are $176.473315 and $380.117908. The implied path reprices at $319.769952552; absolute error $0.000047448 is below the $0.0001/share tolerance. No bracketed solution is explicitly reported with both endpoints when applicable.

| Total revenue growth | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---:|---:|---:|---:|---:|
| Downside | 2.5% | 1.0% | 1.5% | 2.0% | 2.0% |
| Base | 3.5% | 2.5% | 2.5% | 2.5% | 2.5% |
| Upside | 4.5% | 3.5% | 3.0% | 3.0% | 3.0% |
| Implied (Base other assumptions) | 9.732748% | 8.732748% | 8.732748% | 8.732748% | 8.732748% |

## ETF annual cost headroom

For the unchanged 85% SGOV / 15% VOO reference, headroom in basis points is `(estimated gross annual return − 0.05) × 10,000`. A negative difference is reported as a zero-cost shortfall, with zero absorbable cost. These are additional annual return deductions; fund expenses already reflected in adjusted prices are not charged again. This does not simulate annual rebalancing, turnover or taxes.

| Sample | Estimated annual return at zero additional cost | Cost headroom | Zero-cost shortfall |
|---|---:|---:|---:|
| Full eligible (59 monthly returns) | 5.332329% | 33.232944 bp | 0 bp |
| Last 36 monthly returns | 6.814424% | 181.442376 bp | 0 bp |

The shorter-window result uses the same 85/15 reference, not the 95/5 optimized alternative reported in the existing stability analysis. At the exact cost threshold, return equals 5%; tests 0.01 bp below and above confirm PASS and FAIL respectively, using the original numerical tolerance of 1e-12. The reserve remains 85%. Passing these two rules does not imply suitability or system approval.

## Reproduction and verification

From the repository root with the README environment installed:

```bash
.venv/bin/python committee_analysis.py
.venv/bin/python -m unittest discover -s tests -p test_committee_analysis.py -v
```

These commands are routine post-run development only. Do not rerun `run_locked_price_test.py`.

- [Saved diagnostics](../outputs/post-run-committee-diagnostics.json).
- [Six new passing tests](../outputs/post-run-committee-tests.txt): exact solver reuse, independent repricing with held inputs, no-solution/invalid bracket, both cost thresholds, synthetic zero-cost shortfall, normal/no-root UI rendering.
- [15 finance regressions](../outputs/post-run-finance-regression.txt) and [two app regressions](../outputs/post-run-app-regression.txt), all passing.
- [Preserved-record verification](../outputs/post-run-upgrade-preservation.json).

The existing historical data-vintage, 59-versus-60-return, valuation-convention and allocation-stability limitations remain. Decision rules and the paper-only committee recommendation are unchanged.

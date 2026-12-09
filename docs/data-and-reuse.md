# Historical data and reuse audit

**Author and project owner: Ethan Todd.**

## Source inventory

The original repositories remain untouched. `evidence/reuse-manifest.json` records each copied file, source commit and SHA-256. Project 1's source working model differed from HEAD only by one leading blank line; the exact working bytes were copied and the difference disclosed. No pre-existing Capstone folder was found before creating this folder.

| Component | Source | Reused work | Capstone change |
|---|---|---|---|
| Corporate finance | https://github.com/Ethan-Todd/Project-1-HD | `home_depot_fcff_model.py`, operating cases from `part3_analysis.py`, source/audit docs | Model copied unchanged to `vendor/hd_model.py`; scenario dictionary extracted to JSON; add validated downside USD/diluted-share transfer |
| Investment | https://github.com/Ethan-Todd/FIN-439-Project-2 | `portfolio.py`, `prices.csv`, Yahoo responses, mandate | Engine copied unchanged to `vendor/portfolio.py`; filter incomplete months; hold paper reference/benchmark fixed |
| Integration | New capstone code | No old locked record reused as new evidence | Price × downside policy gate, ETF veto, qualitative review and tests |

Original script entry points that write Project 1 outputs are not executed. Scenarios are extracted as data and passed to the forecast function. Required core sources are hash-checked on each analysis run. `outputs/source-reconciliation.json` independently matches CSV values to the retained Yahoo adjusted-close fields within rounding tolerance.

## Decision-date boundary

The case is September 1, 2026 **after the US market close**, to make use of the inherited September 1 closing price. This date-level interpretation does not establish an exact release timestamp or intraday availability.

Yahoo `1mo` dates are monthly period labels, not daily closing timestamps. Therefore the row labelled September 1, 2026 contains a September monthly observation and cannot be included on September 1. The last complete monthly period is August 2026, labelled August 1. The retained file starts September 2021, leaving 60 prices / 59 returns through August 2026. An exact 60-return request raises an insufficient-window error; the displayed shorter historical reconstruction explicitly does not meet the five-year data-window requirement. No missing August 2021 observation is fabricated or silently padded.

The retained responses were verified in Project 2 in October, with later market metadata. Retrospectively adjusted prices can be revised; excluding future monthly bars is necessary but does not establish historical-vintage safety. This is not an investable backtest or proof of a decision actually made then. The October 31 FRED signal and September full-month return from Project 2 are not used.

## Corporate conventions and limits

Retained Project 1 audit documents identify FY2025 10-K filing March 18, 2026; Q2 10-Q filing August 25, 2026; balance sheet August 2; outstanding shares August 18; guidance August 18. These precede the case date. Those are inherited source-audit statements, not new independent retrievals of the SEC filings this turn. Their primary URLs remain in the copied source docs. The ERP workbook/page were retrieved October 19; a dated observation is not proof of possession on September 1.

Financial statements and FCFF are USD millions; divide equity USD millions by diluted shares in millions to obtain USD/share. The denominator is 999.689626 million: latest disclosed 997.689626 million outstanding plus a two-million award dilution proxy. WACC 8.1984% is provisional; beta is undated and debt cost/tax are effective proxies. Finance leases are included once in financing debt; operating lease costs remain in operating expenses. Excess cash addback is zero, an explicit convention. The original five year-end forecast cash flows and year-five terminal discount convention are retained, not a September stub-period revaluation.

The $319.77 case price is inherited from the Project 1 source audit, which reports third-party agreement but lacks a saved exchange-quality record. Scenario growth/margins are analyst assumptions, not factual outcomes. The 15% margin of safety and reuse of 85/15 as a historical paper reference are my current choices, not proven historical policies.

## Estimation and failure behavior

Monthly simple adjusted-price returns are annualized by arithmetic mean × 12; sample covariance × 12 and sample standard deviation × square-root 12. These are estimates, not realized portfolio-path performance. No annual-rebalancing, turnover, tax or drawdown simulation is claimed. Additional costs are hypothetical portfolio-level annual drags, not estimated implementation costs. Avoid double-counting expenses embedded in prices.

The new adapter validates entity, USD/share unit, decision date, metric and diluted-share denominator before the investment gate. Invalid prices, risk matrices, weights, monthly frequency, empty/insufficient data or invalid DCF boundaries fail clearly. Full-window and 36-return optimization are diagnostic only; they never replace the fixed 85/15 reference.

| Interface failure | Response |
|---|---|
| USD millions passed as USD/share | Reject transfer |
| Other issuer or later decision date | Reject transfer |
| Price qualifies but ETF mandate fails | Keep HD on watch |
| Valid-looking PASS string with return/reserve violation | Recheck scalars; block advancement |
| Stale or unsupported AI response | Reject review; analyst gate remains closed |

## Retrieval, availability and redistribution evidence

| Data | Observation / reporting label | Availability or retrieval evidence | Remaining gap |
|---|---|---|---|
| Yahoo ETF monthly adjusted prices | Monthly period starts; last included label 2026-08-01 represents August completed through 2026-08-31 | Retained JSON has provider chart metadata; inherited Project 2 narrative says verification October 22. Current hashes and date-by-date reconciliation verify retained bytes, not original acquisition time. | No independently logged original request/response acquisition timestamp; metadata market time is not a download timestamp. September vintage/revisions not established. |
| September 2026 ETF bar | Label 2026-09-01 | Explicitly excluded before estimation; full month was not complete at decision date | Removing the future period does not prove the remaining adjusted values were available then. |
| HD $319.77 | Inherited September 1, 2026 close | Project 1 audit identifies Yahoo and cross-check narrative | Saved exchange-quality timestamped close and independent original retrieval receipt absent. |
| Filing and ERP inputs | Period/filing dates retained in source audit | Source paths and hashes retained; ERP files explicitly downloaded October 19 | Filing release timing and later retrieval are different facts; no backdated possession claim. |

No saved file supplies a redistribution license for the Yahoo series or third-party workbook. Attribution and public download access are not evidence of permission to republish. The provider's [general terms](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html) and [market-data help page](https://help.yahoo.com/kb/finance-for-web/SLN2311.html) were attempted in this audit but were not accessible through the browsing tool; no legal conclusion is asserted. Community/privacy pages do not establish a historical-price redistribution license. I need the applicable provider permission/terms or an approved course distribution route before representing redistribution as cleared. The audit preserved existing evidence rather than deleting or relabelling it.

This project contains no new fetched price data from this audit. Later availability evidence, if obtained, must be recorded separately and cannot make the original case point-in-time safe retroactively.

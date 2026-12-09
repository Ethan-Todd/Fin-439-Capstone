OpenAI Codex assisted with reusing code, integration, tests and draft documentation. The student must review and own the final analysis and decision; no student approval is fabricated here.

Educational analysis, not investment advice.

# FIN 439 Capstone — HD historical paper-research gate

**Historical September 1, 2026 case, after US market close. Working paper system, not submission-ready or approved for capital deployment.** The current action is KEEP HD ON WATCH. The committee should REVISE / DEFER approval of the system for decision use while permitting historical paper validation.

One system connects Home Depot downside FCFF valuation to an investment review: `paper_review_ceiling = 0.85 × downside_DCF_per_diluted_share`. The **15% margin of safety is the student's current proposed policy assumption**, not a historical Lab 13 mandate or market fact. Price at/below that ceiling advances only if the fixed **85% SGOV / 15% VOO** paper reference passes 5% estimated annual return and 10% SGOV reserve, and the analyst accepts a checked qualitative review. Direct HD weight remains **zero** even when paper research opens. VOO may confer indirect HD exposure, not measured here.

## Clean start

Use **CPython 3.14** (fresh environment tested with 3.14.7). From this folder:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install --no-cache-dir -r requirements-lock.txt
python -m pip check
python -m unittest discover -s tests -v
python engine.py --write
python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502 --server.headless true --browser.gatherUsageStats false
```

Open http://127.0.0.1:8502 and leave the terminal running. Stop with Ctrl-C. If that port is occupied, select another port. No API key or external service is required to run calculations, view results or test the watch decision. Without qualitative evidence and analyst acceptance, the review gate stays closed. Installation requires internet; calculation and tests run offline. All paths resolve from this repository; the original projects are not runtime dependencies.

Visible output: [historical-analysis.md](outputs/historical-analysis.md), [machine-readable result](outputs/historical-analysis.json), [routine cross-component test](outputs/cross-component-test.json). Regeneration overwrites only routine capstone outputs. A separate [locked-price runner and instructions](docs/locked-price-instructions.md) are prepared but have not been executed; its human prediction remains blank.

## Use the app

1. View downside/base/upside DCF values, the downstream ceiling, comparison verdicts and current watch action.
2. Inspect the data cutoff: exclude the September 2026 monthly bar. The source holds 60 eligible prices / **59 returns**, not 60; do not silently claim a five-year sample. The reference passes the two numerical gates on that shorter reconstruction, not all adoption requirements.
3. For a routine demonstration, enable hypothetical HD price and set $180. At 200 basis points additional annual ETF cost, price qualifies but the ETF return gate fails. This is a disclosed engineering test, **not the designated locked experiment**.
4. Inspect the qualitative source cards. Request a Purdue response or use the documented manual protocol. Validate citations, then personally assess the argument. Controls changing the context invalidate stale responses and reset analyst acceptance.
5. Download the current numbers and, when genuinely available, the original qualitative-review record. Paper research is not an HD buy order or a change to ETF weights.

## Required generative-AI component

`ai_review.py::request_purdue` calls Purdue GenAI Studio to interpret causal risks and contradictions in the retained qualitative evidence; `validate_review` checks schema, context hash, exact quotations and numerical-claim exclusion. The app requires a valid review and explicit analyst acceptance before paper advancement. Mathematical results are calculated in Python, never accepted from AI.

The API is optional for running the demo but **an authentic AI execution and challenged/corrected output are required for the assignment**. They are not yet supplied. See [AI protocol](docs/ai-protocol.md). Do not call a missing credential an observed service outage. Synthetic tests are not a completed AI-output challenge.

## Reuse and historical limits

- Project 1: operating scenarios, linked forecast, FCFF/WACC calculation, enterprise-to-equity bridge, share estimate and September 1 HD price. [Exact file hashes and origin commits](evidence/reuse-manifest.json).
- Project 2: monthly estimation, covariance/risk validation, portfolio math, mandate rules, 85/15 reference and 100% SGOV benchmark. Equal weight and frozen inverse volatility remain separate comparisons. No original repo was edited.
- New capstone: explicit transfer contract, 85% downside ceiling, gated decision, cutoff filter, qualitative guard and cross-component tests. [Data/reuse audit](docs/data-and-reuse.md).
- The 85/15 choice and margin-of-safety policy are retrospectively applied to a historical case. Later downloads, provisional valuation inputs and revised adjusted prices prevent a claim of historical point-in-time safety. Annual rebalancing and realized performance are not simulated.
- Original Project 1 year-end discount timing is retained; no stub-period cash-flow valuation has been manufactured. The remaining sample, data-vintage, WACC and dilution limitations drive the system's defer recommendation.

## Repository map

| Path | Purpose |
|---|---|
| `app.py` | Streamlit committee workflow |
| `engine.py` | Date-filtered estimates, valuation adapter, interface and decision |
| `ai_review.py` | Purdue call, exact prompt, output guard and acceptance gate |
| `vendor/` | Byte-preserved reused finance engines |
| `data/` | Original ETF file and extracted Project 1 scenarios |
| `evidence/` | Source snapshots and reuse manifest |
| `tests/` | Known-answer, failure, integration, AI-guard and app tests |
| `outputs/` | Reproducible routine results and clean-run evidence |
| `docs/` | Memo, validation, AI protocol, data card and remaining human work |

## Completion boundary

[Decision memo](docs/decision-memo.md) and [validation record](docs/validation-and-ai-use.md) document actual results and gaps. Human-only work includes the new end-to-end AI-off locked prediction and experiment, final judgment, videos/transcripts and review of all disclosures. Follow [remaining steps](docs/remaining-work.md); do not reuse a past project prediction as new capstone history. Edition A/B are not submitted under the assignment provided. Capstone GitHub destination: [Fin-439-Capstone](https://github.com/Ethan-Todd/Fin-439-Capstone). The locked prediction remains blank; publication of this preparation is not a completed prediction record.

Post-run committee additions: [reverse DCF and ETF cost headroom](docs/post-run-committee-diagnostics.md), displayed with fixed historical assumptions. These diagnostics do not alter the decision gates or rerun the locked experiment.

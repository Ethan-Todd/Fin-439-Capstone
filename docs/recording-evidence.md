# Recording evidence board

**Author and project owner: Ethan Todd.**

A navigation aid, not new evidence. Original linked records remain authoritative. Use this one page as the evidence screen in Videos 1 and 2; enlarge browser text before recording. Do not execute any experiment from this page.

## 1. What I reused

| Project | Reused work | Capstone connection |
|---|---|---|
| Project 1 | HD operating scenarios, FCFF forecast, WACC, debt/cash/share bridge; reverse-DCF solver | Downside USD/diluted share passes into the price gate |
| Project 2 | ETF arithmetic estimates, covariance risk, weight validation, mandate checks and 85/15 paper reference | Return and reserve gates can veto research despite qualifying valuation |

[Reuse hashes and original commits](../evidence/reuse-manifest.json). [Reverse-DCF reuse and post-run tests](post-run-committee-diagnostics.md).

## 2. Failed Purdue request and exact prompt

Original request: [review-25a6…json](../evidence/ai/review-25a6fe62c19d4a02821a6dca1ae2bee0.json). Failure category: **NetworkOrTLSFailure**; HTTP status: **null**. No successful authenticated response is claimed. [Exact manual prompt](../evidence/ai/manual-prompt-14b6e5e53480422b9cf89ead69f193d9.txt) matches the failed request prompt. The retained scenario narratives are analyst assumptions, not issuer quotations.

## 3. Original manual Gemma response

Model recorded: **gemma4:26b-a4b**. Manual provenance is self-attested. [Original record](../evidence/ai/review-14b6e5e53480422b9cf89ead69f193d9.json), [raw text](../evidence/ai/gemma-response-14b6e5e53480422b9cf89ead69f193d9.txt).

Exact raw response, including original outer fences, shown below:

~~~~text
```json
{
  "context_sha256": "7c772d4f734ae5f23e204d8d28c1140183c5200dc96de4abc59479aca76f87cb",
  "assessment": "hold_review",
  "summary": "The research signal relies on price-based interpretations that are vulnerable to structural demand shifts and model sensitivity to WACC proxies, requiring qualitative validation of margin drivers.",
  "concerns": [
    {
      "source_id": "DOWNSIDE_CAUSE",
      "quote": "Housing affordability keeps big projects weak; fixed-cost deleverage and input costs pressure margins while committed capability spending continues.",
      "implication": "Demand weakness from affordability constraints creates a scenario where margin compression occurs despite high capability spending, potentially causing price-based signals to misinterpret fixed-cost pressures as temporary volatility rather than structural decline."
    },
    {
      "source_id": "UPSIDE_CAUSE",
      "quote": "Stronger project demand raises volume and utilization; acquisition integration and operating leverage improve margins while higher reinvestment supports growth.",
      "implication": "Positive price signals may actually reflect the benefits of operating leverage and utilization gains, but the analyst cannot distinguish if this is due to organic demand or transient integration effects without further qualitative evidence."
    }
  ],
  "proposed_kpi": {
    "name": "Operating Leverage Sensitivity Index",
    "definition": "A measure of the ratio between percentage change in operating income and percentage change in revenue, evaluated against stated capability spending levels.",
    "downside_expectation": "The index would show declining margins or stagnant operating income relative to revenue as fixed costs remain high amidst low utilization.",
    "upside_expectation": "The index would show accelerating operating income growth as volume increases and fixed-cost absorption improves.",
    "why_discriminates": "It differentiates whether price movements are driven by genuine demand-led utilization (upside) or are being masked by structural margin pressures from unabsorbed fixed costs (downside).",
    "limitation": "The index is constrained by the provisional nature of the WACC and the potential for diluted shares and tax proxies to skew the underlying income components."
  }
}
```
~~~~

## 4. Machine validation and my correction

Initial error: `AI response must be valid JSON without Markdown fences`.

[Separate revalidation](../evidence/ai/revalidation-14b6e5e53480422b9cf89ead69f193d9-20261208T161233378896Z.json): **PASS**, parser version 2. One outer JSON code block is permitted for parsing; original raw text is untouched. Checks cover required schema, exact source quotations, context hash and prohibited numerical claims. They do not establish semantic correctness or KPI usefulness. The original model assessment remains `hold_review`.

[Saved corrected judgment](../evidence/ai/review-0472fdf49e8b4adfbf9ad4f7cc69caf1.json), correction verbatim:

> In conjunction with comparable sales growth and operating margin use operating leverage ratio as an additional metric. When revenue growth is negligible, operating margin and comparable sales growth are more useful as operating leverage is likely to fluctuate greatly. Review management discussion of project pipeline, integration of acquisitions and input cost to understand changes in operating margin as demand could be similar but other costs may have increased. Neither WACC nor diluted shares are used in this ratio.

The saved judgment retains the earlier parser FAIL and `qualitative_gate_accepted: false`. [Separate reconciliation](../evidence/ai/judgment-reconciliation-2026-12-09.json) links the later PASS without rewriting history. My correction is evidence of challenge, not an automatic override of the hold.

## 5. Technical interface and decision gates

The following short excerpts correspond to `engine.py::review_ceiling`, `evaluate`, and `decide`:

```python
return (1-MARGIN_OF_SAFETY)*payload['value']
gross=pf.portfolio_expected_return(weights,sleeves);net=gross-cost
qualified=price<=ceiling
mandate=ret+1e-12>=.05 and reserve+1e-12>=.1 and portfolio['verdict']=='PASS'
```

`decide` collects reasons for failed price, mandate or qualitative acceptance. An empty reason list produces OPEN PAPER RESEARCH; otherwise KEEP HD ON WATCH. Direct HD weight is always zero. The interface checks entity HD, date, USD/share units and diluted-share denominator. [Source](../engine.py). The AI path is `ai_review.py::request_purdue` → `validate_review` → `accepted_review`, with `save_manual_response` for an actual-failure fallback. [Source](../ai_review.py).

## 6. Cross-component contradiction — development test

[Saved result](../outputs/cross-component-test.json): HD at **$178.45** qualifies. With synthetic qualitative acceptance and zero extra cost, the control opens research. With **200 bp** extra annual ETF cost, estimated return falls to **3.3323%** and the result is **KEEP HD ON WATCH**. Synthetic acceptance isolates the mandate veto and is not a real analyst approval.

## 7. Locked prediction, result and reflection

[Prediction at pre-run commit 95e352e](https://github.com/Ethan-Todd/Fin-439-Capstone/blob/95e352edffedaa14e5200832ebe87ed42bf0ec27/docs/locked-price-prediction.json). Recorded commit time: **17:06:56 UTC, December 9, 2026**. The runner checked the same remote hash before execution at **21:44:21 UTC**.

| Saved result | Before | After |
|---|---:|---:|
| HD price | $319.77 | $270 |
| Ceiling | $187.8381 | $187.8381 |
| Price gate | FAIL | FAIL |
| ETF mandate | PASS | PASS |
| Qualitative gate | Held closed | Held closed |
| Direct HD weight | 0% | 0% |
| Action | KEEP HD ON WATCH | KEEP HD ON WATCH |

[Attempt](../outputs/locked-price-attempt.json), [unaltered result](../outputs/locked-price-result.json), [my reflection](locked-price-reflection.json), [verification](../outputs/locked-price-verification.json). AI-off authorship/execution are self-attested. Codex transcription and timestamp provenance are disclosed. Reflection followed AI-assisted factual clarification. Stale nested no-run wording is superseded by the outer executed record, not erased.

## 8. Diagnostics added afterward

Reverse DCF and cost headroom were added in commit `f9f92f5`, after the locked result commit `828e8a4`. They are separate development checks, not part of the locked prediction. [Diagnostic evidence](post-run-committee-diagnostics.md). The current financial action is WATCH with zero direct HD; the single system verdict is DEFER.


## 9. Pre-recording additions and remaining comparison

The intended audience is my simulated buy-side investment committee; the date is September 1, 2026 after close and baseline additional annual ETF cost is 0 bp. [Separate hypothetical downside stress](../outputs/pre-recording-development-stress.json) shows −5.25% for SGOV 0% / VOO −35%, and −6.10% for SGOV −1% / VOO −35%, at fixed 85/15 and no additional costs. These are developer-selected assumed shocks, not historical outcomes, predictions or maximum loss.

[Two-system comparison](two-system-comparison.md) is still missing. A prepared exact prompt exists, but no two independent initial outputs and my paired assessment are claimed. [AI-use metadata](ai-use-register.md) distinguishes supported fields from missing ChatGPT/version/date history.

I used OpenAI Codex for coding, debugging, testing, and documentation, and Purdue GenAI Studio with Gemma for qualitative scenario review. The analysis and final decisions are mine.

This project is for educational purposes and is not investment advice.

**Author and project owner: Ethan Todd.**

# Committee decision memo — historical September 1, 2026

**My financial action: KEEP HD ON WATCH; direct HD weight 0%. My system verdict: DEFER approval for decision use.** I ask the committee to permit further historical paper validation, not live investment or ETF reallocation. This retrospective after-close case joins corporate valuation and an investment mandate; it is not proof that these policies or later-retrieved data were available then.

My audience is a **simulated buy-side investment committee**, not a newly claimed household client. My decision date is **September 1, 2026 after the US market close**. The baseline uses **0 bp additional annual ETF cost**; this is a stated convention, not an estimate of all-in implementation costs. Fund expenses embedded in adjusted prices are not charged again.

## Decision and financial basis

Home Depot's downside FCFF value is **$220.9860 per diluted share**. My proposed **15% margin of safety** creates a maximum paper-review price of **$187.8381**. The inherited historical price, **$319.77**, exceeds it. Even a qualifying price is insufficient: the **85% SGOV / 15% VOO** reference must pass 5% estimated annual return and 10% SGOV reserve, and I must accept valid current qualitative evidence. Paper research never authorizes a direct HD purchase.

The fixed reference estimates **5.3323% annual return**, **2.4706% volatility**, and 85% reserve over 59 eligible monthly returns. The **100% SGOV policy benchmark** estimates **3.7179%**, failing the return objective. Equal weight (4.2329%) and inverse volatility (3.5633%) also fail. These are historical arithmetic estimates, not realized portfolio performance or guaranteed forecasts.

Changing the estimation window moves the diagnostic optimum from 85/15 to 95/5: a ten-percentage-point change, exceeding the five-point stability condition. Therefore the reference remains a paper reference, not an allocation approved for capital. The available five-year calendar span yields 59 returns, not the required 60. Annual rebalancing, turnover and taxes are not simulated.

## Challenges and what they establish

**Locked price experiment:** my prediction was committed and pushed as `95e352e` before the recorded December 9 execution. Changing only HD price to **$270** left the action WATCH and direct weight zero. Price still failed, ETF checks passed, qualitative review was held closed and stability remained failed. [Original result](../outputs/locked-price-result.json) and [my reflection](locked-price-reflection.json) remain unchanged. AI-off authorship/execution are self-attested; AI-assisted transcription and reflection clarification are disclosed. This case does not test opening research across the price threshold.

**Separate cross-component test:** a qualifying $178.45 price with synthetic qualitative acceptance opens research at zero cost, but **200 bp** additional ETF costs reduce return to **3.3323%** and block advancement. [Saved test](../outputs/cross-component-test.json). Synthetic acceptance isolates software behavior, not my approval.

**Diagnostics added after the locked run:** the reused Project 1 reverse DCF requires a **+6.2327 percentage-point** uniform growth shift from Base to match $319.77: approximately **9.73% in 2026 and 8.73% in 2027–2030**. WACC, terminal growth and other Base assumptions are fixed; repricing error is below $0.0001/share. This implied-growth scenario is distinct from the downside-derived $187.84 research ceiling. The fixed 85/15 reference absorbs about **33 bp** of additional annual cost in the full eligible sample and **181 bp** over 36 months before falling below 5%. Neither estimate is a realized cost budget or a reason to select the more favorable window. At zero additional cost, a 50 bp haircut to the full-sample estimated return gives 4.8323% and fails; cost and estimate error share the same small buffer. [Diagnostics](post-run-committee-diagnostics.md).

**Actual AI challenge:** my Purdue request failed with a network/TLS category. A manual Gemma response was retained unchanged; its outer JSON fences initially failed parsing. A separate permissive-wrapper revalidation passed substantive machine checks. I retained operating leverage as a supplementary KPI, emphasized comparable sales and operating margin when revenue growth is small, and challenged the claim that WACC or diluted shares belong in that ratio. Exact quotations/schema/context checks cannot validate that judgment. Gemma's hold and the saved closed qualitative gate remain. [Evidence chain](validation-and-ai-use.md).

**Separate downside development check:** assuming one-year total returns of 0% for SGOV and −35% for VOO, fixed 85/15 produces −5.25% before additional costs; assuming SGOV −1% produces −6.10%. These explicit hypothetical shocks are not a forecast, maximum loss or observed drawdown. I do not use volatility as a downside bound. [Reproducible stress](../outputs/pre-recording-development-stress.json).

## Limits and reversal triggers

The system cannot establish future returns, suitability, maximum loss, historical possession of revised prices, exact valuation inputs or live execution feasibility. WACC, dilution, excess cash and the original five-period year-end convention remain qualified; no September stub valuation was invented. Indirect HD exposure through VOO is unmeasured.

**I would reverse my financial action** to OPEN PAPER RESEARCH only when the unrounded price ceiling and both ETF rules pass and valid current qualitative evidence is accepted. Return to WATCH if any gate fails or the downside evidence deteriorates. Direct HD weight stays zero.

**I would reconsider DEFER** only after a defensible complete data window and timing evidence, resolved valuation assumptions and qualitative hold, credible allocation stability or an explicitly justified policy revision, and independent cold-user reproduction. I would bring those results to committee for a fresh approval decision. I would halt on invalid inputs and reject decision use if material defects proved unrepairable.

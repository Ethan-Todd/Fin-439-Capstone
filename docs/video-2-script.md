I used OpenAI Codex for coding, debugging, testing, and documentation, and Purdue GenAI Studio with Gemma for qualitative scenario review. The analysis and final decisions are mine.

This project is for educational purposes and is not investment advice.

**Author and project owner: Ethan Todd.**

# Video 2 — Technical overview

**Recording script, not a transcript. Not yet recorded or verified against speech.**

About 5–6 minutes including scrolling; hard maximum 10:00.

**Before recording:** Start the app using the README command. Open two browser tabs only: (1) live app at `http://127.0.0.1:8502` with default controls, (2) GitHub-rendered `docs/recording-evidence.md` at section 5. Keep your face visible. Keep the script outside the capture. Do not run the locked command. Read the opening statements aloud on the live app.

### Screen 1 — live app: top metrics and corporate valuation

This is a Python and Streamlit application for a simulated buy-side committee using a historical September first, twenty twenty-six decision date. My baseline assumes zero additional annual ETF cost, not free implementation. The interface combines an operating valuation with an investment mandate. It does not authorize buying Home Depot.

The corporate engine starts with the reused operating scenarios and forecasts free cash flow to the firm. It discounts those cash flows and terminal value, then uses the debt, cash and diluted-share bridge to calculate value per share.

The downside result is about two hundred twenty-one dollars per diluted share. The capstone passes that value through a checked interface: issuer, date, units and share denominator must agree. My proposed fifteen-percent margin of safety turns it into a maximum paper-review price of about one hundred eighty-eight dollars.

At the inherited historical price of three hundred nineteen dollars and seventy-seven cents, the price gate fails.

### Screen 1 — scroll to ETF reference and fixed comparisons

The investment side uses completed monthly observations to estimate annual arithmetic returns and covariance-based risk. The fixed paper reference is eighty-five percent SGOV and fifteen percent VOO. Its estimated annual return is about five point three three percent, with eighty-five percent in the reserve asset.

It passes the five-percent return and ten-percent reserve rules. The all-SGOV policy benchmark fails the return rule. A numerical pass does not establish suitability, and these estimates are not realized portfolio performance.

The file provides fifty-nine monthly returns after the incomplete September bar is excluded. That is one short of sixty. A shorter-window comparison also fails our allocation-stability condition.

### Screen 1 — scroll past diagnostics to qualitative evidence review

The qualitative component sends scenario evidence to Purdue's model and validates the response. The historical request failed, so the saved manual Gemma response is used as evidence. A valid schema and matching quotations are necessary, but I still have to judge the interpretation and KPI.

The app will not advance on missing or stale evidence, a model hold, or absent my acceptance. My saved correction is evidence that I challenged the answer, not automatic permission to bypass the hold.

### Switch once to Screen 2 — evidence board, section 5

These excerpts show the integration. The ceiling is eighty-five percent of downside value. Net ETF return is the historical gross estimate minus an additional annual cost deduction. The decision collects failed gates. It opens paper research only when no gate fails, and direct HD weight remains zero in either outcome.

### Scroll to section 6: Cross-component contradiction

This saved development test isolates the mandate veto. At a hypothetical price of one hundred seventy-eight dollars and forty-five cents, valuation qualifies. The control uses synthetic qualitative acceptance and opens paper research at zero additional cost.

Adding two hundred basis points of annual ETF cost lowers estimated return to about three point three three percent. The system then keeps HD on watch, even though valuation still qualifies. Synthetic acceptance here tests software behavior; it is not my actual approval.

### Scroll to section 7: Locked prediction and result

The locked experiment is a separate record. Here is the link to my prediction in commit ninety-five-e-three-five-two-e, before execution. The recorded runner checked that same commit on GitHub before testing the price change from three hundred nineteen dollars and seventy-seven cents to two hundred seventy dollars.

The result stayed keep HD on watch. Price still failed, ETF checks passed, and the qualitative gate was held closed. My reflection is saved separately. The original result contains stale nested wording about no experiment having run; its outer record contains the actual execution and chronology.

### Scroll to section 8; finish

The reverse DCF and cost-headroom diagnostics were added after that run. They are development checks, not part of the locked prediction. Their tests verify repricing within a stated tolerance and the ETF verdict immediately below and above its cost threshold.

The system's current verdict is defer approval for decision use. The repository preserves what was tested, what was reused, and what remains uncertain, so another person can inspect the decision without relying on my narration.

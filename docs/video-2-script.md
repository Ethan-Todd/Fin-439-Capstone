I used OpenAI Codex for coding, debugging, testing, and documentation, and Purdue GenAI Studio with Gemma for qualitative scenario review. The analysis and final decisions are mine.

This project is for educational purposes and is not investment advice.

**Author and project owner: Ethan Todd.**

# Video 2 — Technical overview

**Recording script, not a transcript. Not yet recorded or verified against speech.**

**Target:** about 7 minutes at my speaking pace; hard maximum 10:00.

**Before recording:** Start the app with the README command. Open only the live app and GitHub-rendered `docs/recording-evidence.md` at section 5. Keep the script outside the capture, keep my face visible, and do not run the locked command. Read the opening statements aloud.

### Screen 1 — valuation and mandate

This Streamlit app joins a corporate valuation and an ETF mandate for a simulated buy-side committee deciding a historical September first, twenty twenty-six case. My baseline assumes zero additional annual ETF cost; that does not mean implementation is free.

The corporate engine reuses operating scenarios, forecasts FCFF, discounts explicit and terminal value, and bridges debt, cash and diluted shares. The downside value is about two hundred twenty-one dollars per diluted share. My proposed fifteen-percent margin of safety produces a paper-review ceiling of about one hundred eighty-eight dollars. The inherited HD price is three hundred nineteen dollars and seventy-seven cents, so the price gate fails.

The investment side uses completed monthly observations to estimate arithmetic annual returns and covariance-based risk. The fixed paper reference is eighty-five percent SGOV and fifteen percent VOO. It estimates about five point three three percent annual return, with an eighty-five-percent SGOV reserve, so it passes the five-percent return and ten-percent reserve rules. The all-SGOV policy benchmark estimates about three point seven two percent and fails the return rule. These are historical estimates, not realized performance. The usable sample has fifty-nine returns because the incomplete September bar is excluded.

### Scroll to qualitative evidence and decision logic

The qualitative component validates a response against the scenario cards, context hash and exact quotations. Because the authenticated request failed, the saved manual Gemma response is the evidence record. A valid schema is necessary, but I still have to judge the interpretation. My saved correction challenged the operating-leverage KPI, and the qualitative gate remains closed.

The decision logic requires all three conditions before opening paper research: HD price at or below the ceiling, the fixed ETF reference passing its numerical rules, and my acceptance of valid qualitative evidence. Direct HD weight remains zero.

### Scroll to the cross-component test

This development test uses a hypothetical HD price of one hundred seventy-eight dollars and forty-five cents, which passes valuation, and synthetic qualitative acceptance. At zero additional ETF cost, the gate opens. A two-hundred-basis-point annual cost shock lowers estimated return to about three point three three percent. The ETF mandate then fails and the decision stays watch. This confirms that a qualifying valuation cannot override a failed shared mandate.

### Scroll to locked record and diagnostics

The locked experiment is separate. My prediction was committed in commit `95e352ed` before the runner changed price from three hundred nineteen dollars and seventy-seven cents to two hundred seventy dollars. The result stayed watch: price failed, ETF checks passed, and qualitative acceptance stayed closed. I do not rerun it.

The reverse DCF and cost-headroom checks were added afterward. The reverse DCF asks what growth path would support the historical price under fixed assumptions. The cost-headroom check tests the fixed eighty-five-fifteen reference under two estimation windows. Neither changes the locked result.

### Finish on the decision screen

My current system verdict is defer approval for decision use. The repository shows the calculations, evidence boundaries, preserved records and remaining limitations so another reviewer can inspect the decision.

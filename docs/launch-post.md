I used OpenAI Codex for coding, debugging, testing, and documentation, and Purdue GenAI Studio with Gemma for qualitative scenario review. The analysis and final decisions are mine.

This project is for educational purposes and is not investment advice.

**Author and project owner: Ethan Todd.**

# One committee decision from two finance projects

A valuation can look precise while the decision it supports remains uncertain. My FIN 439 capstone connects Home Depot operating scenarios and a discounted cash flow model with an ETF investment mandate. The committee receives two recommendations: keep Home Depot on watch with zero direct weight, and defer approval of the system for decision use. Continued paper validation is appropriate; live investment is not the requested action.

This is a historical September 1, 2026 after-close reconstruction. I reused my earlier corporate-finance and investment projects instead of building an unrelated third system. Project 1 supplied the operating forecasts, free cash flow valuation and enterprise-to-equity bridge. Project 2 supplied monthly return estimation, portfolio risk calculations and mandate checks. The capstone makes those components exchange a material input, so a corporate valuation actually affects an investment workflow.

The link is the downside DCF value per diluted share. The model estimates approximately $220.99. Applying my proposed fifteen-percent margin of safety produces a paper-review ceiling near $187.84. That margin is a disclosed policy assumption, not an original course mandate or an empirically established optimum. At the inherited historical price of $319.77, Home Depot does not qualify for paper research. The ceiling is also not a buy recommendation.

Price is only one gate. The fixed paper reference, eighty-five percent SGOV and fifteen percent VOO, must meet a five-percent estimated annual return objective and a ten-percent minimum SGOV reserve. Valid current qualitative evidence must also receive my acceptance. Direct Home Depot weight stays zero even if research opens. A separate all-SGOV benchmark makes the opportunity cost visible: its estimated return is about 3.72 percent, below the objective despite its strong reserve position.

AI has a specific role inside this process. It interprets the causal differences between the operating scenarios and proposes a monitoring KPI. The actual Purdue API attempt failed with a network-or-TLS error category. I used the documented manual route and preserved the Gemma response. Its Markdown-wrapped JSON initially failed machine validation. A later parser adjustment accepted one outer JSON code block while preserving the original response and original failure record.

Machine validation checks structure, exact quotations and whether the response belongs to the current model context. It cannot establish that a KPI distinguishes the economic scenarios. My correction kept operating leverage as a supplementary measure, but emphasized comparable sales and operating margin when revenue growth is small. I also challenged Gemma's implication that WACC and diluted shares belong in that ratio. Neither does. Recording that critique did not erase the model's hold or silently approve qualitative evidence.

The locked changed-input exercise tested a different question. I supplied a prediction before changing the hypothetical HD price from $319.77 to $270. The prediction was committed and pushed before execution. The price still exceeded the paper-review ceiling, and the system kept HD on watch with zero direct weight. ETF checks passed; the qualitative gate was held closed. My later reflection is preserved separately. The record discloses AI-assisted transcription and clarification rather than claiming every step was AI-free.

After that run, I added two development diagnostics. A reverse DCF asks what revenue growth would support the historical $319.77 price under fixed Base assumptions. Reusing Project 1's solver implies about 9.73 percent growth in 2026 and 8.73 percent annually through 2030. That is distinct from the downside-derived review ceiling. The second diagnostic measures additional annual ETF cost headroom: about thirty-three basis points over the full eligible sample and one hundred eighty-one over thirty-six months. The difference demonstrates sensitivity, not permission to choose the more attractive estimate.

The limitations drive the system verdict. The available file yields fifty-nine completed monthly returns, not sixty. Adjusted prices were retrieved later, so I cannot establish a frozen historical information set. The diagnostic optimum changes by ten percentage points across windows, failing the five-point stability condition. Valuation conventions and inputs remain qualified. Historical estimates do not establish realized performance, maximum loss or suitability, and annual rebalancing, turnover and taxes are not simulated.

The recommendations can change, but only with evidence. Opening paper research requires a qualifying price, passing ETF rules and accepted current qualitative evidence; failure of any gate returns HD to watch. Reconsidering system approval requires defensible data timing, a complete window, resolved valuation and qualitative issues, credible stability and independent reproduction. The committee should review that evidence before changing the defer verdict. My main lesson is that integration is more than joining calculations: it is making the conditions for using their output explicit, testable and visible.

This is my draft; publishing is optional. I still need to review it before submission or publication.

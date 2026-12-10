I used OpenAI Codex for coding, debugging, testing, and documentation, and Purdue GenAI Studio with Gemma for qualitative scenario review. The analysis and final decisions are mine.

This project is for educational purposes and is not investment advice.

**Author and project owner: Ethan Todd.**

# Video 1 — How I built it with AI

**Recording script, not a transcript. Not yet recorded or verified against speech.**

**Target:** about 3 minutes at my speaking pace; hard maximum 6:00.

**Before recording:** Open GitHub-rendered `docs/recording-evidence.md` at section 1. Keep the script outside the recording and my face visible. Do not click an API or experiment button. Read the three opening statements above aloud.

### Show the reuse and integration section

I built this capstone for a simulated buy-side investment committee using a historical September first, twenty twenty-six case. I reused Project 1's Home Depot operating scenarios and FCFF valuation, and Project 2's ETF return, risk and mandate checks. I did not build an unrelated third system.

The integration passes downside value per diluted share into a paper-review ceiling. My proposed fifteen-percent margin of safety changes about two hundred twenty-one dollars of downside value into a ceiling of about one hundred eighty-eight dollars. The investment gate then checks the eighty-five-percent SGOV and fifteen-percent VOO reference, the ten-percent SGOV reserve, and qualitative evidence. Direct HD weight remains zero.

Codex helped me integrate code, debug failures and write tests. I remain responsible for the assumptions and recommendation.

### Scroll to the AI evidence section

I gave the generative-AI component a limited task: interpret the downside and upside scenario cards, quote them exactly, and propose one KPI that might distinguish them. The cards are analyst assumptions, not new issuer facts.

My Purdue API request failed with a saved network or TLS failure and no HTTP status. I do not claim a successful API answer. I then used the manual Gemma protocol and preserved the exact prompt and original response.

The first validator failed because the response was wrapped in a Markdown JSON fence. I changed the parser to allow one outer fence, saved a separate revalidation, and kept the original response and failure unchanged. The checks verified schema, context hash, exact quotations and prohibited numeric claims. They could not decide whether the KPI was financially useful.

Gemma proposed an operating-leverage KPI. I kept it as a supplementary idea, but I challenged the interpretation: an operating-leverage ratio can become unstable when revenue growth is near zero, and WACC and diluted shares do not belong inside that operating ratio. I would also review comparable demand, operating margin, acquisition integration and input costs.

The model's `hold_review` remained in force. A format PASS did not become investment approval. The required comparison with an independent second AI output is still a remaining evidence step.

### Finish on camera

My financial action is to keep HD on watch with zero direct HD weight. My system verdict is defer approval for decision use while I continue paper validation.

I used OpenAI Codex for coding, debugging, testing, and documentation, and Purdue GenAI Studio with Gemma for qualitative scenario review. The analysis and final decisions are mine.

This project is for educational purposes and is not investment advice.

**Author and project owner: Ethan Todd.**

# Video 1 — How I built it with AI

**Recording script, not a transcript. Not yet recorded or verified against speech.**

About 4–5 minutes including pauses; hard maximum 6:00.

**Before recording:** Open the GitHub-rendered `docs/recording-evidence.md` at section 1 in one browser tab. Use this page only; keep a small face-camera overlay visible without covering the evidence. Keep this script on a separate device or printed, outside the capture. Do not click any API or experiment button. Read the two opening statements above aloud before continuing. Section cues below are not spoken. Planned sequence is not a verified timestamp index.

### Show section 1: What I reused

My capstone joins two projects for a simulated buy-side investment committee, using a historical September first, twenty twenty-six case and zero additional annual ETF cost as the baseline. Project 1 gave me Home Depot's operating scenarios and free cash flow valuation. Project 2 gave me ETF return estimates, portfolio risk calculations and mandate checks. I reused that work rather than starting a third unrelated system.

The important connection is that the downside value per share becomes an input to the investment gate. The system applies my proposed fifteen-percent margin of safety, then checks the portfolio mandate and qualitative review before it can open paper research. Direct Home Depot weight stays zero.

Codex helped me integrate the code, debug failures and develop tests. That assistance did not replace my responsibility for the assumptions or recommendation.

### Scroll to section 2: Failed Purdue request and exact prompt

The generative-AI component had a narrower job. I asked it to interpret the downside and upside narratives, quote the supporting text and propose a KPI that could help distinguish the scenarios. Those narratives are retained analyst assumptions, not direct quotations from Home Depot management.

My actual Purdue API request failed. The saved category is network or TLS failure, and no HTTP status was captured. I cannot infer a more specific cause from that record or claim that the API returned a successful answer.

I then used the manual protocol with the same prompt and saved the original Gemma response. Its provenance is self-attested, and the exact prompt and response remain in the repository.

### Scroll through section 3: Original manual Gemma response

The recorded model is Gemma four, twenty-six B, A four B. Here is the original answer, including its Markdown wrapper. Gemma proposed operating leverage and interpreted the difference between the scenarios. I kept the original output even where I disagreed with it.

### Scroll to section 4: Machine validation and my correction

The first machine validation failed because the JSON was inside Markdown fences. The parser was changed to permit one outer JSON code block, and the separate revalidation passed. The raw response and original failure were not overwritten.

That pass checked the required structure, exact source quotations and whether the response matched the current context. It also screened numerical claims that the model was not supposed to make. Those checks cannot decide whether a proposed KPI is economically useful.

My correction was to keep operating leverage as a supplementary metric. When revenue growth is very small, the ratio can fluctuate greatly. I would also use comparable sales growth and operating margin, and examine management's discussion of project demand, acquisition integration and input costs.

I also challenged the suggestion that WACC or diluted share count belonged in the operating leverage ratio. Neither does. That was a financial judgment I had to make rather than accept the output because it looked structured.

The saved correction did not turn the model's hold into approval. The qualitative gate remains closed. The record even retains the earlier parser failure in my saved judgment, with a separate reconciliation linking it to the later pass.

The course also requires two independent system outputs on the same task. That paired comparison is still outstanding; my arithmetic tests and this one Gemma response do not substitute for it.

### Stay on section 4; finish on camera

The lesson for me is that AI output can pass a format check and still need substantive challenge. My financial action is to keep HD on watch with zero direct weight. My system verdict is defer approval for decision use while I continue paper validation and address the remaining evidence and stability limitations.

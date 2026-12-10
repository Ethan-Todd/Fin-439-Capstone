I used OpenAI Codex for coding, debugging, testing, and documentation, and Purdue GenAI Studio with Gemma for qualitative scenario review. The analysis and final decisions are mine.

This project is for educational purposes and is not investment advice.

**Author and project owner: Ethan Todd.**

# FIN 439 Capstone — Home Depot historical committee decision

**My financial action: KEEP HD ON WATCH, 0% direct HD weight. My system verdict: DEFER approval for decision use.** I recommend historical paper validation only. This is a retrospective September 1, 2026 after-close case, not a contemporaneously issued recommendation or a live trading system.

The corporate component passes downside FCFF value of **$220.9860 per diluted share** into a paper-review ceiling of **$187.8381**, using my proposed 15% margin of safety. At the inherited **$319.77** price, HD does not qualify. Opening paper research requires price at/below the ceiling, the fixed **85% SGOV / 15% VOO** reference passing the **5% estimated annual return / 10% SGOV reserve** rules, and accepted current qualitative evidence. Direct HD weight remains zero even when research opens. The separate policy benchmark is **100% SGOV**; it fails the return objective. These policy choices are disclosed retrospective choices, not invented original Lab 13 requirements.

My audience is a **simulated buy-side investment committee**, not a newly claimed household client. My decision date is **September 1, 2026 after the US market close**. The baseline uses **0 bp additional annual ETF cost**; this is a stated convention, not an estimate of all-in implementation costs. Fund expenses embedded in adjusted prices are not charged again.

## Clean start

Use **CPython 3.14**; the original clean environment used 3.14.7. Run from the repository root:

```bash
git clone https://github.com/Ethan-Todd/Fin-439-Capstone.git
cd Fin-439-Capstone
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip check
python -m unittest discover -s tests -v
python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502 --server.headless true --browser.gatherUsageStats false
```

Open http://127.0.0.1:8502 and leave Terminal running; stop with Ctrl-C. Choose another port if occupied. Installation requires internet. Routine calculations and tests run without credentials; originals are not runtime dependencies. The app includes retained AI evidence but does not automatically treat a saved critique as approval. No API request occurs unless you click the request button.

For recording, launch from your existing `FIN_439_Capstone` folder with `.venv/bin/python -m streamlit run app.py --server.port 8502`. Keep default controls and confirm the historical case price is $319.77. Read [recording preparation](docs/recording-guide.md).

## Evidence and chronology

- [Current visible committee summary](docs/committee-summary.md), [decision memo](docs/decision-memo.md), [validation and AI use](docs/validation-and-ai-use.md).
- [Actual API failure, manual response and correction](docs/validation-and-ai-use.md#verified-ai-evidence-chain--december-9-2026). Original Markdown-fenced response and failed parser verdict are preserved; separate revalidation passed. Machine checks do not establish KPI usefulness or override Gemma's `hold_review`.
- [Prediction committed before execution](https://github.com/Ethan-Todd/Fin-439-Capstone/blob/95e352edffedaa14e5200832ebe87ed42bf0ec27/docs/locked-price-prediction.json): **$319.77 → $270**. [Attempt](outputs/locked-price-attempt.json), [result](outputs/locked-price-result.json), [my reflection](docs/locked-price-reflection.json), [integrity verification](outputs/locked-price-verification.json). Both cases remain WATCH. Do not rerun the designated experiment. I supplied the prediction; AI-assisted transcription and timestamp provenance are disclosed.
- [Post-run reverse DCF and cost headroom](docs/post-run-committee-diagnostics.md): added after the locked run, not part of its prediction or result. Reverse DCF implies about 9.73% growth in 2026 and 8.73% in 2027–2030 under fixed Base assumptions; additional annual cost headroom is 33.23 bp over 59 returns and 181.44 bp over 36 returns.
- [Cross-component result](outputs/cross-component-test.json): a qualifying HD price plus a 200 bp ETF cost shock blocks paper review despite synthetic qualitative acceptance. This is a development test, not real approval.

Older frozen numerical reports retain build-time missing-evidence wording and a combined “REVISE / DEFER” label. Preserve them as history. The current single committee verdict is **DEFER**, and the outer locked result establishes actual execution; its nested “no locked experiment has run” line is stale.

## Architecture and reuse

Project 1 supplied the operating scenarios, forecast, FCFF/WACC and valuation bridge; its reverse-DCF solver is reused with an adapted import. Project 2 supplied ETF estimation, risk/weight checks and portfolio math. [Original hashes and commits](evidence/reuse-manifest.json), [data/reuse audit](docs/data-and-reuse.md). Original repositories are preserved.

`engine.py` transfers downside value and enforces gates. `committee_analysis.py` supplies fixed historical diagnostics independently of sidebar controls. `app.py` presents committee results. The load-bearing qualitative component is **`ai_review.py::request_purdue`**, with **`make_prompt`**, **`validate_review`**, **`save_manual_response`**, and **`accepted_review`** supporting exact prompts, manual fallback, guarded output and my acceptance. [AI protocol](docs/ai-protocol.md). Enter a key only via the hidden local prompt in `launch_with_purdue.py`; never put it in chat, files or Git. The actual network/TLS failure and manual Gemma evidence are preserved, not replaced by a fabricated API success.

## What would change the decisions?

**My financial action:** I would open paper research only when price qualifies, both ETF numerical rules pass, and I accept a valid current qualitative review. I would return to watch if any gate fails. No direct HD purchase is authorized.

**My system verdict:** I would reconsider DEFER only after defensible data timing and a full window, resolved valuation qualifications and qualitative hold, credible stability or an explicitly justified policy revision, and independent clean-user reproduction. Committee review is required; approval is not automatic. Unrepairable material errors would justify rejecting system use.

The sample has only 59 eligible returns, later-retrieved adjusted prices do not establish historical point-in-time safety, and the optimum shifts ten percentage points across windows, failing the five-point stability condition. Return and volatility are estimates, not realized performance; annual rebalancing, turnover and taxes are not simulated. VOO can contain indirect HD exposure.

## Submission package

[Manifest](submission-manifest.csv), [launch-post draft](docs/launch-post.md), [Video 1 script](docs/video-1-script.md), [Video 2 script](docs/video-2-script.md), [Video 3 script](docs/video-3-script.md). Scripts are not transcripts. Videos, actual durations, final timestamp indices, captions/transcripts and logged-out access checks remain pending. See [personal submission checklist](docs/remaining-work.md). Edition A/B are not submitted. Actual recordings/transcripts/access checks and the paired independent-AI comparison remain outstanding. A separate fresh-user report is not claimed and is optional supporting evidence.

Pre-recording evidence: [AI-use register](docs/ai-use-register.md), [two-system prompt/protocol](docs/two-system-comparison.md), [classmate quick start](docs/classmate-quick-start.md), [separate downside stress](outputs/pre-recording-development-stress.json). The baseline additional cost is 0 bp. These new development checks do not rerun or rewrite the locked record.

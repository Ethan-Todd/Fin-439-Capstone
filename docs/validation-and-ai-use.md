I used OpenAI Codex for coding, debugging, testing, and documentation, and Purdue GenAI Studio with Gemma for qualitative scenario review. The analysis and final decisions are mine.

This project is for educational purposes and is not investment advice.

**Author and project owner: Ethan Todd.**

# Capstone validation and AI use

<!-- AI_EVIDENCE_STATUS -->
Latest recorded AI evidence: original response and my judgment are linked in the most recent section containing my review below. Earlier build-time missing-evidence statements are historical. This does not certify the rest of the capstone or historical point-in-time safety.
<!-- /AI_EVIDENCE_STATUS -->

## Scope

Capstone validation includes routine development tests and a separately committed, executed locked price experiment with the my reflection linked below. Earlier preparation sections are retained as labelled history. The source projects are preserved. [Verification JSON](../outputs/verification.json) records actual execution, versions, file hashes, command results and durations; [test log](../outputs/test-results.txt) contains individual test outcomes. No claim of human cold-user testing is made.

## Highest-risk claims and checks

| Claim | Check/evidence | Boundary |
|---|---|---|
| Valuation flows into the investment decision with correct units | Independent DCF calculation and enterprise/equity bridge; $200/share fixture maps to $170 ceiling | Five annual periods retained; WACC and dilution provisional |
| ETF estimate and risk are correct | Independent NumPy monthly return/covariance calculation and a two-asset analytic known answer | Historical estimates, not a realized backtest |
| Only complete months enter the historical case | September bar excluded; 60 prices/59 returns; exact 60-return request rejected | Later downloads do not prove a historical vintage |
| Reuse is traceable | Hash-check copied snapshots; extracted scenario dictionary equals original; Yahoo values match CSV within rounding | Original price/filing audit limits preserved |
| Price qualification cannot bypass mandate | Synthetic accepted-review control at $178.45 opens paper research; 200 bp cost stress produces 3.3323% and blocks | Routine test, not real my acceptance or locked evidence |
| Components agree on entity/date/units | Reject wrong ticker, USD millions, future decision date and inconsistent dilution denominator | Validation cannot make a poor assumption economically valid |
| Qualitative review is constrained | Reject malformed JSON, unknown/misquoted evidence, stale context, numeric claims and hold assessments | Synthetic guard tests plus actual Gemma response and my correction linked below |
| App works | Streamlit AppTest covers default watch, hypothetical price and failed ETF gate; missing credentials fail safely | Actual credentialed attempt failed; manual fallback and my correction preserved below |
| Invalid inputs halt | Nonfinite/negative prices, costs, invalid risk matrices, nonmonthly/short data, terminal-growth boundary | Finite tests are not exhaustive assurance |

The source estimates are recomputed from 59 eligible returns; old Project 2 return/volatility values are not transplanted. Fixed benchmark and paper-reference weights never change with controls. The alternative 36-return window is a sensitivity, not a replacement selected to obtain a better answer.

## Sensitivity and stopping conditions

The app exposes operating-growth and WACC shifts, ETF estimate shifts, a 36-return window, hypothetical price and additional annual costs. Tests check monotonic valuation effects, fixed comparison weights and hard reserve/return gates. Inputs are explicitly hypothetical, not forecasts or new client rules. The actual cross-component stress is retained in [JSON](../outputs/cross-component-test.json). Window stability is recalculated in [analysis](../outputs/historical-analysis.json), with a ten-point shift and a failed five-point condition.

Halt on invalid data, interface or financial inputs. Keep on watch on a failed price, mandate or qualitative gate. Defer system adoption for the incomplete five-year sample, unresolved point-in-time evidence, stability failure, provisional valuation inputs, remaining AI-review hold. Passing a rule does not establish suitability.

## Cold installation and reproducibility

A separate `.venv` was created for this folder using Python 3.14.7, with no access to the old environments' site-packages. The first install attempt inside the restricted execution sandbox failed on PyPI DNS resolution; it did not demonstrate a package conflict. Retrying with network permission installed the pinned requirements. [Install log](../outputs/install-log.txt), [pip check](../outputs/pip-check.txt), test results and [verification record](../outputs/verification.json) preserve actual outcomes. The README Streamlit command started successfully after granting permission to bind localhost. Both `/` and `/_stcore/health` returned HTTP 200; [HTTP evidence](../outputs/http-health.json) records the checks. The initial 17 tests passed; the extended AI-evidence workflow now has 23 passing development tests, including credential exclusion, immutable raw-response capture, actual-failure metadata handling with mocked transport, verbatim judgment storage and all three advancement gates. Mocked requests are not real Purdue executions. The initial sandbox bind denial and PyPI DNS restriction were environment-permission failures, not application repairs.

README commands are the reproduction route. `python verify.py` reruns routine checks and replaces their logs. Numeric report equality is checked across repeated builds; timestamps and environment-specific paths in verification metadata naturally differ. The app's no-credential default deliberately remains watch pending qualitative review.

## Named AI use and evidence limits

| Tool | Date | Use | Validation/disposition |
|---|---|---|---|
| OpenAI Codex; exact model snapshot not exposed in this turn | December 7, 2026 | Inspect prior projects; implement adapter, UI, tests and docs | Independent arithmetic/NumPy checks, source hashes, failure tests, app tests; historical limitations explicitly retained |
| Purdue GenAI Studio / gemma4:26b-a4b | December 8–9, 2026 | Actual failed credentialed request, self-attested manual output and my correction | Original parser FAIL preserved; separate parser revalidation PASS; model hold and saved false gate remain |
| Earlier Project 1/2 AI use | See original project records | Reused forecast and portfolio code | Original history retained; no new claim of AI-free development |

Synthetic AI guard fixtures are authored engineering inputs, not actual model outputs. Schema and quotation membership do not prove semantic correctness. [AI protocol](ai-protocol.md) explains preservation of rejected outputs, manual failure evidence and my acceptance. The actual failure, manual response and my judgment now appear in the evidence chain below. Manual provenance remains self-attested.

## Locked Changed-Input Record — preparation history (superseded below)

I expressly prohibited running it yet. A blank price-only template and guarded runner are now prepared, but no human prediction has been filled in and no designated run has occurred. At that preparation stage, I needed to choose and write my own material end-to-end change with AI closed, commit/push before execution, and preserve exact input values, predicted and actual effects, reconciliation and chronology. The existing routine tests are already executed and disclosed; do not represent them as an unrun locked case. The prior Project 2 prediction is not a Capstone prediction.

## Submission status

The supplied assignment and current student checklist govern: Markdown docs, three new face-on-camera YouTube videos (6/10/8-minute limits), transcripts, launch-post draft and manifest with AI file/function pointer. Edition A/B are not submitted. The Capstone repository, locked record and launch-post draft now exist. New videos, actual transcripts, final durations/access verification and my final package review remain pending. See [remaining work](remaining-work.md).

## AI-evidence workflow extension

`launch_with_purdue.py` collects the key through a hidden prompt in my own Terminal and passes it to the app process without writing it to disk or shell history. The app uses port 8503 for this credentialed session. No key is requested in chat or printed.

`ai_review.py::request_purdue` preserves a separate immutable local JSON per request in `evidence/ai/`: exact prompt and source cards, requested and returned model identifiers, actual UTC request/completion times, raw completion text and machine validation. HTTP failure records preserve status/category and time, not headers, credentials, response bodies or exception strings. Missing configuration makes no request and is not recorded as an API outage. If a response echoes the configured credential, its content is suppressed rather than saved. No real request is asserted by these code changes.

The model must quote the downside and upside scenario narratives (inherited analyst assumptions, not issuer quotations), interpret both and propose a KPI with a definition, scenario expectations, discriminating rationale and limitation. Mechanical quote/schema checks do not answer whether the KPI actually separates the scenarios. The app asks me that question and records my accepted/corrected/rejected judgment verbatim in this document, with links to immutable original and human-review records. An original model hold, invalid output or stale context cannot be overridden by the acceptance control.

Development test `AIEvidenceTests.test_accepted_evidence_cannot_override_price_or_mandate` uses synthetic schema-valid reviews, not real model calls: price $180 plus zero additional cost and acceptance opens paper research; price $319.77 blocks; price $180 plus 200 bp cost blocks; absent my acceptance blocks. Every case keeps direct HD weight zero. The acceptance fixture is not my approval or a locked prediction.

## My review of actual AI output — 2026-12-09T16:34:23.171439+00:00

Original evidence: [response](../evidence/ai/review-14b6e5e53480422b9cf89ead69f193d9.json). Human record: [verbatim judgment](../evidence/ai/review-0472fdf49e8b4adfbf9ad4f7cc69caf1.json).

Disposition: **corrected**. Machine validation: **FAIL**. Qualitative gate accepted: **False**. This does not override price/ETF requirements.

My reasoning (verbatim):

> I would keep the operating leverage ratio as an additional metric. This ratio measures the degree to which operating income increases as sales increase. When sales don't increase, the operating leverage ratio fluctuates. I would also use other measures such as same store sales and operating margins to evaluate if the increase is demand based or due to other reasons like increased costs of inputs or integration of acquisitions. I would also note Gemma's misunderstanding regarding use of WACC and diluted share count in the ratio.

My correction (verbatim; original response retained):

> In conjunction with comparable sales growth and operating margin use operating leverage ratio as an additional metric. When revenue growth is negligible, operating margin and comparable sales growth are more useful as operating leverage is likely to fluctuate greatly. Review management discussion of project pipeline, integration of acquisitions and input cost to understand changes in operating margin as demand could be similar but other costs may have increased. Neither WACC nor diluted shares are used in this ratio.

## Verified AI evidence chain — December 9, 2026

My saved reasoning and correction exactly match the quoted text in the preceding section containing my review. Verification is against the saved app record and document; it is not independent proof of authorship. My original quoted reasoning and correction, and every original JSON, remain unchanged; surrounding narrative uses first person.

| Evidence | Preserved location | Finding |
|---|---|---|
| Actual credentialed API failure | [Original attempt](../evidence/ai/review-25a6fe62c19d4a02821a6dca1ae2bee0.json) | NetworkOrTLSFailure; no HTTP status was captured. Do not infer a specific authentication cause |
| Exact manual prompt | [Verbatim prompt text](../evidence/ai/manual-prompt-14b6e5e53480422b9cf89ead69f193d9.txt) | Exactly equals the failed request prompt and original manual record prompt |
| Original Gemma response | [Raw response text](../evidence/ai/gemma-response-14b6e5e53480422b9cf89ead69f193d9.txt), [original manual record](../evidence/ai/review-14b6e5e53480422b9cf89ead69f193d9.json) | Original Markdown fences retained; model gemma4:26b-a4b; manual provenance self-attested |
| Initial machine validation failure | [Original manual record, machine_validation](../evidence/ai/review-14b6e5e53480422b9cf89ead69f193d9.json) | `AI response must be valid JSON without Markdown fences` |
| Passing parsing revalidation | [Separate verdict](../evidence/ai/revalidation-14b6e5e53480422b9cf89ead69f193d9-20261208T161233378896Z.json) | PASS after allowing one outer JSON code block; all substantive checks retained |
| My judgment | [Original corrected disposition](../evidence/ai/review-0472fdf49e8b4adfbf9ad4f7cc69caf1.json) | Reasoning and correction preserved verbatim; original record still contains old-parser FAIL and false acceptance |
| Link and integrity reconciliation | [Separate reconciliation](../evidence/ai/judgment-reconciliation-2026-12-09.json) | Links the same original response, later PASS and human judgment; hashes of originals retained |

**Important distinction:** the human record did not itself reference the separate passing revalidation. This new reconciliation supplies that link without changing history. The human record contains the old parser's failure; the cause of that stale result was not independently observed. Gemma's original `assessment` is `hold_review`. The software guard PASS is not semantic acceptance and does not change that hold or the saved `qualitative_gate_accepted: false`. My correction is genuine supplied evidence of challenging the AI; no new approval is inferred.

## Price-only locked exercise preparation — historical status

[Blank prediction](locked-price-prediction.json), [commit-before-run instructions](locked-price-instructions.md), and `run_locked_price_test.py` are prepared. The changed price, predicted output, expected decision effect and reasoning are blank. The current saved qualitative gate is frozen as false; this preparation does not manufacture a new approval, override the model hold, or run any changed-price case. No Git repository or remote was present at preparation time.

Preparation checks: [four passing guard tests](../outputs/locked-preparation-checks.txt) cover blank prediction refusal, execution attestation, missing Git repository, and refusal to repeat a recorded attempt. These tests do not execute a changed-price financial case.

## Completed price-only execution and my reflection — December 9, 2026

This section supersedes the earlier preparation-stage statements that the prediction was blank and no designated run existed. The original evidence is retained verbatim.

- [Prediction committed before execution](https://github.com/Ethan-Todd/Fin-439-Capstone/blob/95e352edffedaa14e5200832ebe87ed42bf0ec27/docs/locked-price-prediction.json), commit `95e352edffedaa14e5200832ebe87ed42bf0ec27`.
- [Prediction timestamp and authorship provenance](locked-price-provenance.json): timestamp records Codex saving my supplied wording; human AI-off authorship is self-attested, not independently observed.
- [Immutable attempt record](../outputs/locked-price-attempt.json).
- [Original locked result](../outputs/locked-price-result.json).
- [My reflection, verbatim](locked-price-reflection.json): supplied after AI-assisted factual clarification; no claim that the reflection was written AI-off.
- [Post-run integrity verification](../outputs/locked-price-verification.json): compares original evidence with prediction-commit Git objects without rerunning the experiment.

The prediction commit was recorded at 17:06:56 UTC. The runner records a matching GitHub branch check at 21:44:21.111156 UTC, followed by execution at 21:44:21.248875–21:44:21.259276 UTC on December 9, 2026. The committed prediction exactly matches both the preserved prediction file and the result's embedded prediction. The attempt's prediction hash, the reflection's source hashes, and all frozen-file hashes agree with their referenced originals/Git objects.

| Saved output | Baseline | Changed case |
|---|---:|---:|
| HD price | $319.77 | $270.00 |
| Downside value per diluted share | $220.9860 | $220.9860 |
| Proposed paper-review ceiling | $187.8381 | $187.8381 |
| Price qualifies | No | No |
| ETF estimated annual return | 5.3323% | 5.3323% |
| ETF estimated annual volatility | 2.4706% | 2.4706% |
| SGOV reserve | 85% | 85% |
| ETF return/reserve checks | PASS | PASS |
| Qualitative gate | Held closed | Held closed |
| Allocation stability | FAIL | FAIL |
| Action | KEEP HD ON WATCH | KEEP HD ON WATCH |
| Direct HD weight | 0% | 0% |

My own reconciliation is in the linked reflection, not substituted with an AI-written reflection. The saved result retains its original REVISE / DEFER label; my current single verdict is DEFER approval for decision use, with historical paper validation only. This price-only case does not establish that a newly accepted qualitative review or a qualifying price would open paper research; those conjunctions are covered separately by development tests.

**Stale nested metadata:** the `before` and `after` reports retain inherited routine-report scope labels and the limitation stating “no locked experiment has been run.” That text is stale boilerplate, not the execution status. The outer result explicitly identifies the designated locked experiment and records its actual execution, prediction commit, remote verification and before/after outputs. The related nested claim that manual-fallback evidence is absent is also stale; the evidence chain above supplies it. These original reports remain unchanged to preserve the run record. The null reflection fields in the result are likewise preserved; the later reflection is linked separately.

## Post-run development upgrade

[Reverse DCF and ETF cost-headroom evidence](post-run-committee-diagnostics.md) documents the reused Project 1 solver, actual outputs, six new passing tests and 17 regression checks. These checks occurred after the locked experiment and do not replace or rerun it. Original locked records and decision rules are preserved.

## Final package status and current verdict

My current financial action is KEEP HD ON WATCH, 0% direct HD weight; my single system verdict is **DEFER**. [Memo](decision-memo.md) states separate reversal triggers. Earlier “REVISE / DEFER” labels in frozen numerical evidence are historical; the current committee presentation resolves that ambiguity without rewriting originals.

The $270 experiment is the locked record. The reverse DCF and cost-headroom calculations were added afterward as development diagnostics; they were not forecast in that prediction. [Post-run diagnostic evidence](post-run-committee-diagnostics.md) and [final package checks](../outputs/submission-package-checks.txt) are separate from the locked result. The stale blank-template unit test was repaired to construct a synthetic blank fixture without editing the real prediction or invoking the runner's execution path.

Codex assisted with the final documents, recording scripts, UI wording and tests on December 9, 2026. Scripts are unrecorded drafts, not verified transcripts or evidence that I have already presented them. The current checklist was checked against the course's GitHub version; its Capstone exceptions require Markdown attachments, no Edition A/B submission, and 6/10/8-minute maximum videos. [Checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md).

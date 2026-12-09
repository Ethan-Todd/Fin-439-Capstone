# Real Purdue AI evidence: local steps

**Author and project owner: Ethan Todd.**

## Set the credential locally and make one request

1. Sign into [Purdue GenAI Studio](https://genai.rcac.purdue.edu). Under your avatar, open **Settings → Account → API Keys**. Create/copy a key privately. Note an actual model ID available in your account. The [official RCAC API guide](https://docs.rcac.purdue.edu/services/genai/api/) describes these settings and model access.
2. Open your own Terminal and run:

```bash
cd /Users/ethantodd/Documents/Codex/FIN_439_Capstone
.venv/bin/python launch_with_purdue.py
```

3. Enter the model ID. Paste the key only at the hidden **Purdue API key** Terminal prompt. Nothing will echo. Do not put the key in chat, a command argument, source, evidence or `.env`. The launcher sets `GENAI_API_KEY` and `GENAI_MODEL` in the app process environment only. Ctrl-C stops that process; you will enter the key again next launch. `.env.example` contains empty names only and is not loaded automatically.
4. Open http://127.0.0.1:8503. This is a separate credentialed process from the earlier port-8502 app. Leave scenario controls at defaults for the original evidence run. Click **Request review from Purdue GenAI Studio** once. There are no automatic retries or background requests.
5. Wait for the result. A local `evidence/ai/review-<id>.json` retains the exact prompt, source cards, requested/returned model identifiers, raw completion text, current context, request/completion times and machine-validation result. Invalid model text is preserved, not silently repaired. Downloading is optional; saving is automatic. No API key or Authorization header is persisted. A detected credential echo is suppressed rather than recorded.

A model listed in RCAC examples may not be available to your account; use the API model ID actually shown to you. RCAC supports access. No authenticated request is claimed merely because the app code exists or a mock test passed.

## If the authenticated attempt fails

The app saves the actual attempt's UTC time, HTTP status when available and safe error category. It does not store error bodies or raw exception strings. Missing local configuration makes no network request and is not proof of an API failure.

1. Open **Manual protocol — only after an actual API failure**. Select the saved failure for the same scenario context. Do not change controls mid-protocol.
2. Copy/download the **exact prompt** from the app, open Purdue GenAI Studio's chat interface, select an available model and submit the prompt unchanged.
3. Preserve and paste the entire original response, even if malformed or incorrect. Enter the actual model/version and interaction date/time/timezone. Confirm its origin only if accurate.
4. Click **Save original manual response and validate**. The record links the actual API failure and labels manual provenance as self-attested.
5. If output is wrong, preserve it and record the rejection/correction. Do not edit the original response into a successful result. The scoring standard remains the same as the API route.

## Your review, after an actual response exists

The app shows the two retained scenario excerpts, the model's interpretation and its proposed KPI. These excerpts are **Project 1 analyst scenario assumptions**, not new factual issuer statements or evidence of later outcomes. The AI's semantic assessment is work the deterministic portfolio/DCF arithmetic does not establish.

Answer: **Would this KPI actually distinguish the downside and upside scenarios? Why or why not?** Use your own reasoning. Choose **accepted**, **corrected** or **rejected**. If corrected, state your own correction separately. Confirm ownership, then click **Save my judgment verbatim to validation document**. This appends your words to `docs/validation-and-ai-use.md` and preserves a separate immutable human-review JSON. It never rewrites the model's raw output.

A schema/quote PASS is not semantic verification. A `hold_review` response, invalid result or stale context cannot open research. Qualitative acceptance alone cannot override either price qualification or the ETF mandate. Changing controls requires a review matching the new context; development tests use clearly labelled synthetic reviews to check this rule without making extra real requests.

No locked experiment is performed by this workflow. Nothing is pushed or published. After the real request is saved, tell the assistant it is ready so the actual evidence can be inspected before any completion claim.

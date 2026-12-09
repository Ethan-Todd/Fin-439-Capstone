# Recording preparation — scripts are not transcripts

**Author and project owner: Ethan Todd.**

Review the first-person ownership statements and all figures before reading them aloud. The scripts are recording aids; they do not prove a video was recorded. Keep your face visible throughout each recording. Use YouTube Unlisted or Public, never Private. Do not record credentials or private account pages.

## Start the live app

In Terminal:

```bash
cd /Users/ethantodd/Documents/Codex/FIN_439_Capstone
.venv/bin/python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502 --browser.gatherUsageStats false
```

Open http://127.0.0.1:8502 before recording. Keep Terminal open but outside the captured screen. Set hypothetical price unchecked, all costs/shifts to zero, and last-36-months unchecked. Confirm the HD case price is $319.77. Do not run the locked experiment, make a new API request or save another judgment for a recording.

## Screen plan

| Video | Open before recording | Recording path | Time budget |
|---|---|---|---|
| 1 — How I built it with AI | GitHub-rendered `docs/recording-evidence.md` at section 1 | One page: scroll sections 1–4; do not follow links during recording | Aim 4–5 minutes; maximum 6:00 |
| 2 — Technical overview | Live app and evidence-board page at section 5 in two tabs | App metrics → ETF table → qualitative review; switch once to board → sections 5–8 | Aim 5–6 minutes; maximum 10:00 |
| 3 — Committee presentation | Live app already running at top; no opening slide | Top decision → ETF comparison → reverse DCF → cost headroom → hypothetical stress → committee decision → What would change the decision? | Aim 5–6 minutes; maximum 8:00 |

Read the opening two statements in each script aloud. All headings and screen directions are cues, not spoken text. Put the script on a separate device or print it so that the recording shows only the planned page(s). Enlarge the browser for readable tables; keep the face overlay away from numbers. Rehearse with a timer: target durations are estimates, not actual recordings. The evidence board quotes originals and links to them; no need to display a wall of raw JSON.

## After recording

1. Upload each video as Unlisted or Public; enable captions/transcripts.
2. Obtain the actual transcript from the recording/captions. Correct material ticker, finance-term and number transcription errors against the speech. Do not copy the script and certify it as a transcript.
3. Save `transcript-video-1.txt`, `transcript-video-2.txt`, and `transcript-video-3.txt` in the repository only when available. If speech differs from the scripts, preserve what was actually said.
4. Supply three URLs, actual durations and main-section timestamps for the manifest. Planned sections are not verified timestamps.
5. Test playback logged out and confirm the teaching team can access the repository. Preserve the receipt after Brightspace submission.

[Video 1 script](video-1-script.md) · [Video 2 script](video-2-script.md) · [Video 3 script](video-3-script.md) · [Evidence board](recording-evidence.md).


## Pre-recording checks still needing my evidence

I need to complete the [independent two-system comparison](two-system-comparison.md), confirm new stress assumptions and final wording reflect my own decisions, and supply any recoverable ChatGPT metadata. Until then, the scripts truthfully describe the paired comparison as outstanding. After real results arrive, I can update that passage from the actual evidence; I must not narrate a completed comparison before it exists. I also need the actual recording URLs, durations, indices, captions/transcripts, signed-out playback and instructor access checks after recording.

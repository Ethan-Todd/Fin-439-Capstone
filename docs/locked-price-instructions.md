# My completed HD-price locked record — historical procedure

**Author and project owner: Ethan Todd.**

**The designated experiment is complete. Do not rerun it.** These are the preserved procedural instructions used before the run; current evidence is in [validation](validation-and-ai-use.md).

**Historical preparation status (superseded by the completed record):** no Git repository or remote exists in this folder as of preparation. No push was attempted. No changed-price case was run. The prediction template is blank where human judgment is required. Supply a separate Capstone GitHub destination before publishing anything; do not use the original Project 1/2 repositories.

## Fixed experiment definition

Only HD price (USD/share) changes from the inherited $319.77 case. The downside DCF, proposed 15% margin of safety, 85% SGOV / 15% VOO reference, costs, data/window, decision date, and direct HD weight of zero remain fixed. The saved human record's qualitative gate remains **false**, and the original model assessment is `hold_review`. Parsing revalidation passed but did not grant approval. The runner does not change these facts or reinterpret my judgment. This experiment does not test a new qualitative approval or new model call. It records the numerical price gate and full action using the frozen qualitative state.

The app normally binds accepted reviews to their context. This runner does not carry an accepted review into a changed context: its qualitative gate stays closed. If you want a different experiment design or qualitative state, resolve that separately before authoring a prediction; do not silently alter the fixed conditions or after-the-fact record.

## Fields you personally fill, with AI closed

Open `docs/locked-price-prediction.json` in a plain editor with AI assistance disabled. Fill only:

- `new_value`: your chosen changed HD price, a JSON number, not a quoted string.
- `expected_output_direction`: your own prediction of the relevant output direction.
- `expected_decision_effect`: your own anticipated action/decision effect.
- `finance_reasoning`: your own financial reasoning.
- `authored_at_utc`: your actual authoring time in ISO format with UTC offset. `date -u '+%Y-%m-%dT%H:%M:%SZ'` displays the current UTC time; do not backdate it.
- `ai_off_authorship_attested`: set to `true` only if accurate.
- `changed_case_not_previously_run_attested`: set to `true` only if accurate for your chosen case. Prior routine tests are already run; do not relabel them as unrun.

Do not change the fixed metadata. Keep valid JSON syntax. No changed value, predicted direction, anticipated decision or reasoning is supplied here. Do not try the changed input in the app first.

Optional field-only check (does not compute a changed case or contact GitHub):

```bash
.venv/bin/python run_locked_price_test.py --check-template
```

## Repository destination selected after preparation

I selected https://github.com/Ethan-Todd/Fin-439-Capstone. The local repository is initialized on `main` with that `origin`; do not repeat `git init` or `git remote add`. The initial publication contains a blank template, not a human-authored prediction. Inspect the destination with:

```bash
cd /Users/ethantodd/Documents/Codex/FIN_439_Capstone
git remote -v
```

## Commit and push the completed prediction BEFORE any designated run

With AI still closed, after filling your prediction and reviewing the files to publish:

```bash
git add .gitignore .env.example README.md app.py ai_review.py engine.py launch_with_purdue.py verify.py run_locked_price_test.py requirements.txt requirements-lock.txt submission-manifest.csv vendor data evidence docs tests outputs
git diff --cached --stat
git status --short
git commit -m "Lock human AI-off HD price prediction before execution"
git push -u origin main
CAPSTONE_PRECOMMIT=$(git rev-parse HEAD)
printf '%s\n' "$CAPSTONE_PRECOMMIT"
git ls-remote origin refs/heads/main
git status --short
```

Review the staged list before committing: no keys, `.env`, private data or `.venv`. The quoted environment variable contains only a commit SHA, never a credential. The pushed branch SHA must match the printed local SHA, and `git status --short` must be empty. A failed push is **not** permission to run. Do not modify tracked files or create unrelated untracked files between the push and execution. If changes are needed, commit/push them and recapture the new pre-run SHA before proceeding.

## Run later, with AI closed — not yet executed

Only after the prediction push succeeds, while remaining in the same terminal:

```bash
.venv/bin/python run_locked_price_test.py --precommit "$CAPSTONE_PRECOMMIT" --attest-ai-off
```

If starting a new terminal, first set `CAPSTONE_PRECOMMIT` to the exact full pushed pre-run SHA. Do not use a post-test commit. The runner checks completed human fields, the clean committed snapshot, authored/commit/run chronology, the exact live GitHub branch head and frozen source/evidence files before executing. GitHub verification requires internet. It creates an immutable attempt marker before the changed case and refuses to repeat/overwrite an attempt or result. No AI API call is made. These controls corroborate chronology but cannot independently prove AI-off authorship/execution.

The runner saves `outputs/locked-price-attempt.json` and `outputs/locked-price-result.json`. Preserve both, including an attempt marker if execution fails. Do not silently rerun or delete a failed attempt. Write your own actual decision effect and reconciliation separately after seeing the results; the runner leaves those human fields empty. Then commit/push the later result and your reflection in a separate commit. No post-run reflection is supplied here.

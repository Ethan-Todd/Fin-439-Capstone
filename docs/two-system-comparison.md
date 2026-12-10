# Independent two-system output comparison

**Author and project owner: Ethan Todd.**

**Status: missing evidence.** I have not yet supplied two independent outputs on this same material task. Routine NumPy/DCF checks are independent arithmetic checks, not a second AI-system output. The saved Purdue Gemma response and general Codex development history do not establish a paired task comparison.

## Why this applies

The [current course syllabus](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/syllabus/FIN43900-Fall2026-syllabus.pdf), page 16, requires comparison of two independent system outputs. The Capstone brief does not waive it. Its Purdue component/manual fallback is a separate requirement. The detailed analytic-rubric file referenced by the architecture is not present in the public course tree; Its exact performance descriptors remain unverified; this does not change the confirmed course-wide comparison requirement.

## Reuse the saved Gemma output; obtain one independent output

My original [Gemma response](../evidence/ai/gemma-response-14b6e5e53480422b9cf89ead69f193d9.txt), [prompt](../evidence/ai/manual-prompt-14b6e5e53480422b9cf89ead69f193d9.txt), validation and correction already provide one side. I do not need to repeat that request.

1. Send [this exact copyable prompt](two-system-comparison-prompt.txt) unchanged to a fresh independent OpenAI ChatGPT/Codex session with no access to this conversation, repository, Gemma response or my correction. The prompt is byte-identical to the original manual prompt. Do not include either system's answer in the other's initial request.
2. Save the entire first response unchanged, date/time with timezone, access route and only the model identifier actually exposed. If the identifier is not exposed, say so. Suggested new file: `evidence/ai-comparison/independent-response.txt` (not yet present).
3. Compare it with the saved Gemma response: quotation accuracy, causal interpretation, KPI definition and scenario discrimination, near-zero revenue sensitivity, treatment of WACC/shares, and unsupported claims. Check the same schema/context/quotation rules; distinguish machine validation from semantic judgment.
4. Record my own conclusion about which output I accept, correct or reject and why. Agreement alone is not validation. Link the new response and comparison alongside the existing Gemma evidence in the validation document.

Only the second independent output and my comparison are missing. No new output or human conclusion is fabricated. This task does not rerun the locked experiment or change qualitative acceptance in the app. Free/course-run access is allowed when disclosed accurately.

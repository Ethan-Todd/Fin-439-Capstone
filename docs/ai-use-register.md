# Named AI-use register and key prompts

**Author and project owner: Ethan Todd.**

I distinguish the tools I disclosed from the metadata actually retained. Missing historical metadata remains missing; a Git commit or saved-file timestamp does not prove an interaction date or human authorship.

| Material use | Tool / exposed model | Date evidence | Key prompt / output | Verification and disposition |
|---|---|---|---|---|
| Capstone integration, tests, docs and scripts | OpenAI Codex; this session identifies GPT-6 family, exact deployed snapshot not exposed or archived | Initial work recorded in repository December 7–9, 2026; pre-recording cleanup December 9–10, 2026; exact initial chat interaction timestamps not independently exported | [Key user requests transcribed from the visible conversation](key-codex-prompts.md); source, commits and test outputs are retained, not a complete native chat export | Known-answer finance checks, hash checks, app tests; tested code retained with data/model qualifications. My personal review of newly added stress assumptions remains to be confirmed. |
| Actual Purdue API attempt | Purdue GenAI Studio; requested `gemma4:26b-a4b`; no returned model because request failed | Requested 2026-12-08T15:45:27.147031+00:00; completed 15:45:27.202853 | [Exact request/failure](../evidence/ai/review-25a6fe62c19d4a02821a6dca1ae2bee0.json) | NetworkOrTLSFailure; no HTTP status or successful completion claimed. Manual fallback used. |
| Manual causal/KPI review | Purdue manual interface; `gemma4:26b-a4b` is the model label supplied in the saved record, not independently captured provider metadata | Reported December 8, 2026, 11:02 a.m. EST; saved 16:07:58.821492 UTC | [Exact prompt](../evidence/ai/manual-prompt-14b6e5e53480422b9cf89ead69f193d9.txt), [original response](../evidence/ai/gemma-response-14b6e5e53480422b9cf89ead69f193d9.txt) | Original parser FAIL preserved; separate revalidation PASS; my correction retained; model hold not overridden. |
| My actual KPI correction | Human judgment, not another model output | Saved December 9, 2026, 16:34:23.171439 UTC | [Verbatim judgment](../evidence/ai/review-0472fdf49e8b4adfbf9ad4f7cc69caf1.json) | I corrected the operating-leverage interpretation and use of WACC/shares; separate reconciliation links the later parsing PASS. |
| Reused Project 2 code | OpenAI Codex; prior register says GPT-6, exact snapshot not exposed | Prior register lists November 16–17, 2026; inherited narrative, not new independent observation | [Project 2 register](https://github.com/Ethan-Todd/FIN-439-Project-2/blob/main/docs/validation-and-ai-use.md) | Reused finance code independently retested here. Earlier missing prompts/metadata are not invented. |
| Earlier ChatGPT use disclosed in Project 2 videos | ChatGPT; exact model/version not retained in the supplied project record | Interaction dates not independently established | Exact material prompts/outputs and dispositions not supplied; I need to recover them from my history if available | Disclosure gap remains. I do not invent a model, date, task disposition or claim this is completed Capstone evidence. |
| Earlier Project 1 / other reused AI work | See original project history; exact exposed model and interaction metadata incomplete | Inherited source dates/commits only | [Reuse manifest](../evidence/reuse-manifest.json) identifies files and source commits | Reuse is tested, but complete original AI interaction metadata remains unavailable. |

For parser changes, code/tests are the output; the raw Gemma text remains unchanged. For documentation and scripts, Codex assisted writing; first-person wording does not certify that I reviewed a new claim. My actual supplied correction and locked reflection are separately preserved. No synthetic test is a real model call.

## What I still need to supply

- Any recoverable ChatGPT model label, actual date, exact task/prompt/output and what I did with it. If unavailable, keep the gap explicit.
- Native exports/screenshots where needed to corroborate the manual model/date label.
- One independent same-task output to compare with the existing Gemma response, and my comparison using [the prepared protocol](two-system-comparison.md).
- Confirmation that the final recommendations and all newly added stress assumptions accurately express my decisions; no automatic acceptance of the qualitative evidence is inferred.

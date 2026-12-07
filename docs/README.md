# Documentation index

| File | What it covers |
|---|---|
| [CASE_STUDY.md](CASE_STUDY.md) | The product story: user, decisions, trade-offs, results, and interview notes |
| [privacy.md](privacy.md) | What leaves the device, the privacy layers, cloud provider data handling, local mode |
| [stateless.md](stateless.md) | The "nothing stored" claims and how each was tested, plus known limits |
| [rules.md](rules.md) | Definitions of every figure and flag, assumptions, thresholds, and a changelog |
| [drafter.md](drafter.md) | How the message to the insurer is built, and what it deliberately omits |
| [prompt_notes.md](prompt_notes.md) | Prompt versions, the pre-registered decision rule, and the v1 vs v2 outcome |
| [eval_results.md](eval_results.md) | Rules-engine evaluation on the 25-case gold set |
| [eval_ai_results.md](eval_ai_results.md) | Explanation-system evaluation: built-in vs Claude, with the judge's review list |
| `eval/runs/`, `eval/runs_heldout/`, `eval/archive/9a/`, `eval/archive/9b/` | Raw per-case results behind those reports (synthetic data only) |
| [eval_heldout_engine_before_fix.md](eval_heldout_engine_before_fix.md) | Rules-engine results on the held-out set before any v0.2 engine change (14 of 15) |
| [eval_heldout_engine.md](eval_heldout_engine.md) | Rules-engine results on the held-out set after the documented fix (15 of 15) |
| [eval_ai_heldout.md](eval_ai_heldout.md) | Explanation-system results on the held-out set (judge j2) |
| [v0.2_decisions.md](v0.2_decisions.md) | The v0.2 decision rules applied mechanically to the saved runs |
| [v0.2_plan.md](v0.2_plan.md) | The v0.2 scope and decision rules, with an exact commit timeline of what git proves |
| [human_review_plan.md](human_review_plan.md) | Pre-registered blind human review of Sonnet against Haiku: sample, blinding, rubric, decision rule |

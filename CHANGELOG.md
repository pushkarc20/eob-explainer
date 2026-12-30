# Changelog

## Unreleased

Changes after v0.2.0. The prompts, flags, rules engine and saved evaluation runs are unchanged, and no evaluation was re-run.

- Validator: explanations that write an amount in words ("forty-five dollars", "twenty percent"), with a unit word ("45 dollars", "USD 45") or as a fraction ("half of the bill") are now rejected and sent back for the one retry, because the number checks only read figures. The validator is stricter than in the v0.2.0 runs, so an answer that passed then could now be retried or fall back to the built-in text; the v0.2.0 results in the README were produced with the earlier validator.
- CI installs the exact versions in `requirements.lock.txt` and runs `pip check`. Tests keep the lock file pinned, complete, and used by CI.
- Python versions: CI now tests 3.11, 3.12 and 3.13. The minimum is raised from 3.10 to 3.11, because the locked dependencies cannot be installed on 3.10 (the locked `altair` needs 3.11 or later), so the earlier 3.10 claim had never been tested.
- Dependencies: `filelock` 4.2.9 to 4.3.3, for Dependabot alerts (a transitive dependency through `tldextract`).
- Security: `SECURITY.md` now lists a known dependency advisory (Pillow, alert 31, no fixed release yet) with the reason no change was made.
- Evaluation: a blind human review of Sonnet against Haiku is pre-registered (`docs/human_review_plan.md`): plan, decision rule as code (`src/eob/human_review.py`), tests, and the blank review sheet with the mapping hash. It has not been graded, and the default model is unchanged.
- Docs: PM case study (`docs/CASE_STUDY.md`), README data routes and links to Projects B and C, a corrected test count, and a note that the prior authorization data CMS-0057-F adds to the Patient Access API excludes drugs.

## v0.2.0 (2026-11-26)

Evaluation release: a held-out set, a judge fix, and a cost-versus-quality comparison. No prompt changed.

- Held-out evaluation set: 15 synthetic claims with expected answers derived by hand, frozen by hash before the rules engine or any model ran on them (`fixtures/heldout/`, `scripts/build_heldout_set.py`).
- Rules engine: the allowed-amount check now counts another payer's payment. Found by the held-out set (14 of 15 before the fix, 15 of 15 after; the development set stayed at 25 of 25).
- Questions: when the EOB already itemizes a large patient share, the fixed question asks about the deductible and out-of-pocket limit instead of asking what makes up the amount.
- Judge j2: one-sentence definitions of standard billing terms are no longer scored as unsupported. The j1 text is kept. Scores from v0.1.0 came from j1 and are not comparable with j2 scores.
- Cost versus quality: Claude Haiku 5.5 and low-effort Sonnet 5.5 evaluated on both sets. Under the decision rule, Haiku is recommended (about 91% cheaper per explanation) and low effort is not (about 2% cheaper). The default stays Sonnet 5.5 with prompt v2.
- Decision rules as code (`src/eob/decisions.py`, `scripts/apply_v02_rules.py`). Prompt v2 stays the default: four of five criteria passed, and key point fell by 0.33 on the held-out set. See `docs/v0.2_decisions.md` and `docs/v0.2_plan.md`.
- `EOB_CLOUD_EFFORT=default` leaves the effort parameter out, as in the Haiku evaluation.
- Repository: issue and pull request templates, CONTRIBUTING.md, `scripts/dev.sh`, and tests that keep the docs index and links in sync.

## v0.1.0 (2026-11-23)

First public version.

- Parser for FHIR R4 `ExplanationOfBenefit` (CARIN Blue Button style) into an allow-list model; money kept as `Decimal`, "not reported" kept distinct from zero.
- Rules engine: money waterfall with sources, consistency checks, five "worth asking" flags, netting of reversals.
- Explanation: a built-in deterministic version, and Claude (Sonnet 5.5) with prompt v2 behind a code validator, one retry, and a fallback.
- Privacy layer: placeholders, Presidio scan, fail-closed leak guard, and a consent step that sends only the exact payload you reviewed.
- Local message drafter with fixed, tested questions.
- Streamlit app (local only; Deploy button hidden; getting-started guidance) and command-line scripts.
- Evaluation: 25-case gold set; rules engine 25 of 25; explanation systems compared with an LLM judge, under a pre-registered decision rule.
- 209 automated tests, including checks that a run writes no files, opens no connections, and logs no identifiers.

Known issues and limits: see the README ("Known issues", "Limitations and risks").

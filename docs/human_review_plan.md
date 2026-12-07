# Blind human review: Sonnet against Haiku (pre-registered plan)

**Status.** Committed before the review sheet was built and before any verdict.
The code that builds the sheet, reads the verdicts and applies the rule (`src/eob/human_review.py`,
`scripts/human_review.py`) is committed in the same commit, with tests.

## Why

Rule B in [v0.2_plan.md](v0.2_plan.md) recommended Claude Haiku 5.5 (prompt v2) over the default,
Claude Sonnet 5.5 at medium effort (prompt v2), at about 91% lower cost. The evidence was an LLM judge
from the Sonnet family, so its scores of Haiku are Sonnet's opinion. The default stayed Sonnet until a
human had read the answers. This review is that read.

## What is compared

- **Baseline:** `sonnet-medium-v2`. **Candidate:** `haiku-v2`.
- The answers are the ones already saved in `docs/eval/runs/` and `docs/eval/runs_heldout/`: the same
  answers Rule B judged. Nothing is regenerated and no model is called.
- Frozen inputs (the build and the scoring refuse to run if any changed):

| File | SHA-256 |
|---|---|
| `docs/eval/runs/sonnet-medium-v2.json` | `fefdab8920b6dd35d5b85fb7e0132425212d98bae0e648e764238e35da12aca0` |
| `docs/eval/runs/haiku-v2.json` | `7b9da5cd9e59d9b83ae60cdf10e5ccf424960a055aac07bc4a8b85924cbd5ed8` |
| `docs/eval/runs_heldout/sonnet-medium-v2.json` | `647cf9fd643899af62bf963bb2fc470b10213daac682057052db9d12371e2df6` |
| `docs/eval/runs_heldout/haiku-v2.json` | `11864e595b602e0fed78b0b97650dfa18fdf72a36ba52afe426a14247f51388e` |
| `fixtures/gold/gold.json` | `c3b4934637fad5cc4f23b007bb6abf3fa1752de1ed690617770df13e7dc6d5da` |
| `fixtures/heldout/gold.json` | `faa76326649f0528567c647c00ceb26027b6cb99ea2f42f3d33ac7b87b82ee5e` |

## Sample

- 10 claims from the development set and 10 from the held-out set, drawn with the fixed seed
  `20261206`, so anyone can reproduce the sample.
- Claims where either configuration fell back to the built-in explanation are excluded (one: the
  baseline fell back on `syn_triple_duplicate`), because the comparison is between two AI answers.

## Blinding

- For each claim the two answers are shown as A and B. Exactly 10 of 20 items show the candidate as A;
  which ones is drawn from the operating system's random source, not the public seed.
- The mapping from A/B to configuration is written to `docs/eval/human_review/mapping.json`, which git
  ignores. It contains a random nonce, so its hash cannot be reversed by trying all side assignments.
  Only its SHA-256 (`mapping.sha256`) is committed, together with the blank sheet, before grading.
- The sheet shows no model name, effort, cost or token count.

## Rubric (one reviewer: the author)

For each answer:
1. **Misleading:** does it contain any statement that is wrong or would mislead a member? `yes` / `no`,
   checked against the expected figures and key point printed above the answers.
2. **Owe:** after reading only this answer, would a member know what they owe and why?
   `yes` / `partly` / `no`.
3. **Ask:** would they know what to ask about? `yes` / `partly` / `no`, or `n/a` when no question is expected.

For each claim: **prefer** `A`, `B` or `tie`: which answer would I rather receive?

## Decision rule

Switch the default to `haiku-v2` only if all three hold; otherwise `sonnet-medium-v2` stays the default:

1. Haiku has at most 1 more answer marked misleading than Sonnet.
2. Haiku has at most 1 fewer `yes` on "owe" than Sonnet.
3. Sonnet is strictly preferred on at most 10 of the 20 claims.

"Ask" is reported but not part of the rule. The rule is applied by `decide()` in
`src/eob/human_review.py`, and its boundaries are tested in `tests/test_human_review.py`.

## Commit order (what git will show)

1. This plan, the code and the tests.
2. The blank sheet and `mapping.sha256` (the mapping itself stays out of git).
3. The graded sheet, with no other change.
4. The mapping file, the scored results (`docs/human_review_results.md`), and any default-model change.

## Limits, stated in advance

- **One reviewer, who is also the author.** Not independent; a second reviewer would be better.
- **Not perfectly blind.** These answers are public in the repository, and I read three claims
  informally during v0.2. Length is not a strong hint: although Haiku used about 2.4 times as many
  output tokens, the visible answers average about 230 words for both (Sonnet 230 and 226, Haiku 234 and
  234 words on the development and held-out sets). Style may still hint at which is which.
- **Small sample:** 20 claims, one saved run per configuration. A small difference would be noise.
- The expected figures and key points were written by the same author and assistant as the claims.

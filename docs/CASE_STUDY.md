# Case study: EOB Explainer

A product manager's view of this project. Every claim links to the file or commit that
backs it. Synthetic or public example data only; independent of my employer
([README](../README.md)).

## 1. User and problem

- **User:** a health plan member who has just received an Explanation of Benefits (EOB)
  and is not a billing expert.
- **Jobs:** "Tell me what I owe, and why." "Tell me whether anything is worth asking
  about." "Help me ask, without starting from a blank page."
- **What goes wrong today:** EOBs are dense and full of codes. Some people pay without
  asking; others call the insurer without knowing what to ask ([README](../README.md),
  sections 1 and 2).

## 2. Why now

- CMS-0057-F requires Medicare Advantage, Medicaid and CHIP, and exchange plans to run
  FHIR-based APIs, building on the 2020 Patient Access rule; the prior authorization data it
  adds excludes drugs. Claims data is becoming
  machine-readable, but raw FHIR is unreadable to a patient. The gap is explanation
  ([README](../README.md), section 1).
- The project uses the HL7 CARIN Blue Button R4 format, so it models what a consumer app
  built on a payer's Patient Access API would receive.

## 3. What I built, and what I left out

- **Built:** a local app that reads one FHIR `ExplanationOfBenefit`, computes the money
  and up to five question-worthy flags in code, explains them in plain language (built-in
  or, with approval, Claude), and drafts a message to the insurer from tested templates.
- **Left out on purpose:** live OAuth, PDF or scanned EOBs, cross-claim duplicates,
  appeal letters and legal guidance, AI-polished messages, accounts and storage
  ([README](../README.md), section 5). Local-model mode was built but shelved: even a
  small model strained an 8 GB laptop.

## 4. Key product decisions and trade-offs

| Decision | Why | Trade-off accepted |
|----------|-----|--------------------|
| Facts from code, words from the model: a validator checks every amount, flag and phrase, with one retry and then the built-in explanation | Members act on money figures; a wrong number is worse than a plain sentence | The AI is limited to rephrasing verified facts |
| Questions, never conclusions: the tool never says a charge is wrong ([rules](rules.md)) | It cannot know the contract; a confident "overcharge" could mislead | Less assertive answers |
| Privacy in layers: an allow-list parser, placeholders, a Presidio scan, a fail-closed leak guard, and approval of the exact payload ([privacy](privacy.md)) | EOBs carry names and dates the explanation needs to refer to | Name detection is statistical, so it is a second layer, not the first |
| The draft message is built from fixed templates, not by AI ([drafter](drafter.md)) | Safer, fully testable, and member details never reach a model | Less natural wording |
| Keep Sonnet as the default even though the cost rule recommended Haiku ([decisions](v0.2_decisions.md)) | The quality evidence was a Sonnet-family judge plus a three-claim human read | Paying about 11 times more per explanation until a proper human comparison |

## 5. How I measured

- **Two sets:** 25 development claims (3 HL7 examples, 22 synthetic) and 15 held-out
  synthetic claims, with expected answers written by hand.
- **Order in git** ([v0.2 plan](v0.2_plan.md)): held-out claims and answers frozen
  ([9013ba7](https://github.com/pushkarc20/eob-explainer/commit/9013ba7)); engine score
  before any fix ([d325ed6](https://github.com/pushkarc20/eob-explainer/commit/d325ed6));
  decision thresholds committed in code before any model ran on the held-out claims
  ([99996c9](https://github.com/pushkarc20/eob-explainer/commit/99996c9)); model results
  ([118f6e0](https://github.com/pushkarc20/eob-explainer/commit/118f6e0),
  [faf79eb](https://github.com/pushkarc20/eob-explainer/commit/faf79eb)).
- **Honest limit:** the thresholds were agreed before the held-out claims were written,
  but committed after. Git proves only the second ordering, and the plan says so.
- **Every explanation** passes code checks first, then an LLM judge scores it on a fixed
  rubric. Every request to a model is audited for planted names.

## 6. Results

- **Rules engine:** 25 of 25 development claims fully correct. On the held-out set, 14 of
  15 before a fix ([before](eval_heldout_engine_before_fix.md)) and 15 of 15 after
  ([after](eval_heldout_engine.md)). The miss was real: the allowed-amount check ignored
  a prior payer's payment
  ([d74e9c0](https://github.com/pushkarc20/eob-explainer/commit/d74e9c0)). Both scores
  are kept. Flag precision and recall were 100% on both sets, with no false alarms on
  clean claims.
- **What the AI adds, and costs:** on the held-out set, Claude explained the key point
  better (judge 3.73 to 4.33, against 3.13 for the built-in explanation) but made more
  unsupported claims (11 to 26, against 2) ([held-out report](eval_ai_heldout.md)). That
  trade-off is why verification and the fallback stay.
- **Decision rules:** prompt v2 stayed the default (four of five criteria passed; key
  point fell more than allowed). Haiku met the cost rule, about 91% cheaper with quality
  within tolerance; low-effort Sonnet saved about 2% and did not
  ([decisions](v0.2_decisions.md)).
- **Privacy:** no planted-name leak in 365 audited requests, including the judge's.
  "Nothing stored", "no network" and "you approve exactly what is sent" are automated
  tests ([stateless](stateless.md)).

## 7. What I would do next

- **Measure member outcomes** (proposed, not measured): whether members can state what
  they owe after reading, and whether their questions to the insurer get resolved in one
  contact.
- **Run a human comparison** of Sonnet and Haiku before switching the default.
- **Write a v3 prompt** to recover the key point, judged on a fresh held-out set, because
  the current one has been used once.
- **Support PDF EOBs**, which is how most members receive them.

## 8. What I learned

- **Evaluate the boring layer too.** The AI judge found a bug in my own template, and
  the held-out set found a real gap in the rules engine.
- **A judge has blind spots.** The first judge marked plain definitions of billing terms
  as unsupported, so I versioned it and kept both
  ([prompt notes](prompt_notes.md)).
- **Guards earn their keep under human error.** The commit guard blocked a real API key I
  had placed in the project folder before it reached git.
- **What carried into Project B:** there, the decision rules were committed before any
  test case existed, which closed the ordering gap I could not prove here.

## Interview cards

**60 seconds.** EOBs are hard to read, and payers are moving claims data to FHIR APIs. I
built a patient-facing explainer: code computes what you owe and flags questions worth
asking, and Claude only rephrases facts that code then verifies, with a built-in fallback.
Privacy is structural: identifiers are never parsed, names become placeholders, and you
approve the exact payload. On a held-out set, the AI explained the key point better but
made more unsupported claims than the built-in text, so verification stays. The held-out
set also found a real bug in my rules engine, which I fixed and reported both ways.

**2 minutes.** Walk through the eight sections in order, one or two sentences each: the
member and three jobs; FHIR claims data with no explanation layer; scope and the cut
list, including shelving local mode; the decisions table, leading with "facts from code,
words from the model"; the commit timeline and its honest limit; results, including the
engine miss and the key point versus unsupported claims trade-off; next steps with
member outcomes; and how the lessons shaped Project B.

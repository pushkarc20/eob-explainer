"""The validator rejects amounts its number checks cannot read: words, unit words, fractions."""
import json
from pathlib import Path

import pytest
from support import good_reply, prepare_case

from eob.explanation import Explanation
from eob.validate import find_uncheckable_amounts, validate_explanation

ROOT = Path(__file__).resolve().parents[1]
RUN_FILES = sorted((ROOT / "docs" / "eval").glob("runs*/*.json"))


def codes_for(text: str, detector) -> set[str]:
    payload, ps = prepare_case("syn_coinsurance_20pct", detector)
    answer = Explanation.model_validate_json(good_reply(payload)).model_copy(update={"what_happened": text})
    return {problem.code for problem in validate_explanation(answer, payload, ps, detector)}


@pytest.mark.parametrize("text", [
    "You owe forty-five dollars for this visit.",
    "You owe Twenty-Five Dollars for this visit.",
    "The plan paid one hundred and twenty dollars.",
    "You owe 45 dollars for this visit.",
    "You owe 45.50 dollars for this visit.",
    "You owe fifty cents for this visit.",
    "You owe USD 45 for this visit.",
    "You pay twenty percent of the allowed amount.",
    "You owe about half of the allowed amount.",
    "You owe a third of your bill.",
    "Your plan covered three quarters of the cost.",
])
def test_uncheckable_amounts_are_rejected(text, detector):
    assert find_uncheckable_amounts(text)
    assert "uncheckable_amount" in codes_for(text, detector)


@pytest.mark.parametrize("text", [
    "This claim has two lines for one service on the same day.",
    "Were these two separate services, or one entry listed twice?",
    "Your plan paid on behalf of the member for this visit.",
    "The visit took half an hour, and the claim was paid in one quarter.",
    "The provider billed $1,200.00 and you owe 1200.00 in other formats.",
])
def test_counts_and_figures_are_still_allowed(text, detector):
    assert find_uncheckable_amounts(text) == []
    assert "uncheckable_amount" not in codes_for(text, detector)


def test_the_problem_message_names_what_to_rewrite(detector):
    payload, ps = prepare_case("syn_coinsurance_20pct", detector)
    answer = Explanation.model_validate_json(good_reply(payload)).model_copy(
        update={"what_happened": "You owe forty-five dollars for this visit."}
    )
    messages = [p.message for p in validate_explanation(answer, payload, ps, detector) if p.code == "uncheckable_amount"]
    assert messages and "forty-five dollars" in messages[0]


def test_no_saved_evaluation_answer_would_be_rejected():
    """The new check changes no committed result: every saved answer, from every configuration, passes it."""
    assert len(RUN_FILES) >= 10
    for path in RUN_FILES:
        for run in json.loads(path.read_text(encoding="utf-8"))["runs"]:
            assert find_uncheckable_amounts(run["text"]) == [], f"{path.parent.name}/{path.name} {run['case_id']}"

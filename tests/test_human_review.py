"""The blind review: a reproducible sample, real blinding, strict verdict parsing, and the pre-registered rule."""
import random
import re
from collections import Counter
from pathlib import Path

import pytest

from eob.human_review import (
    BASELINE,
    CANDIDATE,
    INPUT_HASHES,
    PER_SET,
    SETS,
    VERDICT_KEYS,
    build,
    check_inputs,
    decide,
    eligible,
    load_set,
    parse_verdicts,
    score,
    select_cases,
)

ROOT = Path(__file__).resolve().parents[1]


def fill(sheet: str, values: dict[str, str]) -> str:
    """Fill every verdict line of a sheet with the same values."""
    for key, value in values.items():
        sheet = re.sub(rf"^{key}: $", f"{key}: {value}", sheet, flags=re.MULTILINE)
    return sheet


ALL_GOOD = {key: ("tie" if key == "prefer" else "yes" if key.endswith(("owe", "ask")) else "no") for key in VERDICT_KEYS}


def test_the_frozen_inputs_are_unchanged():
    check_inputs()


def test_the_plan_records_every_frozen_input_hash():
    plan = (ROOT / "docs" / "human_review_plan.md").read_text(encoding="utf-8")
    for digest in INPUT_HASHES.values():
        assert digest in plan


def test_a_changed_input_is_refused(tmp_path):
    for name in INPUT_HASHES:
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((ROOT / name).read_bytes())
    (tmp_path / "docs/eval/runs/haiku-v2.json").write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError, match="haiku-v2.json"):
        check_inputs(tmp_path)


def test_the_sample_is_reproducible_balanced_and_excludes_fallbacks():
    cases = select_cases()
    assert cases == select_cases()
    assert len(cases) == len(set(cases)) == PER_SET * len(SETS)
    assert Counter(name for name, _ in cases) == {name: PER_SET for name in SETS}
    for name, cid in cases:
        claim = load_set(name)[cid]
        assert claim[BASELINE]["source"] == claim[CANDIDATE]["source"] == "ai"


def test_only_claims_with_two_ai_answers_are_eligible():
    development, heldout = eligible(load_set("development")), eligible(load_set("held-out"))
    assert "syn_triple_duplicate" not in development  # the baseline fell back on this claim
    assert (len(development), len(heldout)) == (24, 15)


def test_the_sheet_reveals_no_configuration_and_sides_are_balanced():
    sheet, mapping = build(side_rng=random.Random(1))
    for word in ("sonnet", "haiku", "claude", "anthropic", "effort", "token", "v2"):
        assert word not in sheet.lower(), word
    assert Counter(item["A"] for item in mapping["items"].values()) == {BASELINE: PER_SET, CANDIDATE: PER_SET}
    assert len(mapping["nonce"]) == 32


def test_each_answer_shown_is_the_one_the_mapping_names():
    sheet, mapping = build(side_rng=random.Random(2))
    for item, meta in mapping["items"].items():
        claim = load_set(meta["set"])[meta["case_id"]]
        block = sheet.split(f"## {item} ", 1)[1].split("\n## R", 1)[0]
        answer_a = block.split("### Answer A", 1)[1].split("### Answer B", 1)[0]
        answer_b = block.split("### Answer B", 1)[1].split("### Your verdicts", 1)[0]
        assert claim[meta["A"]]["text"].strip() in answer_a
        assert claim[meta["B"]]["text"].strip() in answer_b


def test_sides_come_from_the_os_random_source_not_the_public_seed():
    draws = [build()[1] for _ in range(3)]
    assert len({draw["nonce"] for draw in draws}) == 3
    sides = [tuple(item["A"] for item in draw["items"].values()) for draw in draws]
    assert len(set(sides)) > 1  # identical draws three times in a row: about 1 in 34 billion by chance


def test_a_blank_sheet_is_rejected_with_every_missing_verdict():
    sheet, _ = build(side_rng=random.Random(3))
    with pytest.raises(ValueError) as error:
        parse_verdicts(sheet)
    assert str(error.value).count("\n") == len(VERDICT_KEYS) * PER_SET * len(SETS)


def test_an_invalid_value_is_rejected():
    sheet, _ = build(side_rng=random.Random(4))
    filled = fill(sheet, ALL_GOOD).replace("A_owe: yes", "A_owe: maybe", 1)
    with pytest.raises(ValueError, match="A_owe: 'maybe'"):
        parse_verdicts(filled)


def test_a_filled_sheet_parses_and_notes_are_optional():
    sheet, _ = build(side_rng=random.Random(5))
    filled = fill(sheet, {**ALL_GOOD, "A_misleading": "No"}).replace("note: ", "note: B rounds a figure", 1)
    verdicts = parse_verdicts(filled)
    assert len(verdicts) == PER_SET * len(SETS)
    assert verdicts["R01"]["A_misleading"] == "no"
    assert verdicts["R01"]["note"] == "B rounds a figure"


def test_scoring_unblinds_each_side_to_its_configuration():
    sheet, mapping = build(side_rng=random.Random(6))
    verdicts = parse_verdicts(fill(sheet, {**ALL_GOOD, "A_misleading": "yes", "prefer": "A"}))
    summary = score(verdicts, mapping)
    a_counts = Counter(item["A"] for item in mapping["items"].values())
    assert summary["per_config"][BASELINE]["misleading"]["yes"] == a_counts[BASELINE]
    assert summary["per_config"][CANDIDATE]["misleading"]["yes"] == a_counts[CANDIDATE]
    assert summary["prefer"][BASELINE] == a_counts[BASELINE]


def summary_with(base_misleading=0, cand_misleading=0, base_owe=15, cand_owe=15, base_pref=5, cand_pref=5, n=20):
    def counts(misleading, owe):
        return {"misleading": Counter(yes=misleading), "owe": Counter(yes=owe), "ask": Counter()}
    return {
        "n": n,
        "per_config": {BASELINE: counts(base_misleading, base_owe), CANDIDATE: counts(cand_misleading, cand_owe)},
        "prefer": Counter({BASELINE: base_pref, CANDIDATE: cand_pref, "tie": n - base_pref - cand_pref}),
    }


@pytest.mark.parametrize("kwargs, switch", [
    ({}, True),
    ({"base_misleading": 1, "cand_misleading": 2}, True),   # one more is allowed
    ({"base_misleading": 1, "cand_misleading": 3}, False),  # two more is not
    ({"base_owe": 15, "cand_owe": 14}, True),               # one fewer "yes" is allowed
    ({"base_owe": 15, "cand_owe": 13}, False),
    ({"base_pref": 10, "cand_pref": 6}, True),              # baseline preferred on exactly half
    ({"base_pref": 11, "cand_pref": 6}, False),             # on more than half
])
def test_the_decision_rule_boundaries(kwargs, switch):
    _, decided = decide(summary_with(**kwargs))
    assert decided is switch


def test_the_mapping_stays_out_of_git_until_grading_is_committed():
    assert "docs/eval/human_review/mapping.json" in (ROOT / ".gitignore").read_text().splitlines()

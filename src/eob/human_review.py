"""Blinded human comparison of two saved explanation configurations. Plan: docs/human_review_plan.md.

Builds a review sheet that shows both answers for each sampled claim as A and B, in a random order the
reviewer cannot see. It then reads the reviewer's verdicts and applies the pre-registered decision rule.
No AI calls and no cost: the answers are the ones already saved in docs/eval/runs*/.
"""
import hashlib
import json
import random
import re
import secrets
from collections import Counter
from decimal import Decimal
from pathlib import Path
from typing import Any

from eob.evaluation import ROOT

BASELINE = "sonnet-medium-v2"
CANDIDATE = "haiku-v2"
SEED = 20261206  # chooses which claims are reviewed; A/B sides use the OS random source instead
PER_SET = 10

REVIEW_DIR = ROOT / "docs" / "eval" / "human_review"
SHEET = REVIEW_DIR / "review_sheet.md"
MAPPING = REVIEW_DIR / "mapping.json"  # kept out of git until the verdicts are committed
MAPPING_HASH = REVIEW_DIR / "mapping.sha256"
RESULTS = ROOT / "docs" / "human_review_results.md"

SETS = {
    "development": ("fixtures/gold/gold.json", "docs/eval/runs"),
    "held-out": ("fixtures/heldout/gold.json", "docs/eval/runs_heldout"),
}
# The frozen inputs: the review is refused if any of these files changed.
INPUT_HASHES = {
    "docs/eval/runs/sonnet-medium-v2.json": "fefdab8920b6dd35d5b85fb7e0132425212d98bae0e648e764238e35da12aca0",
    "docs/eval/runs/haiku-v2.json": "7b9da5cd9e59d9b83ae60cdf10e5ccf424960a055aac07bc4a8b85924cbd5ed8",
    "docs/eval/runs_heldout/sonnet-medium-v2.json": "647cf9fd643899af62bf963bb2fc470b10213daac682057052db9d12371e2df6",
    "docs/eval/runs_heldout/haiku-v2.json": "11864e595b602e0fed78b0b97650dfa18fdf72a36ba52afe426a14247f51388e",
    "fixtures/gold/gold.json": "c3b4934637fad5cc4f23b007bb6abf3fa1752de1ed690617770df13e7dc6d5da",
    "fixtures/heldout/gold.json": "faa76326649f0528567c647c00ceb26027b6cb99ea2f42f3d33ac7b87b82ee5e",
}

ANSWER_FIELDS = {
    "misleading": ("yes", "no"),
    "owe": ("yes", "partly", "no"),
    "ask": ("yes", "partly", "no", "n/a"),
}
PREFER = ("A", "B", "tie")
VERDICT_KEYS = [f"{side}_{field}" for side in "AB" for field in ANSWER_FIELDS] + ["prefer"]
MONEY_LABELS = {
    "billed": "Billed",
    "allowed": "Allowed",
    "plan_paid": "Plan paid",
    "patient_responsibility": "You owe",
}


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_inputs(root: Path = ROOT) -> None:
    changed = [name for name, digest in INPUT_HASHES.items() if file_sha256(root / name) != digest]
    if changed:
        raise ValueError("Frozen inputs changed since the plan was committed: " + ", ".join(changed))


def _runs(root: Path, runs_dir: str, config: str) -> dict[str, dict[str, Any]]:
    data = json.loads((root / runs_dir / f"{config}.json").read_text(encoding="utf-8"))
    return {run["case_id"]: run for run in data["runs"]}


def load_set(name: str, root: Path = ROOT) -> dict[str, dict[str, Any]]:
    """Every claim in a set: its expected answers and both configurations' saved runs."""
    gold_file, runs_dir = SETS[name]
    gold = {case["id"]: case for case in json.loads((root / gold_file).read_text(encoding="utf-8"))["cases"]}
    baseline, candidate = _runs(root, runs_dir, BASELINE), _runs(root, runs_dir, CANDIDATE)
    return {cid: {"gold": gold[cid], BASELINE: baseline[cid], CANDIDATE: candidate[cid]} for cid in gold}


def eligible(claims: dict[str, dict[str, Any]]) -> list[str]:
    """Claims where both configurations produced an AI answer (fallbacks to the built-in text are excluded)."""
    return sorted(cid for cid, c in claims.items() if c[BASELINE]["source"] == "ai" and c[CANDIDATE]["source"] == "ai")


def select_cases(root: Path = ROOT) -> list[tuple[str, str]]:
    """PER_SET claims from each set, chosen and ordered with the fixed SEED, so anyone can reproduce the sample."""
    rng = random.Random(SEED)
    chosen = [(name, cid) for name in SETS for cid in rng.sample(eligible(load_set(name, root)), PER_SET)]
    rng.shuffle(chosen)
    return chosen


def _money(gold: dict[str, Any]) -> str:
    parts = []
    for key, label in MONEY_LABELS.items():
        value = gold["expected"]["money"].get(key)
        parts.append(f"{label}: " + ("not stated" if value is None else f"${Decimal(value):,.2f}"))
    return " · ".join(parts)


def _flags(gold: dict[str, Any]) -> str:
    flags = gold["expected"]["flags"]
    return ", ".join(f"`{flag}`" for flag in flags) if flags else "none"


def build(root: Path = ROOT, side_rng: random.Random | None = None) -> tuple[str, dict[str, Any]]:
    """Return the review sheet and the secret mapping. Exactly half the items show the candidate as A."""
    cases = select_cases(root)
    sides = [True] * (len(cases) // 2) + [False] * (len(cases) - len(cases) // 2)
    (side_rng or secrets.SystemRandom()).shuffle(sides)
    sets = {name: load_set(name, root) for name in SETS}
    items: dict[str, dict[str, str]] = {}
    blocks = []
    for number, ((set_name, cid), candidate_is_a) in enumerate(zip(cases, sides, strict=True), start=1):
        item = f"R{number:02d}"
        a, b = (CANDIDATE, BASELINE) if candidate_is_a else (BASELINE, CANDIDATE)
        items[item] = {"set": set_name, "case_id": cid, "A": a, "B": b}
        claim = sets[set_name][cid]
        blocks.append("\n".join([
            f"## {item} · `{cid}` ({set_name} set)",
            "",
            f"**Expected figures:** {_money(claim['gold'])}",
            "",
            f"**Expected questions to raise:** {_flags(claim['gold'])}",
            "",
            f"**Key point:** {claim['gold']['key_point']}",
            "",
            "### Answer A",
            "",
            "```text",
            claim[a]["text"].strip(),
            "```",
            "",
            "### Answer B",
            "",
            "```text",
            claim[b]["text"].strip(),
            "```",
            "",
            "### Your verdicts",
            "",
            *[f"{key}: " for key in VERDICT_KEYS],
            "note: ",
            "",
        ]))
    mapping = {"nonce": secrets.token_hex(16), "baseline": BASELINE, "candidate": CANDIDATE, "items": items}
    return SHEET_HEADER.format(count=len(cases)) + "\n".join(blocks), mapping


SHEET_HEADER = """# Blind review sheet

{count} claims. Each shows two explanations of the same EOB, labelled A and B in a random order.
The plan, rubric and decision rule are in `docs/human_review_plan.md`. Read it before grading.

Fill in every verdict line after the colon; leave the answer texts unchanged.

- `A_misleading` / `B_misleading`: does the answer contain any statement that is wrong or would mislead
  a member? `yes` or `no`. Check it against the expected figures and key point above the answers.
- `A_owe` / `B_owe`: after reading only this answer, would a member know what they owe and why?
  `yes`, `partly` or `no`.
- `A_ask` / `B_ask`: would they know what to ask about? `yes`, `partly` or `no`; `n/a` when the
  expected questions are "none".
- `prefer`: which answer would you rather receive? `A`, `B` or `tie`.
- `note`: optional, one line.

"""


def mapping_text(mapping: dict[str, Any]) -> str:
    return json.dumps(mapping, indent=2, sort_keys=True) + "\n"


def parse_verdicts(sheet: str) -> dict[str, dict[str, str]]:
    """Read every item's verdicts; raise ValueError naming each missing or invalid one."""
    verdicts: dict[str, dict[str, str]] = {}
    errors = []
    for match in re.finditer(r"^## (R\d{2}) .*?^### Your verdicts\n(.*?)(?=^## R\d{2} |\Z)", sheet, re.MULTILINE | re.DOTALL):
        item, body = match.group(1), match.group(2)
        found = dict(re.findall(r"^(\w+):[ \t]*(.*?)[ \t]*$", body, re.MULTILINE))
        row = {}
        for key in VERDICT_KEYS:
            value = found.get(key, "")
            allowed = PREFER if key == "prefer" else ANSWER_FIELDS[key.split("_", 1)[1]]
            normal = value if key == "prefer" else value.lower()
            if normal not in allowed:
                errors.append(f"{item} {key}: '{value}' (allowed: {', '.join(allowed)})")
            row[key] = normal
        row["note"] = found.get("note", "")
        verdicts[item] = row
    if not verdicts:
        errors.append("no items found")
    if errors:
        raise ValueError("Verdicts missing or invalid:\n" + "\n".join(errors))
    return verdicts


def score(verdicts: dict[str, dict[str, str]], mapping: dict[str, Any]) -> dict[str, Any]:
    """Unblind: turn A/B verdicts into per-configuration counts."""
    items = mapping["items"]
    if set(verdicts) != set(items):
        raise ValueError("The verdict items do not match the mapping.")
    per_config = {config: {field: Counter() for field in ANSWER_FIELDS} for config in (BASELINE, CANDIDATE)}
    prefer = Counter()
    for item, row in verdicts.items():
        for side in "AB":
            for field in ANSWER_FIELDS:
                per_config[items[item][side]][field][row[f"{side}_{field}"]] += 1
        prefer["tie" if row["prefer"] == "tie" else items[item][row["prefer"]]] += 1
    return {"n": len(verdicts), "per_config": per_config, "prefer": prefer}


def decide(summary: dict[str, Any]) -> tuple[list[tuple[str, bool, str]], bool]:
    """The pre-registered rule. Returns the criteria and whether to switch the default to the candidate."""
    n, base, cand, prefer = summary["n"], summary["per_config"][BASELINE], summary["per_config"][CANDIDATE], summary["prefer"]
    criteria = [
        (
            "Candidate has at most 1 more answer with a wrong or misleading statement",
            cand["misleading"]["yes"] <= base["misleading"]["yes"] + 1,
            f"{BASELINE} {base['misleading']['yes']}, {CANDIDATE} {cand['misleading']['yes']}",
        ),
        (
            "Candidate has at most 1 fewer 'yes' on knowing what is owed and why",
            cand["owe"]["yes"] >= base["owe"]["yes"] - 1,
            f"{BASELINE} {base['owe']['yes']}, {CANDIDATE} {cand['owe']['yes']}",
        ),
        (
            f"Baseline strictly preferred on at most {n // 2} of {n} claims",
            prefer[BASELINE] <= n // 2,
            f"{BASELINE} {prefer[BASELINE]}, {CANDIDATE} {prefer[CANDIDATE]}, tie {prefer['tie']}",
        ),
    ]
    return criteria, all(passed for _, passed, _ in criteria)


def _item_rows(verdicts: dict[str, dict[str, str]], mapping: dict[str, Any]) -> list[str]:
    rows = ["| Item | Claim | A was | Misleading A / B | Owe A / B | Ask A / B | Preferred | Note |",
            "|---|---|---|---|---|---|---|---|"]
    for item in sorted(verdicts):
        row, meta = verdicts[item], mapping["items"][item]
        preferred = "tie" if row["prefer"] == "tie" else meta[row["prefer"]]
        note = row["note"].replace("|", "/")
        rows.append(
            f"| {item} | `{meta['case_id']}` ({meta['set']}) | {meta['A']} | {row['A_misleading']} / {row['B_misleading']}"
            f" | {row['A_owe']} / {row['B_owe']} | {row['A_ask']} / {row['B_ask']} | {preferred} | {note} |"
        )
    return rows


def format_results(
    summary: dict[str, Any], verdicts: dict[str, dict[str, str]], mapping: dict[str, Any], digest: str
) -> str:
    criteria, switch = decide(summary)
    n = summary["n"]
    lines = [
        "# Blind human review: results",
        "",
        f"{n} claims, one reviewer, graded blind. Plan and rule: [human_review_plan.md](human_review_plan.md).",
        f"Mapping SHA-256 (committed before grading): `{digest}`.",
        "",
        "| Measure | " + BASELINE + " | " + CANDIDATE + " |",
        "|---|---|---|",
    ]
    base, cand = summary["per_config"][BASELINE], summary["per_config"][CANDIDATE]
    for field, label, values in (
        ("misleading", "Answers with a wrong or misleading statement", ("yes",)),
        ("owe", "Know what is owed and why: yes / partly / no", ("yes", "partly", "no")),
        ("ask", "Know what to ask: yes / partly / no / n/a", ("yes", "partly", "no", "n/a")),
    ):
        lines.append(f"| {label} | " + " / ".join(str(base[field][v]) for v in values)
                     + " | " + " / ".join(str(cand[field][v]) for v in values) + " |")
    prefer = summary["prefer"]
    lines += [
        f"| Preferred (ties: {prefer['tie']}) | {prefer[BASELINE]} | {prefer[CANDIDATE]} |",
        "",
        "## Decision rule",
        "",
        "| Criterion | Result | Detail |",
        "|---|---|---|",
        *[f"| {name} | {'PASS' if passed else 'FAIL'} | {detail} |" for name, passed, detail in criteria],
        "",
        "**Outcome:** " + (
            f"all criteria passed: switch the default to {CANDIDATE}."
            if switch else f"at least one criterion failed: {BASELINE} stays the default."
        ),
        "",
        "## Every verdict, unblinded",
        "",
        *_item_rows(verdicts, mapping),
        "",
    ]
    return "\n".join(lines)

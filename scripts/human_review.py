"""Blind human review of two saved explanation configurations. Plan: docs/human_review_plan.md.

No AI and no cost. Usage (from the repo root):
    python scripts/human_review.py build   # once: writes the sheet, the secret mapping and its hash
    python scripts/human_review.py check   # any time: are all verdicts filled in and valid?
    python scripts/human_review.py score   # after the graded sheet is committed: unblind and decide
"""
import json
import sys

from eob.evaluation import ROOT
from eob.human_review import (
    MAPPING,
    MAPPING_HASH,
    RESULTS,
    SHEET,
    build,
    check_inputs,
    file_sha256,
    format_results,
    mapping_text,
    parse_verdicts,
    score,
)


def do_build() -> None:
    check_inputs()
    existing = [path for path in (SHEET, MAPPING, MAPPING_HASH) if path.exists()]
    if existing:
        sys.exit("Refusing to rebuild (the sides must be drawn once): " + ", ".join(str(p.relative_to(ROOT)) for p in existing))
    sheet, mapping = build()
    SHEET.parent.mkdir(parents=True, exist_ok=True)
    SHEET.write_text(sheet, encoding="utf-8")
    MAPPING.write_text(mapping_text(mapping), encoding="utf-8")
    digest = file_sha256(MAPPING)
    MAPPING_HASH.write_text(f"{digest}  mapping.json\n", encoding="utf-8")
    print(f"Wrote {SHEET.relative_to(ROOT)} ({len(mapping['items'])} items).")
    print(f"Wrote {MAPPING.relative_to(ROOT)} (ignored by git; do not open it until grading is committed).")
    print(f"Mapping SHA-256: {digest}")


def do_check() -> None:
    verdicts = parse_verdicts(SHEET.read_text(encoding="utf-8"))
    print(f"All {len(verdicts)} items have valid verdicts.")


def do_score() -> None:
    check_inputs()
    recorded = MAPPING_HASH.read_text(encoding="utf-8").split()[0]
    digest = file_sha256(MAPPING)
    if digest != recorded:
        sys.exit(f"mapping.json does not match the committed hash ({digest} != {recorded}). Not scoring.")
    verdicts = parse_verdicts(SHEET.read_text(encoding="utf-8"))
    mapping = json.loads(MAPPING.read_text(encoding="utf-8"))
    report = format_results(score(verdicts, mapping), verdicts, mapping, digest)
    RESULTS.write_text(report, encoding="utf-8")
    print(report)
    print(f"Saved to {RESULTS.relative_to(ROOT)}")


def main() -> None:
    actions = {"build": do_build, "check": do_check, "score": do_score}
    if len(sys.argv) != 2 or sys.argv[1] not in actions:
        sys.exit("Usage: python scripts/human_review.py build|check|score")
    try:
        actions[sys.argv[1]]()
    except ValueError as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()

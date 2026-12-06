"""CI installs exact versions from requirements.lock.txt; these tests keep the lock and the workflow honest."""
import re
from pathlib import Path

import pytest

tomllib = pytest.importorskip("tomllib")

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / "requirements.lock.txt"
WORKFLOW = ROOT / ".github" / "workflows" / "tests.yml"


def _norm(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def _lock_lines() -> list[str]:
    return [line.strip() for line in LOCK.read_text(encoding="utf-8").splitlines() if line.strip() and not line.startswith("#")]


def _locked_names() -> set[str]:
    return {_norm(re.split(r"==| @ ", line)[0]) for line in _lock_lines()}


def test_every_lock_line_is_pinned():
    for line in _lock_lines():
        pinned = re.fullmatch(r"[A-Za-z0-9_.\-]+==[^\s=]+", line)
        url_with_hash = re.fullmatch(r"[A-Za-z0-9_.\-]+ @ https://\S+#sha256=[0-9a-f]{64}", line)
        assert pinned or url_with_hash, f"not pinned: {line}"


def test_lock_covers_declared_dependencies():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    declared = [*project["dependencies"], *project["optional-dependencies"]["dev"]]
    names = {_norm(re.split(r"[<>=!~\[; ]", spec, maxsplit=1)[0]) for spec in declared}
    names.add("en-core-web-sm")  # spaCy model used by Presidio, installed from the lock
    missing = sorted(names - _locked_names())
    assert not missing, f"declared but not in the lock: {missing}"


def test_lock_does_not_pin_this_project():
    assert "eob-explainer" not in _locked_names()


def test_ci_installs_from_the_lock():
    text = WORKFLOW.read_text(encoding="utf-8")
    assert "pip install -r requirements.lock.txt" in text
    assert '--no-deps' in text
    assert "pip check" in text
    assert "spacy download" not in text  # the model comes from the lock, pinned by hash

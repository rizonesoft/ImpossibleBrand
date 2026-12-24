"""Brand's installed review contract, including the efforts retained from f5d2581."""

from pathlib import Path
import subprocess
import tomllib

import pytest


ROOT = Path(__file__).resolve().parents[2]
PIN = ".conclave/reviewers.toml"


@pytest.mark.parametrize("source", ["checkout", "HEAD"])
def test_brand_review_schedule(source):
    data = ((ROOT / PIN).read_bytes() if source == "checkout" else
            subprocess.check_output(["git", "show", f"HEAD:{PIN}"], cwd=ROOT, timeout=30))
    pin = tomllib.loads(data.decode("utf-8"))
    assert pin["same_family"] == ["codex"]
    assert pin["routes"]["codex"] == ["astra"]
    assert pin["reviewers"]["astra"]["effort"] == "medium"
    schedule = pin["schedule"]
    assert schedule["finding_classes"] is True
    assert schedule["threat_model"] is True
    assert schedule["recurrence_cap"] == 3
    assert schedule["replan_cap"] == 2
    assert schedule["pass_cap"] == 33
    assert schedule["blocking"] == ["P1", "P2"]
    assert schedule["plan"]["effort"] == "medium"
    assert [step["effort"] for step in schedule["rounds"]] == ["medium"]
    assert schedule["completion"]["effort"] == "low"
    assert schedule["reconciliation"]["effort"] == "low"

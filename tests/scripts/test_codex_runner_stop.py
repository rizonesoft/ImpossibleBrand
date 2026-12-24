"""Exercise the actual Codex Stop entry point without an unattended guard."""

import importlib.util
import io
import json
from pathlib import Path
from unittest.mock import Mock

import pytest


@pytest.fixture
def stop(monkeypatch, capsys):
    path = Path(__file__).resolve().parents[2] / "scripts" / "codex-campaign-hook.py"
    spec = importlib.util.spec_from_file_location("runner_hook", path)
    hook = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hook)
    monkeypatch.delenv("CODEX_RUNNER_ON_CALL", raising=False)
    monkeypatch.setenv("CODEX_RUNNER_SESSION", "ours")
    guard = Mock()
    guard.stop_hook.return_value = (0, "")
    guard.read_guard.return_value = None
    monkeypatch.setattr(hook, "_guard", lambda: guard)

    def run(
        *, ready=0, jobs=(), dirty="", ahead="", message="", failure=False, raw=None
    ):
        guard.ready_rows.return_value = ready, "D01 T01 §4"

        def command(argv, root, timeout):
            if failure:
                return None
            if argv[0] == "helio":
                assert argv[1:] == ["log", "--as", "impossible/brand", "--json"]
                return 0, json.dumps({"messages": jobs}), ""
            assert argv[0] == "git"
            if argv[1] == "status":
                return 0, dirty, ""
            assert "origin/main" in argv and "HEAD" in argv
            return 0, ahead, ""

        guard._run_tree.side_effect = command
        payload = {
            "hook_event_name": "Stop",
            "session_id": "abc",
            "stop_hook_active": True,
            "last_assistant_message": message,
        }
        assert hook.main(io.StringIO(raw or json.dumps(payload))) == 0
        result = capsys.readouterr()
        assert not result.err, result.err
        return json.loads(result.out)

    return run


JOB = {"kind": "request", "to": "impossible/brand", "state": "open"}


@pytest.mark.parametrize(
    "work",
    [
        {"ready": 1},
        {"ready": 1, "raw": "{"},
        {"ready": 1, "raw": " " * 2000001},
        {"jobs": [JOB]},
        {"jobs": [dict(JOB, state="taken", session="ours")]},
        {"dirty": "?? new.svg"},
        {"ahead": "abc123"},
        {"failure": True},
        {"ready": None},
        {"ready": 1, "message": "HALT: dependency"},
    ],
)
def test_runner_holds_without_campaign_marker(stop, work):
    assert stop(**work).get("decision") == "block"


def test_exhaustion(stop):
    assert (
        stop(
            jobs=[
                dict(JOB, state="done"),
                dict(JOB, to="impossible/main"),
                dict(JOB, kind="headsup"),
                dict(JOB, for_session="another"),
            ]
        )
        == {}
    )


@pytest.mark.parametrize(
    "reason",
    ["data loss", "credentials", "money", "shared infrastructure", "calculation"],
)
def test_safety_halt(stop, reason):
    assert stop(ready=1, dirty="M file", message=f"HALT: {reason}\nDetails") == {}


def test_ordinary_session(stop, monkeypatch):
    monkeypatch.delenv("CODEX_RUNNER_SESSION")
    assert stop(ready=1) == {}


def test_on_call_ends_with_its_requests_and_leaves_the_plan(stop, monkeypatch):
    monkeypatch.setenv("CODEX_RUNNER_ON_CALL", "1")
    assert stop(ready=3) == {}
    assert stop(jobs=[JOB]).get("decision") == "block"
    assert stop(ahead="abc123").get("decision") == "block"

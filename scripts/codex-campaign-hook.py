#!/usr/bin/env python3
"""Codex's Stop hook for the process-plan run guard: the shared `campaign_guard.stop_hook` in Codex's JSON contract.

`.codex/hooks.json` runs this file. Codex sends a payload in Claude Code's shape (`session_id`, `cwd`,
`hook_event_name`, `stop_hook_active`) and holds the turn on `{"decision": "block", "reason": ...}`. The independent Brand runner checks its own queue.
Ordinary sessions keep the shared campaign guard and its heartbeat error handling. Source: RasterFold `scripts/codex-campaign-hook.py` at b33493346141f96b6b304cd3e0c393595382f056.
"""

import importlib.util
import json
import os
import sys
from pathlib import Path

MAX_PAYLOAD_CHARS = 2_000_000


def _guard():
    """The guard beside this file, loaded by its path: the hook runs from whatever folder Codex is in."""
    path = Path(__file__).resolve().parent / "campaign_guard.py"
    spec = importlib.util.spec_from_file_location("codex_campaign_guard", path)
    if spec is None or spec.loader is None:
        raise OSError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


HALTS = {"data loss", "credentials", "money", "shared infrastructure", "calculation"}


def runner_stop(guard, root, session, event):
    """Only a declared safety halt or verified exhaustion releases the runner."""
    first = str(event.get("last_assistant_message", "")).strip().partition("\n")[0]
    if first in {f"HALT: {reason}" for reason in HALTS}:
        return {}

    def hold(reason):
        return {
            "decision": "block",
            "reason": reason + " Continue under docs/codex-runner-prompt.md.",
        }

    def probe(*args):
        result = guard._run_tree(list(args), root, 5)
        if not result or result[0]:
            raise ValueError(f"could not verify {args[0]} {args[1]}")
        return result[1]

    try:
        if (
            probe("git", "status", "--porcelain", "--untracked-files=normal").strip()
            or probe(
                "git", "log", "-1", "--format=%H", "HEAD", "--not", "origin/main"
            ).strip()
        ):
            return hold("Finish and push the current work before claiming more.")
        messages = json.loads(
            probe("helio", "log", "--as", "impossible/brand", "--json")
        )["messages"]
        if not isinstance(messages, list):
            raise TypeError("invalid Heliograph log")
        for job in messages:
            if (
                job.get("to") == "impossible/brand"
                and job.get("kind") == "request"
                and job.get("for_session") in (None, "", session)
                and (
                    job.get("state") == "open"
                    or (job.get("state") == "taken" and job.get("session") == session)
                )
            ):
                return hold("Resume the oldest open Brand request in Heliograph.")
        if os.environ.get("CODEX_RUNNER_ON_CALL"):
            return {}  # started for the requests alone: the plan waits for the operator's own start
        count, _ = guard.ready_rows(root, timeout=10)
        if count is None:
            return hold("Could not verify the plan. Diagnose the ready query.")
        if count:
            return hold("The plan has ready work. Take the next eligible row.")
    except (ValueError, KeyError, TypeError, AttributeError, OSError):
        return hold("Could not verify exhaustion. Check Git, Heliograph and the plan.")
    return {}


def main(stdin=None) -> int:
    stdin = stdin if stdin is not None else sys.stdin
    try:
        guard = _guard()
        root = str(Path(__file__).resolve().parents[1])
        payload = stdin.read(MAX_PAYLOAD_CHARS + 1)
        session = os.environ.get("CODEX_RUNNER_SESSION")
        if session:
            try:
                event = json.loads(payload) if len(payload) <= MAX_PAYLOAD_CHARS else {}
            except (ValueError, RecursionError):
                event = {}
            print(
                json.dumps(
                    runner_stop(
                        guard, root, session, event if isinstance(event, dict) else {}
                    )
                )
            )
            return 0
        if len(payload) > MAX_PAYLOAD_CHARS:
            guard._record_hook_error(
                root,
                guard.read_guard(root),
                "Codex Stop payload over 2,000,000 characters",
            )
            print("{}")
            return 0
        try:
            event = json.loads(payload)
            if isinstance(event, dict):
                # Codex's session_id names the session; a conversationId would switch the answer to Antigravity's.
                event.pop("conversationId", None)
                payload = json.dumps(event)
        except (ValueError, RecursionError):
            pass  # the guard records a payload it cannot read
        _status, response = guard.stop_hook(payload, root)
        print(response or "{}")
        return 0
    except (
        OSError,
        ValueError,
        TypeError,
        RuntimeError,
        ImportError,
        AttributeError,
    ) as error:
        print(f"codex-campaign-hook: {type(error).__name__}: {error}", file=sys.stderr)
        if os.environ.get("CODEX_RUNNER_SESSION"):
            print(
                json.dumps(
                    {
                        "decision": "block",
                        "reason": "Repair the runner Stop probe and resume.",
                    }
                )
            )
        else:
            print("{}")
        return 0


if __name__ == "__main__":
    sys.exit(main())

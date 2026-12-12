"""The Codex runner's session control in `scripts/codex-runner.sh`, against a fake tmux: exact targets, and a stop or
status that tells a dead session from a tmux it could not ask."""

import os
import pathlib
import signal
import subprocess
import tempfile
import textwrap
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "codex-runner.sh"

# Answers has-session and kill-session the way tmux does for the state in FAKE_TMUX, and logs every call.
FAKE_TMUX = textwrap.dedent('''\
    #!/bin/sh
    echo "$*" >> "$FAKE_TMUX_LOG"
    case "$FAKE_TMUX:$3" in
      alive:has-session|alive:kill-session|killfail:has-session) exit 0 ;;
      dead:has-session) echo "can't find session: x" >&2; exit 1 ;;
      noserver:has-session) echo "no server running on /tmp/tmux-1000/default" >&2; exit 1 ;;
      refused:has-session) echo "error connecting to /tmp/tmux-1000/default (Permission denied)" >&2; exit 1 ;;
      *) exit 1 ;;
    esac
''')


class SessionControl(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        (self.dir / "bin").mkdir()
        fake = self.dir / "bin" / "tmux"
        fake.write_text(FAKE_TMUX)
        fake.chmod(0o755)
        self.log = self.dir / "calls"

    def run_runner(self, state, *args, path=None):
        env = dict(os.environ, FAKE_TMUX=state, FAKE_TMUX_LOG=str(self.log),
                   PATH=path if path is not None else f"{self.dir / 'bin'}:{os.environ['PATH']}",
                   CODEX_RUNNER_SESSION="impossible-brand-codex", CODEX_RUNNER_WORKTREE=str(self.dir / "wt"))
        proc = subprocess.Popen(["bash", str(SCRIPT), *args], env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True, start_new_session=True)
        try:
            out, err = proc.communicate(timeout=30)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)  # the whole tree, never only bash
            proc.communicate()
            raise
        return proc.returncode, out, err

    def calls(self):
        return self.log.read_text().splitlines() if self.log.exists() else []

    def test_stop_kills_the_exact_session_only(self):
        code, out, _ = self.run_runner("alive", "stop")
        self.assertEqual(code, 0)
        self.assertIn("the Codex runner stopped", out)
        self.assertEqual([c.split(" ", 2)[2] for c in self.calls()],
                         ["has-session -t =impossible-brand-codex", "kill-session -t =impossible-brand-codex"])

    def test_stop_of_a_dead_session_says_so(self):
        for state in ("dead", "noserver"):
            with self.subTest(state=state):
                code, out, _ = self.run_runner(state, "stop")
                self.assertEqual((code, out.strip()), (0, "the Codex runner is not running (impossible-brand-codex)"))

    def test_stop_fails_when_tmux_cannot_be_asked_or_refuses_the_kill(self):
        for state in ("refused", "killfail"):
            with self.subTest(state=state):
                code, out, err = self.run_runner(state, "stop")
                self.assertEqual(code, 1)
                self.assertNotIn("stopped", out)
                self.assertNotIn("not running", out)
                self.assertTrue(err.strip())

    def test_stop_and_status_fail_without_tmux(self):
        # A tmux that is not there: the shell answers 127 and the runner must not read that as a dead session.
        (self.dir / "bin" / "tmux").write_text("#!/bin/sh\necho 'tmux: command not found' >&2\nexit 127\n")
        for action in ("stop", "status"):
            with self.subTest(action=action):
                code, out, err = self.run_runner("alive", action)
                self.assertEqual(code, 1, (out, err))
                self.assertIn("could not ask tmux", err)

    def test_status_reports_alive_and_dead(self):
        for state, line in (("alive", "session: alive (impossible-brand-codex)"),
                            ("dead", "session: dead (impossible-brand-codex)")):
            with self.subTest(state=state):
                code, out, err = self.run_runner(state, "status")
                self.assertEqual(code, 0, err)
                self.assertIn(line, out)
        code, out, _ = self.run_runner("refused", "status")
        self.assertEqual(code, 1)
        self.assertNotIn("session:", out)


if __name__ == "__main__":
    unittest.main()

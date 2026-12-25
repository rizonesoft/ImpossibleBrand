# CODEX.md

Follow [AGENTS.md](./AGENTS.md). This file holds only what is specific to OpenAI Codex (`codex`).

- Skills live in `.codex/skills/<name>/` (with `agents/openai.yaml` metadata) and are mirrored as real files in `.agents/skills/<name>/` and `.claude/skills/<name>/`. Change all three together.
- Use `.codex/skills/local-tool-safety` before local tool, Windows/WSL, connector, mail, cloud, SQL, or outbound work.
- Rules live in `.codex/rules/`.
- Subagents: Codex has no project subagent definitions (Claude uses `.claude/agents/*.md` and Antigravity runs `gemini-4-neon-medium` at an explicit `--effort` with built-in subagents); run mechanical subtasks in the main session.

## Role

Writers work in the main checkout on main. One writer at a time; no runner worktrees.

Codex has two roles here, never in one session.

- **Reviewer** (Astra through `scripts/review-dispatch.py`, read-only): inspect, test and report findings; never implement.
- **Writer, as the Codex runner only** (owner, 2026-12-12): the session `bash scripts/codex-runner.sh start` launches in the main checkout on `main`, working as [docs/codex-runner-prompt.md](./docs/codex-runner-prompt.md) says. Astra reviews its sections too, the owner's one exception to the other-family rule. Any other Codex session stays a reviewer unless the owner says otherwise.

For the writer only, follow the [between-section collection rule](docs/unattended-prompt.md) after the Heliograph check and before every ready query for a claim. While CI is pending, use `python3 tools/requests.py collect --pending` before any preparatory selection. It fetches into scratch. If it reports a change or fails, defer the claim until CI succeeds and the current section ships. Then run `python3 tools/requests.py collect`, persist the changes as described there and query again. Recheck any provisional selection against the fresh queue before transferring the marker.

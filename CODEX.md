# CODEX.md

Follow [AGENTS.md](./AGENTS.md). This file holds only what is specific to OpenAI Codex (`codex`).

- Skills live in `.codex/skills/<name>/` (with `agents/openai.yaml` metadata) and are mirrored as real files in `.agents/skills/<name>/` and `.claude/skills/<name>/`. Change all three together.
- Use `.codex/skills/local-tool-safety` before local tool, Windows/WSL, connector, mail, cloud, SQL, or outbound work.
- Rules live in `.codex/rules/`.
- Subagents: Codex has no project subagent definitions (Claude uses `.claude/agents/*.md` and Antigravity uses native `Orchestrator (Carbon)` with built-in subagents); run mechanical subtasks in the main session.

## Role

Writers work in the main checkout on main. One writer at a time; no runner worktrees.

Codex has two roles here, never in one session.

- **Reviewer** (Astra through `scripts/review-dispatch.py`, read-only): inspect, test and report findings; never implement.
- **Writer, as the Codex runner only** (owner, 2026-12-12): the session `bash scripts/codex-runner.sh start` launches in the main checkout on `main`, working as [docs/codex-runner-prompt.md](./docs/codex-runner-prompt.md) says. Astra reviews its sections too, the owner's one exception to the other-family rule. Any other Codex session stays a reviewer unless the owner says otherwise.

For the writer only, between shipped sections, follow the request-collection step in [the unattended prompt](docs/unattended-prompt.md) before choosing the next ready row. Run `python3 tools/requests.py collect` after the Heliograph check. Keep the runner's claim order and clean checkout rules.

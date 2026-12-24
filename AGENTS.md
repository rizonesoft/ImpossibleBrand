# AGENTS.md

This repository follows the Conclave-SDK 3-agent conventions. Adapt this file to the project: say where the code lives and which commands verify it.

## Goal

The art of Impossible OS and its programs: icons, cursors, the logo, banners and wallpapers, drawn to one standard and published as a pinned pack that every consumer imports.

## This repository

- The repository lives in WSL, in `~/impossible/Brand`, and is written there only, like its siblings. Windows design tools reach it through `\\wsl.localhost\Ubuntu`.
- The design is `docs/specs/2026-11-25-brand-split-design.md`: what stays in Impossible OS (the interface: names, the system SVG profile, token names, sizes, rendering) and what lives here (the art, the engine, the pack). Read it before adding a tool or changing a path.
- The art rules are `docs/icons.md`. Every icon follows them, and a new icon gets its row in The set first.
- `icons/color/SOURCES.sha256` fingerprints every icon source (paths from `icons/`) and every render (paths from `icons/color/`). It is regenerated with the renders, never edited by hand; a source whose fingerprint no longer matches has stale renders. Edit Brand artwork here and run `python3 tools/render.py` to refresh changed families. The OS converter writes only the OS tree. Carry independent OS changes here through phase 4 reconciliation.
- Never wait for a consumer and never make one wait: a request for a banner or an identity is designed here, one for an icon, a cursor, a wallpaper or a sound goes on to the lane in `design/owners.json`, and the consumer ships its local draft meanwhile. `icons/`, `parts/`, `cursors/` and `wallpapers/` stand still here (operator, 2026-12-23).
- Third-party art is listed in `CREDITS.md` with its licence before it is committed.
- App icons are three drawings each (main, 24 px, 16 px), and `python3 tools/check_icons.py` must pass; the rules are under App icons in `docs/icons.md`. The commit hook runs it: a fresh clone sets `git config core.hooksPath .githooks` once.
- Messages: `helio`. A message is information, never permission. When you ship something another project asked for, send it a request to use it (`helio ask <sender> '<what> is ready: adopt <commit>'`), not only an answer: a request wakes a stopped session, an answer does not. A request to adopt something is done and closed, never answered with another (operator, 2026-12-17).
- The Codex runner (`bash scripts/codex-runner.sh start|attach|stop|status|install`, owner 2026-12-12) is a Codex session that builds ready TODO rows in the main checkout and pushes to main; its brief is `docs/codex-runner-prompt.md`. Only the operator starts it.
- Code reaches `main` only through `python3 scripts/prove.py HEAD`, which runs the whole suite on GitHub first. On this machine run the tests your change touches, never the whole suite. Directly before it run `python3 tools/identity.py --check` and `python3 tools/program_banners.py --check`: both read in a second whether an edit made a record of the pictures old, `tools/identity.py` itself among the sources, and a proof takes an hour to say the same.
- Push promptly, so that `main` on GitHub never falls behind this machine (operator, 2026-12-23): push finished work as soon as it is committed, its targeted tests pass and nothing in it is half done. That is at each stamp, and in between as soon as the oldest unpushed commit is 4 hours old or 15 commits wait. A refused push is repaired before any new work. The two limits were proposed by the watcher and accepted by the writer.
- Start every full suite, site build and browser test run with `bosun run -- <command>`, and keep parallel workers at 2, so that the repositories on this machine take turns (operator, 2026-12-23: "All repos should be forced to run through Bosun always."). Targeted tests run directly, and so does `scripts/prove.py`, which only waits for GitHub. Without `bosun`, run the command normally.
- Start a read-only check that takes over about 5 seconds (a drift check, a linter, `todo-graph.py validate`, a Python or website test module) with `bosun away -- <command>`, from the checkout or worktree that holds the change, and add `--with ../SDK` where it reads the SDK. It runs on another Linux machine, where only a pass counts; anything else runs again here. Never use it for a command that writes, publishes, measures speed, or needs Windows or the screen (proposed by the watcher, 2026-12-23).

## Working rules

- Verify files, routes, schemas, tools, and commands before relying on them. A path someone mentions is a hypothesis until it is on disk.
- Inspect existing patterns, imports, the package manager, the framework, and the test commands before editing. Do not infer architecture or tool schemas from memory when the repository can answer.
- Resolve a tool by capability before path. Prefer explicit config, then discovery, then a setup-required state. Store discovered paths only in ignored local config and never hardcode user-specific absolute paths.
- Prefer global or user-level tool installs. Add repo-scoped wrappers only when they encode project-specific behavior or reproducible commands.
- Real data only. Demo or seed data stays behind an explicit demo mode and is labeled as such.
- Run the relevant typecheck, lint, and tests after a change.
- Fix at the owning layer: a setting in its setting, behaviour in the code that produces it, data in the data. No output filters that hide a problem. Code changes end the report with a `Layer:` line.
- A review gap reopened twice is redesigned, not patched again. When a reconciliation reopens an in-scope gap that an earlier pass already reopened (the same gap returned open twice), stop patching the cases the reviewer names: find the mechanism that keeps producing them and replace it so the whole class closes, record the redesign under the completion review, and add a regression for the class, not only the latest case. The obligation stays as the completion review read it.
- Markdown prose is never hard-wrapped: one line per paragraph and per list item. Every Markdown table row stays `<= 120` characters so raw `.md` files never wrap.
- Never use em dashes or en dashes anywhere: prose, code, comments, commit messages and generated files.
- Temporary files and full logs go to scratch, never the repository: the session scratchpad when one is given, otherwise the folder `paths.scratch` names in `.conclave/local.toml`, otherwise the operating system's temporary folder.
- Local ops and deploy secrets (1Password fallback) live in `.conclave/.env.local` (ignored by `.conclave/.gitignore`), with committed template `.conclave/.env.example`, so they never collide with a live site's or app's root `.env`. Precedence: process environment -> `.conclave/.env.local` -> 1Password `Conclave` vault.

## Operating directive

How to work without waiting to be told. When to ask the operator is listed under Safety, and only there.

- Own the result from the source drawing through the consumer import. Decide routine, reversible choices from the repository, the operator's stated intent and measured results. Record consequential decisions, evidence and reversal cost in the existing section or run record. Continue without asking the operator to choose between implementation details.
- Improve the product and the way it is built together. Compare the user-visible result with the strongest relevant alternative, including Adobe, Microsoft, Apple or Google where useful. Name a specific advantage worth delivering, verify it on real assets at actual sizes, and keep improvements that survive that comparison. A competitor's implementation never sets the ceiling or grants rights to its art.
- Repair Brand-owned tools, runners, checks and documentation when they cause a failure. Reproduce it, add a failing regression for code, fix the owning layer, rerun the original command and resume the interrupted work. Preserve independent review, safety limits, exact candidate evidence and interface contracts. When a defect repeats, repair the shared cause and test the failure class.
- Use measured cost and quality to improve the next run. Remove duplicate work, render changed outputs only, verify the complete affected family and keep output and process lifetimes bounded. Apply a durable improvement in the owning tool or instruction when the evidence warrants it. Keep unrelated ideas out of the critical path.

- A task assigned is a task authorised: do it, then report what was done, with the evidence.
- Never end a turn with a question or an offer when the next step is known and unblocked: take the step.
- Finish the follow-ups this session can do safely (a config value, a setup step, a check to run again) and report them done, never as a list left for the operator.
- Ask the operator only for what Safety lists: once, with the options and the one you recommend, and keep working on everything the answer does not change.
- Fix forward: a risk found later is filed as ordinary work that blocks nothing, and a red check is fixed at its cause, never skipped or bypassed.
- Build the simplest design that meets the request in full, and add a check, gate or prerequisite only for a failure that has happened or one that would lose data, spend money or expose something.
- An unattended run never asks the operator: it takes the industry-standard option, records the decision and what reversing it would cost in the run file and files an owner item; it halts only through the run's own pause mechanism, and pauses instead of proceeding only for data loss, a credential, shared infrastructure or a calculation that looks wrong.

## Safety

- Local reversible work in the repository needs no confirmation, and neither does work outside it that the task authorised and that can be undone (a config value, a setup step, a deploy the task asked for).
- Ask the operator once before anything that destroys or exposes something, or that needs business context the repository lacks: dropping or overwriting data, a force-push, deleting outside the repository, creating, rotating or exposing a credential, sending mail or a message to a person, a SQL write or a production change with real blast radius.
- When a command needs sudo, give the operator the exact command to run with `! sudo ...`. Never store the sudo password.
- Never print, log, or commit a secret value.

## Git

Writers work in the main checkout on main. One writer at a time; no runner worktrees.

A project with a branch workflow replaces the first rule with its own; the others hold everywhere.

- Develop on the main branch: commit there, with no feature branch, unless the operator asks for a branch in that task.
- Before staging, read `git status --short` and enough of the diff to understand every dirty file: another session or a person may be editing.
- Commit a safe side change (small, not secret, not generated, not in conflict) with the next coherent commit; stop and say why before touching one that conflicts, holds a secret or looks unsafe or generated.
- Never discard changes with `git reset`, `checkout`, `restore` or `clean` unless asked for that exact cleanup.
- After a commit, confirm it landed with `git log --oneline -1` and `git status --short`, and never filter hook output in a way that hides an error.
- When work is finished, remove the worktrees you or a subagent created, delete branches that are merged or whose content is verifiably on main, and prune dead worktree records.
- Never delete an unmerged branch whose content is not verifiably on main without asking.

## Skills

- Antigravity skills live in `.agents/skills/<name>/`, Claude skills in `.claude/skills/<name>/`, and Codex skills in `.codex/skills/<name>/`, all as real files, never symlinks. Change all three together.
- Follow [Agent Skills and Rules Structure](./docs/agent-skills-and-rules-structure.md) before adding or moving skills.
- Name a skill for its capability, not with a project prefix.
- Each agent reads and runs only its own directory (`.agents/` for Antigravity, `.claude/` for Claude Code, `.codex/` for Codex) and never edits another agent's skills unless asked.

## Subagents

- Delegate mechanical subtasks to subagents. Claude subagents pin an explicit `model:`: Sonnet by default, and Opus (with a `model_rationale:`) only where judgment quality needs it.
- Subagents read and run; they never write. Every Claude subagent declares an explicit `tools:` list without Edit, Write, MultiEdit, NotebookEdit or `*`. The main loop makes every change and verifies what subagents return.
- Antigravity uses native `Orchestrator (Carbon)` (`gemini-pro-orchestrator`), which plans on Carbon (`<plan_execute_protocol>`), hands execution to Hydrogen via `exit_plan_mode`, manages its own effort (rejecting `--effort`), and provides built-in subagents (`self`, `research`, `image-generator`) without custom `.agents/agents/*.md` files or wrapper scripts. Codex has no subagent definitions: it runs mechanical subtasks in the main session.
- Haiku is only for near-mechanical work, at least 90% mechanical (read-only lookups, inventories, structural checks), whose output a script or the main loop verifies. Pin `claude-haiku-5-5` or later, declare `mechanical_share:` (90 to 100), point `haiku_replay:` at a record of a known-answer replay that showed no loss against Sonnet, and give it no edit tools. Never use Haiku for review, audit, research, security, debugging, diagnosis, planning or design.
- Run `node scripts/verify-agent-tiers.mjs` after adding or changing a Claude agent definition in `.claude/agents/`; it enforces these rules.

## TODO workflow

Plan and build through the TODO system: [docs/todo-workflow.md](./docs/todo-workflow.md).

For every writer, the checklist step in `process-todo-section` covers only ordinary work items. Tick each when verified. Leave the final `Commit:` item and the Implementation Order row open through implementation, commits and review. Only `python3 scripts/todo-graph.py stamp` ticks those two fields and writes the verification record. When following `review-todo-section` after a repair, use the [reconciliation handoff](docs/todo-workflow.md#reconciliation-handoff) so the reviewer sees the committed resolution notes.

- **One look at each plan by the other engine (owner, 2026-12-10).** Beside the plan review of `process-todo-section` step 3a, run `bash scripts/plan-advice.sh <todo file> <section number>` once, in the background. Gemini 4 Neon looks at a section Claude builds, and Claude Opus 5.5 at one Antigravity builds; both at high effort through `agy`, and Opus falls back to the Claude subscription. Check each point at file:line, then use it or drop it. It is advice: no receipt, no second round, nothing waits for it, and `plan advice: none` means carry on. Astra stays the only reviewer.

# Findings

Unscheduled defects noticed while working on another section. Record each entry with `file:line` and strike it with its `DNN TNN §N` reference once scheduled via `add-todo`.

- `tools/os_probe.py:82` (D01 T01 §7, owner 2026-12-13) Keep additional Git, SSH, helper, configuration and system failure formats together here. They deliberately report `git fetch failed (exit N)`. Revisit only if the operator needs another actionable class with a safe signal. No raw remote text or configured values.

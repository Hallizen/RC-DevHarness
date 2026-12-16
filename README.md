# RC DevHarness

**A lightweight, Markdown-based development framework for AI-assisted software engineering.**

Keep the current task, project state, verification evidence and next action in files that can be inspected and handed to another session.

## Status: initial experimental MVP

RC DevHarness is an initial experimental MVP for one active writer. Hallizen's original materials are licensed under the [MIT License](LICENSE), Copyright (c) 2026 Hallizen. ECC-derived material retains its original MIT terms and attribution in [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES.md).

## What the MVP provides

- Project context management and persistent state/history.
- One-writer task scope and ownership.
- Selective testing, evidence-based review and verification.
- Checkpoint, STOP, RESUME and safe session handoff.
- Project templates and a synthetic documentation project.

Start with [QUICKSTART](docs/QUICKSTART.md), then [ADOPTION](docs/ADOPTION.md). Canonical project rules come from [templates/AGENTS.md](templates/AGENTS.md); client guides reference that same source. The [procedures](procedures/context.md) expand the workflow without adding another permission system.

No installer, hooks, MCP, runtime service, API key, graph index or third-party tool is required. Git observations are useful when a project uses Git; filesystem-only projects record Git as not applicable. Use the project's existing tools rather than installing a toolchain for this framework.

## Optional handoff check

With Python 3.9+ installed, run this from an adopted project root before handing a task to another session.

```sh
python3 devharness/tools/check_handoff.py docs/tasks/DOC-1.md
```

Replace the example path with your task file. On Windows, use `py -3` in place of `python3`. The rest of DevHarness still works without Python.

Use the [task template](templates/tasks/TASK.md) labels exactly, with one value on the same line after each colon. The checker looks for task ID, status, owner, goal and decision source, allowed paths, exclusions, acceptance criteria, next action and minimum reading. It skips fenced examples and reports missing or repeated labels, empty values and common placeholders.

- Exit 0 means all nine fields have values. Review authorization, evidence and correctness separately.
- Exit 1 means the handoff needs attention. For example, the unchanged template reports `line 5: fill in Owner`.
- Exit 2 means invalid arguments or a file that could not be read as UTF-8.

The check reads one local file and reports field names without their values. It uses only the standard library. To run its tests from the DevHarness repository root, use `python3 -m unittest discover -s tests -v`.

## Compatibility and limits

File-based adoption has targeted fixture checks summarized in [EVIDENCE](docs/EVIDENCE.md). Independent cold-start client compatibility has not been established. Read the individual guides for [Codex](adapters/codex/README.md), [Claude Code](adapters/claude-code/README.md), [Grok Build](adapters/grok-build/README.md) and [Cursor](adapters/cursor/README.md).

These are instructions and records, not a security boundary, Git lock or runtime orchestrator. They do not authorize commit, push, publication or delegation. See [LIMITATIONS](docs/LIMITATIONS.md), [EVIDENCE](docs/EVIDENCE.md), [PROVENANCE](PROVENANCE.md) and the [roadmap](ROADMAP.md).

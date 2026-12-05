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

## Compatibility and limits

File-based adoption has targeted fixture checks summarized in [EVIDENCE](docs/EVIDENCE.md). Independent cold-start client compatibility has not been established. Read the individual guides for [Codex](adapters/codex/README.md), [Claude Code](adapters/claude-code/README.md), [Grok Build](adapters/grok-build/README.md) and [Cursor](adapters/cursor/README.md).

These are instructions and records, not a security boundary, Git lock or runtime orchestrator. They do not authorize commit, push, publication or delegation. See [LIMITATIONS](docs/LIMITATIONS.md), [EVIDENCE](docs/EVIDENCE.md), [PROVENANCE](PROVENANCE.md) and the [roadmap](ROADMAP.md).

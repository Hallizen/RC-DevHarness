# Claude Code adoption

Documentation checked: 2026-12-05. Official source: [project memory and instructions](https://code.claude.com/docs/en/memory).

## Documented mechanism

The documentation describes CLAUDE.md and version/settings-dependent AGENTS.md loading. It also documents importing AGENTS.md from CLAUDE.md with `@AGENTS.md`. Auto memory is distinct from repository instructions; neither replaces project evidence.

## Proposed adapter

Adopt the canonical root AGENTS.md using [ADOPTION](../../docs/ADOPTION.md). If the exact client configuration needs a CLAUDE.md entry point, review [CLAUDE.md.example](CLAUDE.md.example), then place that single import at the target project root. Preserve an existing CLAUDE.md and its valid requirements. The example is not active in this package and adds no independent policy. Verify actual loading/precedence rather than assuming AGENTS.md support from the product name.

## Acceptance and current status

Actual independent cold-start compatibility: **NOT RUN**. No client-specific installation or global configuration was performed for this MVP. To establish compatibility later, record the exact client version/surface and effective settings, confirm which instruction files loaded in a genuinely new session, run the bounded toy task, check preservation and verification reporting, then save evidence and limitations. Explicit file reading remains a manual fallback.

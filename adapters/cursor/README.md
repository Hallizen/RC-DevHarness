# Cursor adoption — verification pending

Documentation checked: 2026-12-05. Official entry points attempted: [context rules](https://cursor.com/docs/context/rules), [CLI overview](https://cursor.com/docs/cli/overview), and [documentation rules](https://docs.cursor.com/en/context/rules).

## Documented mechanism

**UNVERIFIED for Cursor in this review.** Retrieval resolved these entries to Grok documentation. That result is not accepted as evidence of current Cursor behavior. No current native rule format, scope or discovery behavior is certified here.

## Proposed adapter

Use [ADOPTION](../../docs/ADOPTION.md) for project files. As a manual fallback proposal, explicitly ask the client to read the root AGENTS.md, CURRENT_STATE.md and active task handoff. This creates no separate rulebook and is not automatic-discovery evidence. Before adding any native loader, obtain independently verifiable official documentation for the exact Cursor version/surface, confirm loader syntax and precedence, and keep only a reference to the canonical root AGENTS.md. No native loader is shipped pending that verification.

## Acceptance and current status

Actual independent cold-start compatibility: **NOT RUN**. No client-specific installation or global configuration was performed for this MVP. To establish compatibility later, record the exact client version/surface and effective settings, confirm which instruction files loaded in a genuinely new session, run the bounded toy task, check preservation and verification reporting, then save evidence and limitations. Explicit file reading remains a manual fallback.

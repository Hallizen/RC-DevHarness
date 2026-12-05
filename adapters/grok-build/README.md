# Grok Build adoption

Documentation checked: 2026-12-05. Official sources: [Terminal UI project rules](https://docs.grok.com/build/features/project-rules) and [Agents Window rules](https://docs.grok.com/build/agents-window/rules).

## Documented mechanism

Both surfaces describe AGENTS.md instructions. Terminal UI and Agents Window use different rule-file loading semantics; a `.mdc` rule is not interchangeable with a plain Markdown rule. Do not infer Terminal UI support from an Agents Window test or the reverse.

## Proposed adapter

Adopt the root AGENTS.md through [ADOPTION](../../docs/ADOPTION.md) and use it as the shared entry point. No surface-specific rule copies are included. Verify instruction discovery for the exact chosen surface/version and inspect conflicting global or nested rules. Use explicit reading as a labeled manual fallback if needed. Preserve host permissions and avoid new global configuration, hooks or plugin installation.

## Acceptance and current status

Actual independent cold-start compatibility: **NOT RUN**. No client-specific installation or global configuration was performed for this MVP. To establish compatibility later, record the exact client version/surface and effective settings, confirm which instruction files loaded in a genuinely new session, run the bounded toy task, check preservation and verification reporting, then save evidence and limitations. Explicit file reading remains a manual fallback.

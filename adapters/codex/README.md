# OpenAI Codex adoption

Documentation checked: 2026-12-05. Official entry: [AGENTS.md guidance](https://developers.openai.com/codex/guides/agents-md); the retrieved page resolved to [ChatGPT Learn](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

## Documented mechanism

The official guidance describes repository/path-scoped AGENTS.md instruction discovery, with overrides and user-level instructions that can affect the effective result. This does not prove that a particular workspace loaded this package.

## Proposed adapter

Use the adopted root AGENTS.md from [ADOPTION](../../docs/ADOPTION.md). No second Codex-specific policy file is supplied. Start from the intended project root and inspect effective instruction sources, including any overrides. Do not alter global settings to make the test pass. Where discovery is unavailable, explicitly ask the client to read root AGENTS.md, CURRENT_STATE.md and the active handoff; label that fallback.

## Acceptance and current status

Actual independent cold-start compatibility: **NOT RUN**. No client-specific installation or global configuration was performed for this MVP. To establish compatibility later, record the exact client version/surface and effective settings, confirm which instruction files loaded in a genuinely new session, run the bounded toy task, check preservation and verification reporting, then save evidence and limitations. Explicit file reading remains a manual fallback.

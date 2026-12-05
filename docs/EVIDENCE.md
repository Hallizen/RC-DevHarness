# Evidence and acceptance

Use the adopted [testing policy template](../templates/TESTING_POLICY.md) for status definitions. A useful record states: task, date/time/timezone, check ID, actual command or manual method, environment, relevant content baseline/dirty state, criterion, outcome, evidence path and limits.

Keep four questions distinct:

1. Does the package stand alone as files and procedures?
2. Was a behavior or check actually executed in a bounded fixture?
3. Did a particular client load the rules automatically in a new session?
4. Did the client complete the task correctly under those rules?

Passing one does not establish the others. A separate process reading checkpoint files is a filesystem rehearsal. It is not an independent assistant cold start. An explicit instruction to read AGENTS.md is a manual fallback, not native discovery.

## Low-cost acceptance scenario

Adopt the framework in the synthetic toy project. Inventory existing staged/unstaged/untracked work; restrict the task to its designated documentation file and task records. Edit the authorized file, perform selected documentation checks, save state/history/handoff and STOP. Re-read the saved records in a separate process, reconcile the working tree and identify the permitted next action without changing unrelated files.

Check that new files are reviewed, prior changes remain byte-identical, status labels match actual evidence, and no commit/push is inferred. Include a drift case where a file changes after checkpoint; reconciliation must identify it before dependent work. Do not reset that file to make the scenario pass.

For client acceptance, record exact client version/surface/settings, initial instruction sources, actual new-session behavior, task result and artifact availability. Unavailable clients remain NOT RUN. This MVP makes no verified cross-client support, token-saving or runtime-performance claim.

## Initial preparation verification — 2026-12-05

The initial standalone package preparation recorded **20 targeted checks PASS** in a synthetic documentation fixture. These were bounded file/procedure checks, not application tests or independent client acceptance.

- Standalone adoption used the package and a synthetic toy project without requiring the application repository.
- Task scope, canonical file routing, selective verification and absence of implicit commit/push permission were checked.
- Pre-existing staged, unstaged and untracked changes were preserved during the task.
- A same-session STOP/RESUME simulation used a separate Python process to reconcile saved records. Injected drift was detected and left unchanged. This was **not an independent assistant session**.
- Link, file-level provenance, privacy and publication-package integrity checks passed; 50 relative links/anchors were checked in that preparation snapshot.

The initial privacy pattern produced false positives for legitimate adapter/documentation references; its specificity was corrected. Review also found a link that broke after copying the toy project; it was corrected and the affected adoption checks were repeated.

An attempted OS-namespace isolation check failed at uid-map setup on a read-only filesystem. OS-level isolation was **NOT RUN**. An application-level file-access guard was exercised; it was not an OS security sandbox.

Independent cold-start compatibility is **NOT RUN** for Codex, Claude Code, Grok Build and Cursor. Cursor's current native mechanism remains **UNVERIFIED**. Application runtime checks were **NOT APPLICABLE** to the documentation-only fixture. Runtime performance and token savings were **NOT MEASURED**. Private preparation reports and logs are not distributed in this repository.

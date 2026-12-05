# Bounded exercise

1. Copy this example to an isolated test directory. Adopt the framework there using the adoption guide. Configure the canonical records without inventing history.
2. Introduce two synthetic pre-existing files: one staged file with an additional unstaged edit when Git is available, and one untracked note. Record their bytes and status. Do not commit.
3. Assign a single writer to TOY-01. Allow `docs/usage.md`, CURRENT_STATE.md, DEVELOPMENT_PROGRESS.md and `docs/tasks/TOY-01.md`. Keep all other paths read-only for the task.
4. Clarify the usage sequence, select the requirements' documentation checks and review the actual changes. Preserve the synthetic pre-existing work.
5. Save actual evidence and the next authorized action in the handoff/state/history. STOP. Re-read files in a separate process for a filesystem RESUME rehearsal. This is not a client cold-start test.
6. Exercise a stale-checkpoint case by changing one synthetic pre-existing file externally after checkpoint. Detect and report the drift; do not repair or discard it automatically.
7. Use a genuinely independent client session only in a separately authorized compatibility test. Otherwise record client cold start as NOT RUN.

An unexpected failure is evidence: record it and correct within scope instead of changing the acceptance criterion. The scenario is a specification, not a pre-recorded PASS.

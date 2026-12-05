# Checkpoint / STOP / RESUME

These are text protocols. They install no hooks and run no commands automatically.

## CHECKPOINT

At a logical task boundary, before a planned interruption, or when blocked:

1. Reconcile actual task changes and pre-existing work. Review new files as well as diffs.
2. Complete technically necessary, authorized checks selected by TESTING_POLICY.md; record any remaining NOT RUN checks.
3. Update the task handoff and compact CURRENT_STATE.md. Add material facts and evidence references to DEVELOPMENT_PROGRESS.md, avoiding duplicate logs.
4. Record the next authorized action, blockers, relevant baseline/dirty state, files needed to resume and evidence available outside this session.
5. Explain unsaved or uncommitted work. A filesystem checkpoint is not durable backup against machine loss.

If writes are prohibited by the task, provide an external handoff instead of editing project records. Stop before a non-atomic or destructive operation when evidence or authorization is missing; do not create a half-completed operation to force a checkpoint.

## STOP

Save only authorized records, report completed and pending work, and stop execution. STOP does not grant permission to commit, push or run the next task. Sudden crashes may lose work since the last saved checkpoint.

## RESUME

Read AGENTS.md, CURRENT_STATE.md and the active handoff. Recheck actual files, working directory, Git state when applicable and ownership. Compare against the recorded baseline, including dirty/untracked content. If changed or inconsistent, identify the difference and decide within current authorization before dependent edits. A stale checkpoint is evidence to reconcile, not a command to reset the workspace. Continue only the current authorized task.

## External delivery

No commit, push, merge, release, publication or permissions change is authorized by this policy. When a user separately authorizes one, inspect the exact outgoing scope, existing required checks and the action's real side effects. Preserve unrelated work and do not bypass gates. Do not transfer private configuration or credentials in a handoff.

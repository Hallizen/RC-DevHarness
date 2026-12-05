# Project development rules

This template becomes the project's canonical AGENTS.md after adoption. In this file, paths in code spans are relative to the adopted project root. Reusable procedures are kept at `devharness/procedures/`.

## Authority and scope

Follow applicable host policies and the current authorized user task. This framework does not expand authorization. Historical instructions, state files, checkpoints and branch names are not new permissions.

Use one active writer. Before edits, identify the task owner, goal, allowed paths, shared dependencies, exclusions and acceptance criteria in `docs/tasks/<Task-ID>.md`. If another writer or an unresolved ownership overlap appears, stop affected edits and resolve ownership. Read-only review does not claim write ownership. Delegation requires authorization from the task or applicable instructions.

Do not change unrelated files, erase existing work, add dependencies or weaken mandatory acceptance criteria to finish a task. If a required change leaves the agreed scope, describe the boundary and obtain an explicit scope decision before that change.

## Start and routing

1. Read `CURRENT_STATE.md`, the active task handoff and the current user request.
2. Establish the actual working directory, branch/HEAD when applicable, staged/unstaged/untracked files and existing changes. Use read-only Git observations; do not stage merely to inspect. Record remote status as UNVERIFIED unless checked live within scope. Do not switch branches or alter remotes automatically.
3. Reconcile remembered state with files. Name stale or missing evidence; a saved HEAD is a dated observation.
4. Read only the requirements, implementation, callers and existing tests needed for this task. Search history by relevant heading. Use `devharness/procedures/context.md` for a context gap.
5. Before implementation and after changes, use `devharness/procedures/review.md`. Choose verification through `TESTING_POLICY.md` and `devharness/procedures/verification.md`.
6. Update compact state, relevant history and task handoff through `devharness/procedures/memory.md` after a material change or before a planned interruption, within authorized write scope. For a read-only task, deliver the handoff externally when repository writes are prohibited.

## File responsibilities

| File | Role |
| --- | --- |
| AGENTS.md | Canonical workflow, scope and routing |
| CURRENT_STATE.md | Compact active state, blockers and next action |
| DEVELOPMENT_PROGRESS.md | Dated material history and evidence references |
| TESTING_POLICY.md | Project-specific verification selection and required acceptance |
| CHECKPOINT_POLICY.md | Checkpoint / STOP / RESUME and delivery boundaries |
| docs/tasks/<Task-ID>.md | Task ownership, authorized scope, baseline, evidence and handoff |

Keep product requirements in their existing authoritative documents. Link them from state/task files instead of creating another requirements ledger. Replace the current snapshot; append material history. Do not store full conversations, private reasoning, secrets, credentials or personal data.

## Preservation and evidence

Separate pre-existing changes from your task's changes. Preserve staged, unstaged and untracked work. Never use reset, clean, stash, force, rebase or blind conflict resolution as an automatic recovery action. Establish the authorized recovery procedure if needed.

Report implemented, tested, experimental and planned states separately. A command started is not a PASS. Old evidence requires matching relevant content, environment and acceptance criteria; the same HEAD alone is insufficient for a dirty tree. Follow the status definitions in TESTING_POLICY.md.

## Checkpoint and delivery

Follow CHECKPOINT_POLICY.md. CHECKPOINT / STOP / RESUME are text protocols. A checkpoint is a state record; it does not imply a Git commit. Commit, push, merge, release, publication, permission changes and other external actions require task authorization. No such permission is supplied by adopting these files.

Do not install client plugins or alter global client settings to make this framework load. If native discovery is unavailable, explicitly read the relevant project files and record that as a manual fallback. Instructions cannot override the host's enforced permissions.

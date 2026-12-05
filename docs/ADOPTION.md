# Adoption and canonical sources

## File placement

First obtain authorization for project documentation changes and inspect existing instructions/state. Merge compatible additions while preserving existing requirements. Resolve conflicts explicitly within the authorized scope.

Copy this framework directory once to the target project's `devharness/` directory. Do not copy an enclosing private workspace, Git directory, remote configuration or unrelated material. The included toy example is just reference material.

For a new project, copy these seed files to the project root:

| Package source | Adopted destination |
| --- | --- |
| templates/AGENTS.md | AGENTS.md |
| templates/CURRENT_STATE.md | CURRENT_STATE.md |
| templates/DEVELOPMENT_PROGRESS.md | DEVELOPMENT_PROGRESS.md |
| templates/TESTING_POLICY.md | TESTING_POLICY.md |
| templates/CHECKPOINT_POLICY.md | CHECKPOINT_POLICY.md |
| templates/tasks/TASK.md | docs/tasks/TASK-TEMPLATE.md |

Create `docs/tasks/<Task-ID>.md` from the task template only for an authorized task. Configure current state, requirements, owner, allowed paths, exclusions, project checks and next action. Do not leave an active task with template fields. Do not invent a baseline or prior history.

The adopted root AGENTS.md is the canonical project rule source. The copy under `devharness/templates/` is an upstream seed, not a second active rulebook. Maintain project changes in the live root files. Reusable procedure paths are rooted at `devharness/procedures/`. Template path examples are interpreted relative to the adopted project root, as their text states.

## Client loading

All client entry points must reference the same root AGENTS.md and file-role routing. Do not create four independent copies of policy. Optional loader examples are proposed and require version-specific validation; see each adapter guide. Never change global settings or install a plugin just for adoption.

## Updating and removal

Review framework updates as changes to seed material. Compare local modifications before adopting them. Do not overwrite live state/history or reset project instructions. Preserve all required [ECC attribution](../THIRD_PARTY_NOTICES.md) when distributing adapted procedures; [PROVENANCE](../PROVENANCE.md) maps their origin.

Removal is a deliberate project change: retain needed history and task handoffs, remove client pointers only when their target is no longer used, and preserve applicable notices in redistributed material. This guide does not authorize deletion.

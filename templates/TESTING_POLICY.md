# Selective testing policy

## Choose checks

Identify changed behavior, direct/indirect dependencies and realistic failure modes. Inspect existing relevant checks and current evidence. Select targeted tests first; include dependent paths and failure/cancellation cases where relevant. Broaden for shared contracts, data formats, packaging, startup or release acceptance when the risk requires it. Never omit mandatory project acceptance merely to reduce cost.

For documentation-only changes, check meaning, links, templates, policy consistency, new-file contents, privacy and preservation. Functional tests are NOT APPLICABLE unless behavior or a specific technical risk justifies them. Do not install a toolchain merely for this framework.

Reuse earlier evidence only after checking relevant file contents (including dirty/new files), environment and acceptance scope. New changes, failures or unresolved risks justify repetition. Avoid repeated successful checks without a reason.

## Project configuration

- Existing targeted commands and their scope: TO BE SET; no command is implied.
- Mandatory acceptance criteria: TO BE SET from the project's actual requirements.
- Environment / platform-specific acceptance: TO BE SET or justify NOT APPLICABLE.
- Expensive, networked or paid operations: require technical need and authorization within the current task. Never launch by default.

## Truthful statuses

| Status | Meaning |
| --- | --- |
| PASS | The stated check actually ran and met its stated criterion; record evidence and limits. |
| FAIL | The stated check ran and did not meet its criterion. Distinguish product failure from infrastructure failure. |
| NOT RUN | The check applies but was not performed; state why and the residual risk. |
| NOT APPLICABLE | The check does not apply to this change; explain why. |
| PENDING USER | A required decision or user-operated acceptance is outstanding; it is not a PASS. |

For every result, record task, date/time, command or manual method, environment, relevant source/content state, actual outcome, evidence availability and untested boundaries. Do not claim a runtime test from source inspection, a client cold start from a same-session simulation, or general compatibility from one fixture.

After a fix, rerun the changed failing path and required dependencies. Report remaining failures and limitations openly. A user accepting limitations does not convert an unrun check into a PASS.

# Evidence-based verification

Use the adopted TESTING_POLICY.md as the sole project-specific test policy. Identify actual changed behavior, direct/indirect dependencies, required acceptance and current evidence before choosing checks.

Use existing targeted tests and relevant failure cases. Broaden when shared contracts or unresolved risk require it. Do not add tools, repeat unrelated successful checks or run expensive operations by habit. Resource-intensive, networked or paid actions require both need and authorization.

Read process results and relevant logs. Distinguish infrastructure failure, product failure and unavailable acceptance. A started command, code inspection, old report or user waiver does not establish a new test PASS. The same HEAD with different dirty content is not the same tested source.

Report the statuses defined in TESTING_POLICY.md with command/method, environment, relevant content state, evidence location, result and limits. Keep platform/device/editor acceptance and independent client discovery separate. Same-session handoff exercises must be labeled simulations.

Record remaining risk and the next authorized action. Successful verification does not authorize publication or the next task.

Provenance: curated adaptation of ECC verification-loop. See [mapping](../PROVENANCE.md) and [MIT notice](../THIRD_PARTY_NOTICES.md).

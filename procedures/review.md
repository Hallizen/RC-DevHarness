# Code and document review

Before implementation, establish the task baseline and read the affected component, callers, shared contracts and relevant tests. Find an existing mechanism before adding another. Include indirect dependencies that could change persistence, data compatibility, startup or user-visible behavior.

After edits, inspect the task's actual diff and staged state, preserving pre-existing work. Read every new/untracked file separately; an ordinary diff may omit its contents. Confirm the allowed scope has not expanded.

Report a defect with a concrete location, trigger, negative result and explanation of why existing protection is insufficient. Separate confirmed defects from hypotheses and style preferences. Zero confirmed findings is a valid outcome. Review failure, cancellation, resource lifetime, compatibility and data preservation where relevant.

For documentation, inspect policy consistency, factual claims, routing, links, privacy and provenance. Do not turn a local review into an unsolicited project rewrite. Use one reviewer by default; delegation follows actual authorization and need, not a mandatory model or agent count.

Select validation through the adopted TESTING_POLICY.md. Record findings and resolution in the task handoff without duplicating full logs.

Provenance: curated adaptation of ECC agents/code-reviewer.md. See [mapping](../PROVENANCE.md) and [MIT notice](../THIRD_PARTY_NOTICES.md).

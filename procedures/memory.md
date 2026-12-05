# Persistent state and handoff

The adopted AGENTS.md defines canonical file roles. Keep CURRENT_STATE.md compact and current. Preserve dated material outcomes in DEVELOPMENT_PROGRESS.md and task-specific ownership, scope and pending work in the active handoff. Requirements stay in their existing authoritative document.

Update records after material work or at a planned checkpoint when those writes are authorized. For read-only tasks, provide an external handoff when project writes are prohibited. Do not create new registries or duplicate requirements just to record an event.

Record actual content/dirty state, evidence availability, blockers and the next authorized action. Mark missing facts rather than reconstructing them. Do not store credentials, personal data, full transcripts or private reasoning. Do not silently rewrite historical outcomes.

On resume, compare stored observations with the current tree. Unsaved files, ignored artifacts and evidence held on another machine may not be available. File memory is independent of an account but is not automatic synchronization, backup or crash recovery.

Provenance: conceptual adaptation of ECC Memory Persistence. No session hooks, transcript capture or Node runtime are included. See [mapping](../PROVENANCE.md) and [MIT notice](../THIRD_PARTY_NOTICES.md).

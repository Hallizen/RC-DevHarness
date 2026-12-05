# Optional extensions roadmap

The current MVP supports one active writer. The following modules are planned only and are not implemented or activated by this package.

| Module | Proposed scope | Required acceptance before a support claim |
| --- | --- | --- |
| Parallel Development | Explicit disjoint task claims, one writer per branch/worktree, shared-file ownership, stale-base handling | Bounded multi-worktree conflict and preservation scenarios; independent-session evidence kept separate |
| Integration Coordinator | Sequential integration of reviewed task results, dependency checks and current global-state reconciliation | Conflicting/stale task snapshots, failed integration and preservation scenarios |
| Development journals | Optional technical history and a separate publication-safe creator journal | Privacy boundaries; no source, internal architecture, algorithms or full development prompts in creator records |
| Client adapters | Version-specific minimal loaders for the canonical project rules | Actual independent cold-start discovery and task acceptance for each client/surface |

No runtime orchestration, dependencies, automatic agents or new permissions are added by this roadmap.

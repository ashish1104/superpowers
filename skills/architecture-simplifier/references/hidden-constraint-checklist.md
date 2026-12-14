# Hidden-Constraint Checklist

Complete for every divergence you intend to classify Remove, Merge, Inline, or Replace. Record each item as cleared, constraint-found, or not-checkable. Any constraint-found changes the classification; any not-checkable forces Investigate.

- Static references: search for all imports, calls, and symbol uses, including tests and scripts.
- Dynamic references: reflection, plugin or entry-point registration, string-based dispatch, dependency injection by name, serialization class names, template or route auto-discovery.
- Configuration and flags: feature flags, environment variables, config files, per-environment overrides.
- Scheduling and operations: cron, CI/CD jobs, deployment manifests, container entrypoints, runbooks, monitoring and alert rules that name the component.
- External consumers: published packages, API clients, webhooks, file formats read by other systems, documentation or issue references, data exports.
- Data and persistence: stored data, migrations, retention or compliance duties, backfills, who reads the table or file.
- Original rationale: git log -S <symbol>, blame, linked PR or issue text, comments, ADRs. Look for why it was added (incident, compliance, scale, platform quirk).
- Nonfunctional duty: does it provide isolation, retry, rate limiting, caching, security, audit logging, or latency behavior that the target must still provide?
- Test signal: do tests exercise it? If yes, state which behavior they protect; if no, note the coverage gap.

If the repository cannot answer items 4 to 6 (for example, production config lives elsewhere), mark not-checkable and ask the user or record a U-xxx.

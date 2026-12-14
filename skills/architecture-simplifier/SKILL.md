---
name: architecture-simplifier
description: Review a repository from first principles, derive the simplest architecture that satisfies verified requirements, check every removal against hidden constraints, run one bounded independent blind-spot review over the target and risky recommendations, then write a validated, safe simplification plan. Use for de-complexing, technical-debt reduction, or refactor roadmaps where earlier reviews felt overconfident. Analysis only unless the user authorizes implementation.
---

# Architecture Simplifier (Evidence-Checked, Independent Blind-Spot Gate)

## Mission

Produce an evidence-based architecture simplification review for the repository in the current working directory.

Start from user-visible behavior and functional requirements, not from current classes, frameworks, services, or folder structure. Design a proportional first-principles architecture, compare it with the implementation, and recommend a safe sequence of simplifications.

The default mode is analysis only. Create or update the review report (and the optional evidence files below), but do not modify application code, tests, dependencies, schemas, deployment configuration, lockfiles, generated files, or runtime behavior unless the user separately and explicitly asks for implementation.

Do not claim a refactor can be guaranteed bug-free. Identify the evidence, tests, migration controls, and rollback steps required to preserve behavior and reduce regression risk.

## Default output

Write the report to `docs/architecture/architecture-simplification-review.md` unless the user supplies another path or the repository has a clear documentation convention. Create parent directories when needed. Update an existing report rather than creating timestamped copies unless the user requests snapshots.

Supporting files in this skill (load each only at the step that needs it):

- `assets/report-template.md`: report structure. The validator depends on its field labels.
- `references/review-rubric.md`: evidence labels, priority criteria, confidence scale, risk and size definitions.
- `references/hidden-constraint-checklist.md`: mandatory checks before any Remove, Merge, Inline, or Replace.
- `references/gate-reviewer-prompt.md`: input contract and prompt for the independent blind-spot reviewer.
- `scripts/inventory.sh`: deterministic repository facts (file inventory, size, churn, test files).
- `scripts/validate_report.py`: mechanical report validator (Step 9).

## Non-negotiable operating rules

1. Read repository instructions first, including applicable `AGENTS.md` files and contribution guidance.
2. Inspect `git status --short` before writing anything. Never reset, discard, overwrite, or reformat unrelated user changes.
3. Treat source code and current architecture as evidence of behavior, not proof that the existing design is necessary.
4. Label every important claim Verified, Inferred, or Unknown using the definitions in `references/review-rubric.md`. Cite repository paths, symbols, tests, configuration, or commands. Never cite a path, symbol, or command you have not actually opened or run.
5. Preserve observable behavior and external contracts unless the user explicitly changes the requirements.
6. Treat a mismatch between current and target architectures as a possible hidden constraint. Complete `references/hidden-constraint-checklist.md` before classifying anything as Remove, Merge, Inline, or Replace.
7. Prefer the fewest justified moving parts, not the fewest files or lines of code.
8. Do not recommend speculative abstractions, services, queues, databases, frameworks, or extensibility.
9. Do not expose private chain-of-thought. Provide audit-ready rationale, assumptions, alternatives, tradeoffs, and evidence.
10. Ask a question only when a blocking unknown exists: one that would flip a P1, cannot be resolved from the repository, and cannot be bounded by an explicit assumption. Otherwise proceed with flagged assumptions.
11. A P1 may not rest on an Inferred or Unknown requirement, contract, or consumer. Downgrade it to Investigate/P2 until evidence is found or the gate clears it.
12. Every P1 states: status-quo cost, what breaks if its key assumption is false, and whether a code revert also reverses data and external effects. Tag unsupported claims [HYPOTHESIS]. [HYPOTHESIS] may appear only in the blind-spot review section and in Unknowns.
13. If the repository has no meaningful automated tests around the behavior a recommendation touches, that recommendation cannot be P1. Create a P0 characterization-test prerequisite and defer the structural change to P2.
14. Record review coverage honestly. Confidence may not exceed what the coverage ledger supports.

## Inputs

Use when available: repository files and git history; product requirements, issues, and acceptance criteria; README and operational docs; tests and fixtures; API specs, schemas, CLI help, routes, UI flows, and integration contracts; deployment, observability, security, privacy, compliance, scale, latency, and availability constraints; a user-supplied scope, report path, or known concern.

If business requirements are missing, reconstruct the smallest defensible set from observable behavior, mark each as Inferred, and state its evidence.

## Workflow

Work in this order: 1 Scope, 2 Requirements, 3 Target, 4 Current map, 5 Compare, 6 Recommend, 7 Roadmap, 8 Draft report, 9 Blind-spot gate, 10 Reconcile and validate, 11 Respond.

### 1. Establish scope and safety

Find the repository root. Read applicable instructions. Check worktree status.

Record scope, exclusions, branch or revision, and date.

Run `scripts/inventory.sh` (or equivalent commands) and save its output as the baseline for counts in the complexity budget. Do not estimate counts that the script can measure.

Exclude vendored, generated, cached, build, dependency, and virtual-environment directories unless they hold project-owned configuration.

Start a coverage ledger: for each major area, record whether it was Read in full, Sampled, or Skipped, and why.

For large repositories, begin with documentation, manifests, entry points, tests, API definitions, schemas, deployment files, and high-churn modules. If a subsystem partition is used with subagents, give each the same evidence rules and merge their ledgers.

### 2. Reconstruct functional requirements

Create a technology-neutral requirements model before designing the target.

Allowed sources at this step: tests, fixtures, API specs, schemas, CLI help, README and docs, UI flows, issue text, and entry points read only to learn externally visible behavior. Do not read internal module structure to decide how the target should be shaped.

Capture primary users and journeys; inputs, outputs, commands, screens, APIs, events, and integrations; business rules and state transitions; data ownership, persistence, retention; scheduled and background behavior; authentication, authorization, privacy, trust boundaries; failure and recovery expectations; verified nonfunctional constraints; external contracts that must stay compatible.

Assign stable IDs (FR-001, NFR-001, INV-001). For each: status (Verified/Inferred/Unknown), evidence, confidence. A queue, service boundary, or framework is not a requirement; describe the behavior it enables.

### 3. Design the first-principles architecture

Using only the requirements model and verified constraints, create the simplest architecture that satisfies them, using capability names rather than current implementation names. Define system boundary, components, deployment units and runtimes, source of truth per kind of state, sync and async flows, integration and trust boundaries, failure handling, and the testing and observability approach.

Justify every database, queue, service, worker, cache, framework, abstraction layer, deployment unit, and duplicated state. Remove anything no requirement justifies.

Prefer a modular monolith, single process, direct calls, one source of truth, and one deployment unit when constraints allow. Do not force this when independent scaling, fault isolation, security boundaries, data residency, latency, platform limits, or team ownership justify separation.

Include a component table, a data-flow diagram (Mermaid when suitable), a complexity budget (deployment units, state stores, queues, runtimes, configuration sources, major frameworks), concise tradeoffs, and serious alternatives considered with reasons for rejection.

### 4. Map the current architecture

Only after the target draft exists, map the implementation: entry points; components, services, workers, jobs, deployment units; databases, files, caches, queues, duplicated state; interfaces; dependency direction; configuration and secret sources; build, test, release, and runtime flows; business-rule ownership; compatibility layers, wrappers, adapters, flags, and migration remnants.

Look for duplicate responsibilities, multiple sources of truth, unnecessary process or network boundaries, pass-through layers, single-implementation abstractions, no-policy framework wrappers, dead paths, redundant synchronization, scattered configuration, dependencies for trivial functionality, legacy code with no active consumer, consolidatable near-duplicates, and architecture built for requirements that no longer exist.

Do not call something redundant only because the target lacks it.

### 5. Compare current and target architectures

Compare across: functional coverage, external contract preservation, component and deployment count, state ownership, communication paths, abstraction depth, operational burden, failure modes, security boundaries, testability, observability, change cost, migration risk.

Classify each major divergence: Keep, Simplify, Merge, Inline, Replace, Remove, Investigate, Defer (definitions as in the rubric).

For every divergence classified Remove, Merge, Inline, or Replace, run the hidden-constraint checklist and record the outcome (cleared / constraint found / not checkable) next to the classification. "Not checkable" forces Investigate.

### 6. Create prioritized recommendations

Give each recommendation a stable ID (ASR-001) and one priority (P0 prerequisite, P1 simplify now, P2 do next, P3 later), applying the criteria in `references/review-rubric.md`.

Each recommendation uses the report template fields: problem and evidence, evidence status, traces to (FR/NFR/INV IDs), proposed end state, requirements and contracts preserved, affected paths, preconditions, risk and blast radius, validation plan, rollback and reversibility, size (S/M/L, no calendar estimates), priority rationale, and for P1s: status-quo cost, key assumption and failure impact, revert-reverses-data.

Favor recommendations that remove whole concepts, state copies, dependencies, processes, deployment units, or maintenance paths. File moves and renames alone are not simplification unless they measurably cut coupling or cognitive load. Prefer a short ranked list over an exhaustive one.

### 7. Build a safe migration roadmap

Small, reversible slices: (1) characterization tests first; (2) capture baselines (commands, outputs, API contracts, schemas, critical performance); (3) compatibility seams only when needed; (4) one structural change at a time; (5) validate after each slice; (6) remove temporary compatibility code after consumers migrate; (7) explicit rollback points and exit criteria; (8) no big-bang rewrite unless the system is demonstrably unrecoverable and the user accepts it.

### 8. Draft the report

Write a complete draft using `assets/report-template.md`. Keep the executive summary concise and the recommendations specific enough for another agent session to implement one without repeating discovery. Mark the draft as "pre-gate" in metadata.

### 9. Blind-spot gate (bounded, independent, once per review)

Run a single adversarial pass. Do not run it in the same reasoning context that produced the draft when a subagent or fresh session is available.

Scope (exactly this set): the target architecture, all draft P1s, and any P0/P2 that removes code, data, interfaces, or deployment units. Do not review other P2/P3 items.

Independent reviewer:

- Start a fresh subagent or session using `references/gate-reviewer-prompt.md`.
- Provide only: the requirements model, the target architecture, the in-scope recommendations with their cited evidence, the status-quo cost statements, and read access to the repository. Do not provide your private reasoning, prior drafts, or the executive summary.
- If no subagent or fresh session is available, run the pass yourself after re-reading only the in-scope sections, and record "self-run gate (reduced independence)" in metadata. Cap Overall confidence at Medium in that case.

Rules for the pass:

- Return at most 3 material findings. Fewer or none is acceptable. Never manufacture objections.
- Lenses (apply internally, report only material findings): (a) false assumption that flips a recommendation; (b) hidden maintenance, migration, or latency cost versus status quo; (c) credible failure chain; (d) reversibility, including whether code revert reverses data or external effects; (e) lock-in narrowing future options; (f) pre-mortem: assume the change shipped and failed, and name the most plausible cause.
- Label each finding Verified fact (with path, symbol, test, or command), Inference (assumptions explicit), Unknown, or [HYPOTHESIS]. Never invent paths, benchmarks, or limits.
- Format per finding: Finding / Basis / Decision relevance / Smallest useful response. End with Bottom line. If none: "No material additional concerns found within the reviewed scope. This is not a guarantee of correctness."
- Do not recurse, do not review revisions, do not start implementation.

### 10. Reconcile and validate

The orchestrating agent applies one disposition per finding:

- Changes recommendation: downgrade the affected item to Investigate or P2, add a U-xxx unknown, state the smallest useful check.
- Warrants precaution: keep priority, add a P0 prerequisite, validation gate, or rollback step.
- Accepted uncertainty: keep, with explicit rationale in section 11a.

Then:

- Update the executive summary, roadmap, complexity budget, and metadata so they match the post-gate priorities. Change "pre-gate" to "post-gate".
- Recalibrate Overall confidence using the rubric: High only if zero blocking unknowns remain on P1s, coverage supports it, and the gate was independent.
- Verify manually: every Verified FR maps to the target; every P1 preserves identified contracts; the target was derived independently of the current structure; divergences were checked for hidden constraints; unknowns are explicit; simplification is distinguished from ordinary cleanup; no application or infrastructure files changed.
- Run `python scripts/validate_report.py <report-path> --repo-root ..` Fix every ERROR and re-run. Review each WARN and either fix it or note why it stands. Do not edit the validator to make a report pass.

### 11. Respond to the user

State: the report path; the top P0 and P1 findings; important unknowns and risks; gate independence (independent or self-run) and the validator result; coverage gaps; whether any files other than the report changed.

Do not implement recommendations unless the user explicitly requests a specific recommendation or phase.

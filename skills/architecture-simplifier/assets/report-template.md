# Architecture Simplification Review

## 1. Review metadata

| Field | Value |
|---|---|
| Repository | |
| Revision or branch | |
| Review date | |
| Scope | |
| Exclusions | |
| Report mode | Analysis only |
| Overall confidence | High / Medium / Low |

**Report status:** pre-gate (change to post-gate after Step 10)

**Gate independence:** independent | self-run gate (reduced independence)

**Overall confidence:** High / Medium / Low (High only if zero blocking unknowns remain on P1s, coverage supports it, and the gate was independent)

## 2. Executive summary

Summarize the first-principles target, the largest unnecessary sources of complexity, the safest high-value changes, and the principal risks or unknowns.

### Priority snapshot

| Priority | Count | Main theme |
|---|---:|---|
| P0, prerequisite | | |
| P1, simplify now | | |
| P2, do next | | |
| P3, later or optional | | |

## 3. Evidence and review coverage

### Reviewed

List important documentation, entry points, manifests, tests, schemas, interfaces, deployment files, and runtime paths reviewed.

### Not reviewed or incomplete

List areas not inspected and explain how they affect confidence.

### Evidence conventions

- **Verified:** Directly supported by repository evidence or user-provided requirements.
- **Inferred:** Strongly suggested by behavior or implementation but not explicitly specified.
- **Unknown:** Requires confirmation or runtime evidence.

## 4. Technology-neutral requirements

### Actors and user journeys

| ID | Actor or journey | Required behavior | Status | Evidence | Confidence |
|---|---|---|---|---|---|
| FR-001 | | | Verified | | |

### Functional requirements

| ID | Requirement | Status | Evidence | Confidence |
|---|---|---|---|---|
| FR-001 | | Verified | | |

### Nonfunctional constraints

| ID | Constraint | Basis | Evidence | Confidence |
|---|---|---|---|---|
| NFR-001 | | Verified | | |

### Behavioral and data invariants

| ID | Invariant | Why it must remain true | Status | Evidence |
|---|---|---|---|---|
| INV-001 | | | Verified | |

### External contracts

Document APIs, CLI commands, file formats, database compatibility, events, integrations, URLs, authentication behavior, and observable outputs that simplification must preserve.

## 5. First-principles architecture

### Design objectives

State the smallest set of architectural properties needed to satisfy the requirements.

### System boundary and capabilities

Describe technology-neutral capabilities and external actors.

### Target components

| Component or capability | Responsibility | State owned | Interfaces | Why it must exist |
|---|---|---|---|---|
| | | | | |

### Target data flow

```mermaid
flowchart LR
    A[Actor] --> B[System capability]
```

### Target deployment and operational model

Describe processes, deployment units, persistence, background work, configuration, observability, security, backup, and recovery.

### Target complexity budget

| Dimension | Target count | Justification |
|---|---:|---|
| Deployment units | | |
| Runtime processes | | |
| Languages or major runtimes | | |
| Authoritative state stores | | |
| Caches | | |
| Queues or event buses | | |
| Scheduled jobs | | |
| Configuration sources | | |
| Major application frameworks | | |

### Design rationale and tradeoffs

Provide concise, auditable reasons for the selected boundaries and mechanisms. Do not provide private chain-of-thought.

### Alternatives considered

| Alternative | Potential benefit | Reason rejected or deferred |
|---|---|---|
| | | |

## 6. Current architecture

### Current components and responsibilities

| Component | Responsibility | State | Interfaces | Evidence |
|---|---|---|---|---|
| | | | | |

### Current data flow

```mermaid
flowchart LR
    A[Actor] --> B[Current entry point]
```

### Current operational model

Describe runtime processes, deployment units, stores, queues, jobs, configuration, release flow, monitoring, and recovery.

### Current complexity budget

| Dimension | Current count | Notes |
|---|---:|---|
| Deployment units | | |
| Runtime processes | | |
| Languages or major runtimes | | |
| Authoritative state stores | | |
| Caches | | |
| Queues or event buses | | |
| Scheduled jobs | | |
| Configuration sources | | |
| Major application frameworks | | |

## 7. Current versus first-principles comparison

### Requirement traceability

| Requirement | Current implementation | Target implementation | Contract preserved? | Gap or concern |
|---|---|---|---|---|
| FR-001 | | | Yes / No / Unknown | |

### Architecture comparison

| Dimension | Current | Target | Evaluation |
|---|---|---|---|
| Functional coverage | | | |
| Component boundaries | | | |
| State ownership | | | |
| Communication | | | |
| Dependency depth | | | |
| Operational burden | | | |
| Failure modes | | | |
| Security boundaries | | | |
| Testability | | | |
| Observability | | | |
| Change cost | | | |

### Divergence classification

| Area | Classification | Evidence | Decision |
|---|---|---|---|
| | Keep / Simplify / Merge / Inline / Replace / Remove / Investigate / Defer | | |

## 8. Prioritized recommendations

### Recommendation summary

| ID | Priority | Recommendation | Disposition | Value | Risk | Size | Dependencies |
|---|---|---|---|---|---|---|---|
| ASR-001 | P1 | | Merge / Remove / Inline / Replace / Other | High / Medium / Low | High / Medium / Low | S / M / L | |

### Detailed recommendations

### ASR-001: Recommendation title

- **Priority:**
- **Size:**
- **Evidence status:**
- **Traces to:**
- **Problem and evidence:**
- **Proposed end state:**
- **Preserved requirements and contracts:**
- **Affected paths:**
- **Preconditions:**
- **Dependencies:**
- **Risk and blast radius:**
- **Validation plan:**
- **Rollback:**
- **Priority rationale:**
- **Status-quo cost:** (P1 only)
- **Key assumption and failure impact:** (P1 only)
- **Revert reverses data effects:** (P1 only: yes / no / partly)

Repeat for each recommendation. Headings must stay `### ASR-xxx` and field labels exact: the validator depends on them.

## 9. Safe migration roadmap

### Phase 0: Safety net and baselines

List characterization tests, contract snapshots, fixtures, schema checks, runtime baselines, and observability needed before structural changes.

### Phase 1: P1 reversible simplifications

| Order | Recommendation | Change slice | Validation gate | Rollback point | Exit criteria |
|---:|---|---|---|---|---|
| 1 | ASR-001 | | | | |

### Phase 2: P2 dependent simplifications

| Order | Recommendation | Dependency | Validation gate | Exit criteria |
|---:|---|---|---|---|
| 1 | | | | |

### Phase 3: Cleanup and removal

List temporary adapters, flags, duplicate paths, dependencies, configuration, and documentation to remove after migration.

## 10. Validation matrix

| Contract or invariant | Baseline evidence | Test or command | Expected result | Recommended phase |
|---|---|---|---|---|
| INV-001 | | | | |

Include the repository's exact test, lint, type-check, build, migration, and end-to-end commands when known.

## 11. Risks, unknowns, and decisions required

| ID | Question or risk | Why it matters | Evidence needed | Blocks |
|---|---|---|---|---|
| U-001 | | | | ASR-001 / None |

## 11a. Blind-spot review (independent gate, max 3 findings)

Record the single Step 9 pass over the target and risky recommendations here. Do not add a section per lens.

**Scope:** [Target + P1s reviewed, evidence limits]

1. **Finding:** [Material overlooked consideration]
   **Basis:** [Verified fact with path / Inference + assumptions / Unknown / [HYPOTHESIS]]
   **Decision relevance:** [Downgraded ASR-xxx to Investigate/P2 / Added P0 prerequisite / Accepted uncertainty with rationale]
   **Smallest useful response:** [Bounded precaution, simpler option, or check]

**Bottom line:** [Whether findings materially change P1s.]

If none: "No material additional concerns found within the reviewed scope. This is not a guarantee of correctness."

Also update §1 Overall confidence: High only if zero blocking unknowns remain on P1s after this gate.

## 12. Deferred or rejected ideas

Document tempting changes that should not be done now, with reasons. This prevents future sessions from repeatedly proposing low-value rewrites.

## 13. Recommended next action

Name the single safest, highest-value next step. Do not implement it in analysis-only mode.

## Appendix A: Evidence index

| Claim | Repository evidence |
|---|---|
| | |

## Appendix B: Commands executed

List material inspection and validation commands, excluding noisy exploratory commands when they add no audit value.

# Architecture Simplification Review Rubric

Use this rubric to evaluate both the current and first-principles architectures. Apply it proportionally to the project. A small local utility should not be judged by distributed-system expectations, and a regulated multi-tenant service should not be reduced past its required controls.

## 1. Functional sufficiency

Check whether the architecture supports every verified user journey, business rule, state transition, external contract, and recovery path.

Warning signs:

- Features that exist only through incidental coupling
- Business rules duplicated across interfaces
- Hidden behavior not covered by tests or documentation
- Target architecture that omits a background job, migration behavior, or integration contract

## 2. Component necessity

For each component, ask:

1. What verified requirement does it satisfy?
2. What breaks if it is removed or merged?
3. Is the boundary required for scale, security, fault isolation, ownership, latency, data residency, or technology capability?
4. Can the same behavior be achieved inside an existing boundary with less coordination?

Possible simplifications:

- Merge services that always deploy and scale together
- Inline pass-through layers with no policy or substitution need
- Collapse one-implementation interfaces when no near-term boundary requires them
- Replace custom plumbing with a capability already present in the chosen platform

## 3. State simplicity

Prefer one authoritative source for each fact.

Inspect:

- Databases and tables
- Local files
- Caches
- Queues and event logs
- Search indexes
- Client-side state
- Derived reporting stores
- Configuration that acts like application state

Warning signs:

- Dual writes without reconciliation
- Multiple editable copies of the same fact
- Cache used as a source of truth
- State copied across services solely because of an unnecessary service boundary
- Complex invalidation for low-value caching

## 4. Communication simplicity

Prefer direct in-process calls when no verified boundary requires remote communication.

Justifications for asynchronous or remote communication can include:

- User request latency must be decoupled from long work
- Independent scaling is demonstrated
- Failure isolation is required
- External systems dictate the protocol
- Delivery guarantees or durable buffering are actual requirements

Warning signs:

- Queue plus worker for work that is fast, local, and naturally transactional
- HTTP between components that always run together
- Event choreography that obscures a simple sequence
- Multiple serialization layers inside one trust boundary

## 5. Dependency and abstraction depth

Measure the number of concepts a maintainer must understand to change one feature.

Warning signs:

- Controller to service to manager to provider to adapter with no distinct policy at each layer
- Wrapper around a framework that merely renames its API
- Generic infrastructure built for one use case
- Multiple dependency-injection systems
- Libraries retained for one trivial helper
- Domain logic embedded in framework callbacks or transport code

Do not remove an abstraction that protects a real volatile boundary, security policy, external integration, or test seam.

## 6. Deployment and operational burden

Count and justify:

- Deployment units
- Runtimes and language ecosystems
- Databases and queues
- Scheduled jobs and workers
- Configuration sources
- Secret stores
- CI pipelines
- Release paths
- Monitoring systems
- Recovery procedures

The target should reduce these counts when requirements do not justify them.

## 7. Failure modes and recovery

Simpler architecture should usually reduce partial failures and coordination states.

Check:

- Transaction boundaries
- Retry behavior
- Idempotency
- Timeouts
- Poison messages
- Partial deployment compatibility
- Backup and restore
- Data migration rollback
- External dependency degradation

Removing a boundary can improve reliability, but never erase a required isolation or recovery property.

## 8. Security and trust boundaries

Do not simplify across a required security boundary merely to reduce component count.

Check:

- Authentication and authorization enforcement
- Tenant or user isolation
- Data classification
- Secret access
- Network exposure
- Privilege separation
- Auditability
- Compliance and residency requirements

## 9. Testability and change safety

A recommendation is not ready for P1 when critical behavior cannot be observed or verified.

Useful safety nets include:

- Characterization tests
- Contract tests
- Golden or snapshot outputs
- End-to-end user journeys
- Schema checks
- Migration tests
- Replayable fixtures
- Performance baselines when performance is a requirement

## 10. Cognitive load

Evaluate how difficult it is for a new maintainer to answer:

- Where does this behavior live?
- Which state is authoritative?
- What runs when a request arrives?
- How is a failure recovered?
- What must be deployed for one change?

A simplification should reduce the number of plausible answers.

## 11. Upstream-leverage analysis

Treat recurring downstream repairs, retries, defensive checks, and exceptions as evidence of a missing, late, or misplaced upstream contract.

Apply the governing principle:
> Make each durable decision once, at the earliest stage that has enough authoritative information to make it correctly, without coupling that stage to downstream implementation details.

For each recurring issue, classify:
- **Prevent upstream:** Deterministic upstream contract or validation eliminates the defect.
- **Detect upstream:** Early schema or parameter check catches the issue before paid or irreversible actions.
- **Detect downstream:** The final rendered artifact or remote response is strictly required to observe the problem.
- **Correct downstream:** The issue is inherently non-deterministic and cannot be prevented earlier.
- **Author judgment required:** Taste, subjective interpretation, or human approval cannot be automated safely.

## Complexity budget

Use a table like this for current and target designs:

| Dimension | Current | Target | Justification for target |
|---|---:|---:|---|
| Deployment units |  |  |  |
| Runtime processes |  |  |  |
| Languages or major runtimes |  |  |  |
| Authoritative state stores |  |  |  |
| Caches |  |  |  |
| Queues or event buses |  |  |  |
| Scheduled jobs |  |  |  |
| Configuration sources |  |  |  |
| Major application frameworks |  |  |  |
| External integrations |  |  |  |

Counts are indicators, not goals. A lower number is better only when all requirements remain satisfied.

Count with `scripts/inventory.sh` where possible. Report current vs target for: deployment units, state stores, queues, runtimes, configuration sources, major frameworks. Each target count needs a one-line justification.

## Common false positives

Do not automatically recommend removal when a component exists for:

- A verified external contract
- Data migration compatibility
- Security or tenant isolation
- Independent scaling supported by evidence
- Fault containment
- Regulatory or audit requirements
- Platform limitations
- Offline or intermittent operation
- A current multi-team ownership boundary

Classify uncertain cases as `Investigate` and specify the evidence needed.

## 12. Evidence labels

- **Verified:** directly observed in the repository or by a command you ran. Must cite a path, symbol, test, config key, or command. Re-open the source before citing it.
- **Inferred:** a reasonable conclusion from verified facts, with the assumption stated. Never sufficient on its own to support a P1.
- **Unknown:** could not be determined. Record as U-xxx with the smallest useful check.
- **[HYPOTHESIS]:** speculation. Allowed only in the blind-spot review section and in Unknowns.

## 13. Divergence classes

- **Keep:** justified by a verified requirement or constraint.
- **Simplify:** same behavior with fewer moving parts.
- **Merge:** responsibilities belong in one boundary.
- **Inline:** indirection has no current value.
- **Replace:** a simpler existing project or platform mechanism is sufficient.
- **Remove:** no active requirement or consumer found, after the hidden-constraint checklist.
- **Investigate:** evidence insufficient for a safe recommendation.
- **Defer:** valid but low value or high migration cost now.

## 14. Priority criteria

A recommendation is P1 only if ALL of 1–5 hold (6 is favored, not required):

1. It traces to Verified requirements, contracts, and consumers (no Inferred or Unknown dependency).
2. Automated tests or a defined characterization-test step cover the touched behavior.
3. Hidden-constraint checklist outcome is "cleared" for every removal it makes.
4. Blast radius is bounded and named (modules, consumers, data).
5. A rollback exists, and the report states whether revert also reverses data and external effects.
6. Favor recommendations that remove a whole concept, state copy, dependency, process, deployment unit, or maintenance path.

Otherwise:

- **P0:** correctness, security, data-integrity, or test-coverage prerequisite that must come before structural change.
- **P2:** valuable but dependent on P0/P1, broader, or moderately risky; or a downgraded P1.
- **P3:** cosmetic, speculative, low return, or high effort relative to value.

## 15. Migration risk

- **Low:** reversible by code revert alone; covered by existing tests; no data or contract change.
- **Moderate:** reversible with a defined procedure; tests exist or are added first; limited consumers.
- **High:** data migration, external contract change, or weak test coverage. Not eligible for P1.

## 16. Size

- **S:** one module or a few files, one slice.
- **M:** several modules, multiple slices.
- **L:** cross-cutting, staged migration.
- No calendar estimates.

## 17. Overall confidence

- **High:** zero blocking unknowns on P1s; coverage ledger shows relevant areas Read in full; gate was independent.
- **Medium:** some unknowns with bounded impact, or sampled coverage, or a self-run gate.
- **Low:** blocking unknowns remain, large skipped areas, or no tests around the touched behavior.

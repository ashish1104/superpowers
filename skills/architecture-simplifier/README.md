# Architecture Simplifier for Codex

This Codex skill performs an analysis-only, first-principles architecture review. It reconstructs functional requirements, designs the simplest proportional target architecture, checks every removal against hidden constraints, runs one bounded independent blind-spot review over the target and risky recommendations (max 3 findings), reconciles findings, validates the report with `scripts/validate_report.py`, and writes a safe simplification plan.

> Note: `references/hidden-constraint-checklist.md`, `references/gate-reviewer-prompt.md`, `scripts/inventory.sh`, and `scripts/validate_report.py` are DRAFT scaffolds derived from the final spec. Replace them with the author's originals when shared.

## Why invocation is explicit

The skill has `allow_implicit_invocation: false`. A repository-wide architecture audit can consume substantial context and should not start accidentally during ordinary coding tasks. Invoke it with `$architecture-simplifier`.

You can change the policy to `true` in `agents/openai.yaml` when you prefer automatic matching.

## Install for all projects

From the directory containing the downloaded `architecture-simplifier` folder:

```bash
mkdir -p "$HOME/.agents/skills"
cp -R architecture-simplifier "$HOME/.agents/skills/"
```

The `rm -rf` command removes only an older copy of this named skill. To preserve an existing customized copy, rename or back it up first.

Start or restart Codex, then run:

```text
/skills
```

Confirm that `architecture-simplifier` appears.

## Install in one repository

From the repository root:

```bash
mkdir -p .agents/skills
cp -R /path/to/architecture-simplifier .agents/skills/
```

Commit `.agents/skills/architecture-simplifier` when the whole team should use the same review method.

## Recommended invocation

Launch Codex from the repository root, then enter:

```text
$architecture-simplifier Review the entire repository. Reconstruct the functional requirements, derive a first-principles architecture, compare it with the current implementation, and save the report at docs/architecture/architecture-simplification-review.md. Do not modify source code.
```

## Useful scoped invocations

Review only a subsystem:

```text
$architecture-simplifier Review only the ingestion and reporting paths. Treat public APIs and the existing database schema as compatibility constraints. Save the report under docs/architecture/ingestion-simplification-review.md.
```

Use supplied requirements as the authority:

```text
$architecture-simplifier Use docs/product-requirements.md and the acceptance tests as the primary functional requirements. Treat undocumented behavior as inferred. Produce an analysis-only report.
```

Review after a major pivot:

```text
$architecture-simplifier The product direction changed. Re-evaluate the architecture using only currently supported user journeys. Identify architecture retained for discontinued requirements and prioritize safe removal.
```

## Safe implementation workflow

1. Run the skill in analysis-only mode.
2. Review the report, especially assumptions, unknowns, P0 prerequisites, and P1 recommendations.
3. Commit the report so the decision basis is versioned.
4. Implement one recommendation at a time in a separate branch or worktree.
5. Give Codex a narrow implementation instruction such as:

```text
Read docs/architecture/architecture-simplification-review.md. Implement ASR-003 only. First add the specified characterization tests, preserve every listed contract, run the validation matrix for this recommendation, and stop if an assumption is contradicted. Do not implement other recommendations.
```

6. Review the diff and validation results before merging.
7. Rerun the skill after major requirement changes or after completing a substantial simplification phase.

## Expected output

By default the skill creates or updates:

`docs/architecture/architecture-simplification-review.md`

The report contains:

- Technology-neutral requirements and invariants
- First-principles target architecture
- Current architecture inventory
- Traceable comparison
- P0 through P3 recommendations
- Safe migration sequence
- Validation and rollback plan
- Unknowns and deferred ideas

## Important limitation

No prompt can guarantee a bug-free refactor. This skill is designed to reduce risk through requirements traceability, characterization tests, small reversible changes, validation gates, and explicit rollback plans.

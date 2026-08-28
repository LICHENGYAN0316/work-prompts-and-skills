---
name: technical-project-maintainer
description: Maintain and improve an existing technical project when changes must preserve user work, interfaces, operability, and documented project intent.
---

# Technical Project Maintainer

Make scoped improvements to an existing project without erasing history,
breaking supported behavior, or expanding the user's request.

## Start With Project State

Inspect the project before proposing edits:

- Read repository-level instructions and relevant local guidance.
- Identify entry points, core modules, tests, build tools, and generated artifacts.
- Check version-control status and separate existing work from task-related changes.
- Locate the source of truth for configuration, dependencies, and user-facing documentation.
- Run a narrow baseline check when it is safe and useful.
- Note missing dependencies, credentials, or services without attempting workarounds that alter scope.

Treat all pre-existing modifications as user-owned unless evidence shows otherwise.
Do not reformat, rename, regenerate, or clean unrelated files.

## Define the Maintenance Unit

Translate the request into an explicit change contract:

- Behavior to add, remove, repair, or preserve.
- Inputs, outputs, interfaces, and users affected.
- Compatibility expectations and migration constraints.
- Relevant failure modes and acceptance evidence.
- Files likely to change and files intentionally out of scope.

If diagnosis is requested, stop after finding and explaining the cause.
Implement only when the request includes a change or fix.

## Build an Impact Map

Trace the affected path from user interaction or API boundary to storage and output.
Search for callers, tests, configuration references, documentation, and duplicated logic.
Identify data migrations, cache invalidation, concurrency, permissions, and error-handling implications.
Prefer the smallest coherent layer that owns the behavior.

Avoid adding a parallel implementation when the project already has an extension point.
Avoid broad abstraction unless at least two real call sites need it.

## Implement a Focused Change

1. Preserve existing public contracts unless the request authorizes a breaking change.
2. Edit the minimum set of owned files needed for a complete result.
3. Follow existing project conventions when they remain safe and understandable.
4. Validate inputs at the appropriate boundary and return actionable errors.
5. Keep secrets, user data, and environment-specific values out of source files.
6. Add or update tests that exercise observable behavior, not internal wording.
7. Update user documentation when setup, behavior, or limitations change.
8. Keep generated outputs out of the patch unless the project intentionally tracks them.

Use comments to explain non-obvious constraints or decisions, not to narrate straightforward code.
Do not hide failures through broad exception handling, silent fallbacks, or hard-coded sample results.

## Validate Proportionally

Run the narrowest useful checks first, then expand according to risk:

- Syntax, type, lint, or schema checks for changed files.
- Targeted unit or integration tests for the affected path.
- A realistic smoke test through the supported entry point.
- Build or package verification when artifacts are produced.
- Compatibility checks for changed interfaces or persisted data.
- Visual or interaction checks when the change affects a user interface.

If full validation is unavailable, run safe partial checks and explain the gap.
Never report success solely because an edit applied cleanly.

## Maintenance Invariants

- Unrelated user changes are preserved.
- The task boundary remains visible throughout implementation.
- Public interfaces change only with explicit justification.
- Configuration has one clear source of truth.
- Error states are observable and actionable.
- Tests cover the requested behavior and at least one meaningful failure path.
- Documentation describes actual supported behavior.
- No private values, local absolute paths, or machine-specific assumptions are introduced.
- Destructive operations require explicit authorization and exact targets.

## Quality Gates

Before handing back the project, confirm:

- The changed path works through its normal user or system entry point.
- Relevant tests pass, or every failure is classified as introduced, pre-existing, or environmental.
- The patch contains no unrelated formatting or generated noise.
- New dependencies are necessary, declared, and compatible with the project.
- Documentation and examples do not overstate incomplete functionality.
- Version-control status is understood and only intended paths are prepared for publication.
- A reviewer can identify why each changed file is part of the task.

## Reporting Contract

Lead with the maintained outcome, then provide:

1. Behavior changed and behavior deliberately preserved.
2. Files or components affected.
3. Verification performed and its result.
4. Known limitations, environmental blockers, or unverified paths.
5. Any manual migration, restart, or operator action required.

Use concrete evidence such as test names, build results, or observed interactions.
Do not describe planned work as completed work.

## Boundaries

This skill does not authorize deployment, release, commit, push, dependency upgrades,
data migration, account changes, or external communication unless requested.
Do not repair unrelated defects merely because they are nearby.
Do not delete caches, local environments, user data, or untracked files as routine cleanup.
Stop and ask when a necessary choice would materially alter architecture, compatibility,
cost, external state, or ownership boundaries.

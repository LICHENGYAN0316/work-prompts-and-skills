---
name: change-controlled-project-handoff
description: Prepare a restartable, evidence-backed project handoff when work pauses, changes owner, reaches a review point, or needs controlled transfer to another environment.
---

# Change-Controlled Project Handoff

Create a truthful handoff that lets the next owner resume without rediscovery,
while preserving uncommitted work, authorization boundaries, and project history.

## Identify the Handoff Event

Determine why the handoff is happening:

- Temporary pause or loss of connectivity.
- Change of owner or reviewer.
- Milestone, release candidate, or approval checkpoint.
- Transfer between machines, branches, worktrees, or environments.
- Blocker requiring a user or external decision.

Define the intended recipient and the first action they should be able to take.
Do not treat a pause as authorization to publish, commit, deploy, or reorganize.

## Capture State Before Changing It

Inspect the project with read-only checks first:

- Current location, branch or revision, and relevant repository status.
- Modified, staged, committed, untracked, and ignored artifacts.
- Running processes, open sessions, generated outputs, and temporary state.
- Dependencies, environment assumptions, credentials required, and external services.
- Last verified command or interaction and its observed result.
- Active plan, decisions made, unresolved choices, and known blockers.

Distinguish durable project state from machine-local or ephemeral state.
Never include credential values, private tokens, session cookies, or personal data.

## Classify Every Material Change

For each changed component, record:

- Purpose and user-visible effect.
- Whether it is complete, partial, experimental, generated, or unrelated.
- Verification performed and evidence produced.
- Dependencies on other uncommitted or external work.
- Safe rollback or recovery path, if known.
- Remaining work needed for acceptance.

Do not combine unrelated user changes with the handoff work.
Do not claim ownership of changes whose origin is uncertain.

## Preserve a Restartable Checkpoint

Choose the least invasive checkpoint that matches the request:

1. Keep working-tree changes intact for a same-environment pause.
2. Save a patch or explicit file inventory when transfer requires it.
3. Commit only when the user requests or the authorized workflow requires a commit.
4. Push or upload only with explicit authorization and a verified destination.
5. Record database, model, or generated-artifact versions separately from source code.

Before any external transfer, resolve the exact repository, branch, visibility,
included paths, and secret-exclusion policy.
Use narrow inclusion lists rather than broad staging or copying.

## Verify the Checkpoint

Run checks proportional to the maturity and risk of the work:

- Confirm intended files exist and can be opened.
- Confirm the recorded revision and status match reality.
- Run the most relevant test, build, notebook sequence, or user-flow smoke test.
- Verify generated outputs correspond to the current source revision.
- Check that restart instructions begin from a real, supported state.
- Scan the transfer set for secrets, private paths, large accidental artifacts,
  reviewer-only notes, and files excluded by policy.

If verification cannot run, explain why and preserve the exact observed error.
Do not create a cleaner narrative by omitting failed checks.

## Write the Handoff Note

The handoff should be concise enough to scan and complete enough to resume.
Use this structure:

### Objective

State the requested outcome and current milestone.

### Current State

Describe what works, what is partial, and what has not started.

### Change Inventory

List material files or components and why they changed.

### Verification

List commands or interactions run, results, and unverified areas.

### Decisions and Constraints

Record accepted assumptions, rejected alternatives, and authorization boundaries.

### Resume Steps

Give the shortest safe sequence to continue from the checkpoint.

### Risks and Blockers

Name unresolved choices, owners, dependencies, and the evidence needed to proceed.

## Handoff Invariants

- Status is based on observed state, not intended state.
- Complete, partial, blocked, and unstarted work are clearly separated.
- Existing user changes and task changes remain distinguishable.
- The checkpoint is recoverable without destructive cleanup.
- Secrets and private data are never copied into the handoff.
- External destinations and visibility are verified before transfer.
- Restart steps do not depend on undocumented shell history or memory.
- The next owner can identify the authoritative files and latest valid artifact.
- Decisions include their rationale and any expiry or review condition.

## Quality Gates

Do not declare the handoff ready until:

- Repository or project state has been rechecked after the last edit.
- Intended files and artifacts are present and identifiable.
- Verification evidence is current for the recorded checkpoint.
- Known failures and unverified paths are included.
- No destructive command is required merely to resume work.
- The first resume step is actionable with the stated access and dependencies.
- Any public or shared transfer set has passed privacy and secret review.

## Reporting Contract

Lead with one of: ready to resume, ready for review, partially verified, or blocked.
Provide the handoff note and identify its storage location when one is created.
State whether changes were committed, pushed, uploaded, or left only in the working tree.
Name the last successful verification and the most important remaining action.

## Boundaries

This skill does not authorize committing, pushing, publishing, deploying,
moving a thread, changing access controls, or deleting temporary state.
Do not create a new branch, repository, archive, or external message unless requested.
Ask before any checkpoint method that changes shared state or could obscure ownership.

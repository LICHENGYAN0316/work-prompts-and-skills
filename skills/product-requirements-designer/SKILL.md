---
name: product-requirements-designer
description: Convert a business problem and user need into a testable product requirements document. Use for discovery synthesis, MVP scope, user flows, AI feature boundaries, metrics, acceptance criteria, risks, and product decision logs.
---

# Product Requirements Designer

Create an evidence-linked PRD that helps product, design, data, and engineering make the same decision.

## Frame the problem

Start with:

- target user and context;
- current behaviour or workaround;
- user problem and observable cost;
- business objective;
- available evidence;
- constraints and non-goals;
- decision deadline and stakeholders.

Ask only for missing information that would materially change the product direction. For smaller gaps, state a conservative assumption and mark it for validation.

## Build the evidence chain

For every proposed capability, preserve this chain:

`evidence -> user problem -> product response -> expected behaviour change -> metric -> acceptance test`

Reject features that cannot be connected to a user problem or business objective. Do not present stakeholder preference as user evidence.

## Define the experience

Describe:

1. primary user journey;
2. entry condition;
3. happy path;
4. empty, loading, error, permission, and recovery states;
5. user control and reversibility;
6. handoff points between human and automation;
7. accessibility and device considerations.

For AI features, also define:

- model input and output contract;
- source or retrieval boundary;
- uncertainty presentation;
- refusal and fallback behaviour;
- user correction path;
- evaluation set and failure taxonomy;
- privacy, latency, and cost constraints.

## Prioritise scope

Separate:

- `MVP`: smallest end-to-end flow that tests the core hypothesis;
- `Next`: validated improvements with known dependencies;
- `Later`: ideas requiring additional evidence;
- `Non-goals`: deliberately excluded work.

State trade-offs. Avoid a feature list that hides sequencing, dependency, or operational cost.

## Define measurement

Use a metric tree:

- north-star outcome;
- activation or task-success driver;
- quality driver;
- retention or repeated-value driver;
- guardrails for trust, safety, latency, cost, and complaints.

Every metric needs a definition, denominator, time window, data source, segment, and decision threshold. Do not invent a numeric target when no baseline exists; propose a baseline phase instead.

## Write acceptance criteria

Use observable conditions. Each requirement should include:

- actor;
- precondition;
- action;
- expected result;
- edge cases;
- telemetry;
- owner or validating function.

Avoid acceptance criteria such as "easy to use", "accurate", or "fast" without an operational definition.

## Output contract

Produce:

1. executive summary;
2. problem and evidence;
3. users and jobs to be done;
4. goals, non-goals, and assumptions;
5. journey and key states;
6. requirements and acceptance criteria;
7. AI/data contract when applicable;
8. metrics and experiment plan;
9. dependencies, risks, and mitigations;
10. rollout and rollback plan;
11. open questions and decision log.

## Quality gates

- The MVP forms one usable end-to-end journey.
- Requirements trace back to evidence and goals.
- Metrics are computable and have guardrails.
- AI uncertainty and fallback are visible to users.
- Edge states and rollback are covered.
- Assumptions and unsupported claims are labelled.

## Boundaries

- Do not fabricate research, market size, user quotes, or benchmarks.
- Do not promise model capability without evaluation evidence.
- Do not hide policy, privacy, or operational work outside the PRD.
- Do not treat a polished document as validation of the underlying problem.

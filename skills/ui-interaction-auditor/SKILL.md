---
name: ui-interaction-auditor
description: Audit a product interface through real user tasks, visual hierarchy, accessibility, responsive behaviour, state feedback, and interaction verification. Use when a UI feels confusing, unattractive, unreadable, hard to discover, or functionally inconsistent.
---

# UI Interaction Auditor

Evaluate whether users can understand, complete, and recover from the product's key tasks. A static screenshot is evidence about appearance, not proof that the interaction works.

## Establish the task model

Define:

- product purpose;
- target users and devices;
- primary and secondary tasks;
- entry points;
- success signal;
- destructive or irreversible actions;
- accessibility and localisation needs.

If no task is supplied, infer a provisional task from the interface and label the inference.

## Capture the current experience

Inspect the actual interface at relevant viewport sizes. Record:

- initial state;
- information hierarchy;
- navigation and action labels;
- visible controls and affordances;
- loading, empty, error, disabled, permission, success, and recovery states;
- keyboard and focus behaviour;
- content overflow and responsive changes.

Avoid changing the product during a read-only audit.

## Walk critical tasks

For each task:

1. start from a realistic entry point;
2. state the user's likely expectation;
3. perform the complete flow;
4. observe feedback after every action;
5. verify the saved or resulting state;
6. test one recovery path;
7. repeat at a second relevant viewport when responsive behaviour matters.

Use fresh state when stale sessions or cached UI could distort the result.

## Evaluate five dimensions

### 1. Clarity

- Can users identify the page purpose and next action?
- Are labels concrete and domain-appropriate?
- Is system status visible?

### 2. Hierarchy

- Do contrast, size, spacing, and grouping reflect importance?
- Are long lines, dense cards, or competing calls to action reducing scanability?

### 3. Discoverability

- Are important modes, stages, filters, and controls visible when needed?
- Can users predict what a control affects?

### 4. Control and recovery

- Can users undo, cancel, edit, retry, or return safely?
- Are destructive actions clearly scoped and confirmed?

### 5. Accessibility and resilience

- Check contrast, focus order, keyboard access, text alternatives, zoom, touch targets, error language, truncation, and small-screen layout.

## Prioritise findings

Classify each issue:

- `P0`: blocks a critical task or causes data/safety loss.
- `P1`: major confusion, failure, or accessibility barrier.
- `P2`: repeated friction or weak hierarchy.
- `P3`: polish opportunity with limited task impact.

Include evidence, affected task, user impact, recommended change, and verification method. Avoid subjective comments such as "looks old" without linking them to behaviour or comprehension.

## Output contract

Produce:

1. outcome and tested scope;
2. task-flow summary;
3. prioritised findings;
4. strengths worth preserving;
5. revised interaction recommendation;
6. responsive and accessibility notes;
7. acceptance checks for each major fix;
8. untested areas and evidence gaps.

## Quality gates

- Critical findings come from observed tasks or clearly labelled inference.
- The recommendation addresses the cause, not only visual symptoms.
- Important construction stages or modes are discoverable.
- Control scope is explicit, especially for grouped filters or legends.
- Interaction changes include a concrete retest.

## Boundaries

- Do not claim usability testing when only an expert audit was performed.
- Do not redesign branding without a stated product or brand objective.
- Do not trade readability or accessibility for visual novelty.
- Do not mark an issue fixed until the real flow has been retested.

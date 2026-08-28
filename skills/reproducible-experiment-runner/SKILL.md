---
name: reproducible-experiment-runner
description: Plan, execute, verify, and report reproducible data, model, retrieval, or product experiments when decisions depend on trustworthy empirical results.
---

# Reproducible Experiment Runner

Produce an experiment package that another qualified person can rerun and audit.
Optimize for decision quality, traceability, and honest uncertainty rather than a favorable metric.

## Establish the Decision

Before running anything, identify:

- The decision the result is meant to inform.
- The hypothesis and credible alternatives.
- The primary metric, direction of improvement, and evaluation unit.
- Secondary metrics and guardrails that could veto an apparent win.
- The baseline or current state against which change will be measured.
- The population, time window, and exclusions to which the conclusion applies.
- The stopping condition and any minimum practical effect.

If these details are missing, make only reversible assumptions and label them.
Do not invent a success threshold that materially changes the decision.

## Inventory the Inputs

Record the relevant data, code, configuration, environment, and model or service versions.
Prefer stable identifiers such as file hashes, dataset versions, commit IDs, and dated snapshots.
Keep raw inputs immutable; write derived artifacts to separate locations.
Inspect schema, units, labels, missingness, duplicates, and time coverage before modeling.
Document synthetic, sampled, inferred, or manually labeled records explicitly.

For sensitive inputs, record provenance and access requirements without copying secrets or private data.

## Design the Experiment

1. Choose the evaluation design that matches the decision and data-generating process.
2. Define train, validation, and test boundaries before tuning.
3. Fit preprocessing, feature selection, and calibration only on permitted training data.
4. Select a simple, decision-relevant baseline before adding complexity.
5. Define controlled factors, varied factors, and expected confounders.
6. Predefine the comparison method, uncertainty estimate, and failure criteria.
7. Estimate the number of independent observations, not just the number of rows.
8. Create a run manifest containing parameters, seed policy, versions, and output locations.

Use chronological splits for forecasting and other time-dependent tasks.
Use group-aware splits when records from one entity could leak across partitions.
Treat repeated measurements as dependent unless the design justifies otherwise.

## Execute in Auditable Stages

Run a small smoke test first to validate schemas, metric contracts, and artifact paths.
Then execute the full baseline and candidate runs under comparable conditions.
Capture command or notebook order, parameters, warnings, failures, and elapsed time.
Persist predictions or per-example results when they are needed to reproduce metrics.
Do not silently skip failed cases; count and characterize them.

If external models or APIs are involved, capture the public model identifier,
request settings, evaluation timestamp, retry policy, and nondeterminism caveat.
Never claim bit-for-bit reproducibility for a service that does not provide it.

## Analyze Without Moving the Goalposts

Compute the predefined metrics first.
Report absolute values, absolute differences, and relative differences where meaningful.
Include uncertainty intervals or repeated-run dispersion when sampling or randomness matters.
Segment results only when the segment has a decision rationale and adequate support.
Label exploratory findings separately from confirmatory results.

Investigate surprising results through data slices, error examples, and pipeline checks.
Do not remove inconvenient observations unless the exclusion rule was predefined or documented.
Do not treat a benchmark improvement as evidence of production impact without a valid bridge.

## Reproducibility Invariants

- Raw inputs remain unchanged and traceable.
- Evaluation data cannot influence fitting, tuning, prompting, or selection.
- Baseline and candidate use the same eligible population and metric implementation.
- Every reported number can be traced to a saved run or deterministic calculation.
- Random seeds are recorded, but seeds are not presented as proof of determinism.
- Failed, missing, and filtered records are accounted for.
- Human judgments include the rubric, sampling method, and adjudication process.
- Charts and tables use consistent denominators, units, and time windows.
- Conclusions stay within the evaluated population and conditions.

## Quality Gates

Do not mark the experiment complete until:

- A clean or documented environment can execute the intended path.
- A smoke test and at least one baseline run have succeeded.
- Split logic, preprocessing boundaries, and metric calculations have been inspected.
- Run manifests and result artifacts agree with the written report.
- At least one sanity check could have detected an obviously broken pipeline.
- Known limitations and unresolved anomalies are visible near the conclusion.
- The claimed recommendation follows from the primary metric and guardrails.

If a gate fails, report the result as provisional and name the exact missing evidence.

## Reporting Contract

Return a concise decision-oriented summary with:

1. Decision and hypothesis.
2. Data scope and evaluation design.
3. Baseline and candidate definitions.
4. Primary result with uncertainty.
5. Guardrails, failure modes, and material segments.
6. Reproduction instructions and artifact inventory.
7. Limitations, open questions, and recommended next action.

Distinguish observed facts, calculations, assumptions, and recommendations.
Never fabricate runs, metrics, logs, citations, or completion status.

## Boundaries

This skill does not authorize collecting new private data, purchasing services,
deploying a model, changing production systems, or publishing results externally.
Ask before actions with cost, external side effects, or expanded data access.
Do not convert exploratory evidence into a claim of causality.
Do not optimize on the final holdout and continue calling it a test set.

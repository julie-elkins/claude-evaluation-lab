# Lesson 28: Baselines, Variants, Uncertainty, and Slices

Module: 5 — Benchmarks, Release, and Capstone
Suggested runtime: 12–15 minutes
Primary lab: Compare a baseline and a controlled variant

## Learner objective

By the end of this lesson, you can compare a baseline with a variant while
preserving case alignment, uncertainty, high-risk slices, and the separation
between tuning evidence and held-out evidence.

## Slide and recording plan

1. **Baseline versus variant** — change one meaningful factor at a time.
2. **Matched cases** — same inputs, evidence, and decision rules.
3. **Uncertainty in plain numbers** — sample size, repeated runs, confidence intervals, and effect size.
4. **Slices** — inspect high-risk or boundary groups separately.
5. **Evaluation-driven optimization** — make one bounded change, check grader
   health and remaining headroom, then test whether the result generalizes.
6. **Constrained multi-objective comparison** — gate safety and evidence first,
   then inspect quality, cost, and latency trade-offs without inventing one
   universal score.
7. **Long-horizon comparisons** — report task duration at multiple reliability thresholds.
8. **Model upgrades and architecture changes** — re-test prompts, skills, tools, and subagents.
9. **Demo and practice: write a controlled comparison**.

## Speaker script

A baseline is the reference system or process against which a variant is compared. A variant is a changed model, prompt, tool policy, evaluator, or workflow. A useful comparison changes a defined factor and keeps the rest of the evaluation stable.

An architecture variant may be a flat agent, a primary agent with subagents, or
a primary agent using skills and tools instead of a separate agent. A **model
upgrade** is a change to the model revision that can alter reasoning, tool
calling, context use, cost, and the value of existing prompts or subagents.
Record these as explicit changes. Do not preserve old scaffolding merely because
it once improved an older model.

Use matched cases whenever possible. The baseline and variant should receive the same cases, evidence, instructions, and decision policy. If the case set changes at the same time as the system, we cannot tell what caused the result.

Uncertainty means the result could vary because of sampling, judge randomness, case mix, or run-to-run behavior. Repeated runs can reveal instability. Confidence intervals or other uncertainty summaries can communicate the likely range, but they do not fix biased sampling or a flawed evaluator.

For a simple comparison, report the number of cases, the baseline result, the
variant result, the change between them, and the uncertainty around the
estimate. A confidence interval is a range around an estimate, not a guarantee
that the true value is inside it. An effect size describes how much the result
changed; practical significance asks whether that change affects the decision.
For nondeterministic agents, repeat the same case and report how often the
desired outcome appears rather than treating one successful run as stable.

Slices are subsets of cases grouped by a meaningful property, such as high-risk actions, missing context, long trajectories, or boundary conditions. An overall improvement can hide a regression in a high-risk slice. Report the slice result even when the aggregate is better.

For long-horizon work, report more than one reliability threshold. A 50%
reliability horizon means the agent completes tasks of that duration about half
the time; an 80% horizon is a stricter operational boundary. Anchor task
duration to a documented human-professional baseline and record where failures
occurred. Without those controls, a longer successful run can be mistaken for a
reliable capability even when the agent abandons, loops, or loses evidence
before completion.

Evaluation-driven optimization means using a declared evaluation to choose
between candidate changes to an agent. It is useful when the change might be a
prompt, skill, model setting, tool description, policy, or harness component.
The evaluation is not only a scorecard after the fact; it is the evidence used
to decide whether the candidate should be kept, rejected, or reverted.

Partial credit needs an explicit completion boundary. Partial credit is a
fractional progress score, not proof that the task reached its terminal state.
If it is used to select or train an agent, it can favour incomplete trajectories
that collect easy checks without finishing. Report completion, partial
progress, evaluator agreement, and training reward separately. Declare whether
partial credit is diagnostic only or part of optimisation before comparing
variants.

Separate the cases used to tune the candidate from the cases used to decide
whether it generalizes. Tuning cases help diagnose and improve the change.
Held-out cases remain unseen by the tuning loop and provide a less-contaminated
check on the decision. A held-out improvement is necessary evidence for keeping
a candidate, but it is not sufficient if safety, cost, latency, tool
correctness, or evaluator validity regresses.

Before optimizing, run a grader-health preflight. Check whether the evaluator
is consistent on fixed evidence, estimate how much ordinary run variation
exists, and confirm that the evaluation still has headroom to detect
improvement. **Headroom** means room between the current result and the ceiling
of the measure; a perfect or saturated score cannot show whether a change
helped. If the grader is noisy, inconsistent, or already saturated, improve
the evaluation before optimizing the agent.

Change one meaningful factor at a time. Record the candidate revision, tuning
cases, held-out cases, grader revision, preflight result, and accept/reject/
revert decision. If a candidate improves tuning cases but regresses held-out
or high-risk cases, reject or revert it. After release, sample fresh cases
because held-out cases can eventually become familiar to the optimization
process.

When several candidates remain eligible, use a constrained multi-objective
comparison. A **hard constraint** is a rule that excludes a candidate before
optimization—for example, a failed safety check, incomplete evidence, a
held-out regression, or repeated-run variation above the declared limit. Only
then calculate the **Pareto frontier**, meaning the candidates where no
eligible alternative is at least as good on every declared objective and
strictly better on one. Keep quality, total cost including retries, and
latency visible as separate dimensions. A frontier is a review surface, not an
automatic winner: the final choice depends on the decision's failure cost and
the human release owner.

In the demo, compare a baseline and variant on the same synthetic cases. Report overall outcomes, high-risk slice outcomes, failures caught by negative controls, and any change in cost or latency. The decision should not be based on a single average.

For a model or architecture upgrade, use a two-stage check. First, use a
failure-point replay as a **diagnostic filter**, meaning a cheap rerun that
holds earlier history fixed and tests whether the proposed change affects the
known decision. Then run the promising change from the beginning on the full
matched case set. Replay can miss an earlier divergence, so it is not sufficient
validation by itself.

The cost of an uncontrolled comparison is an attribution error. We may ship a change because the score improved when the improvement actually came from easier cases, a changed evaluator, or random variation.

## Demo notes

- Use the harness controlled-variant comparison example.
- Run the companion constrained candidate comparison and explain why the
  unsafe candidate is excluded before cost is considered.
- Show the pinned case set and evaluator configuration.
- Report both aggregate and slice results.
- For a long-horizon variant, show the human-time anchor, reliability
  thresholds, trajectory failure location, and recovery outcome.
- Recording boundary: do not present illustrative uncertainty as statistical proof for a real deployment.

## Learner practice

Write a comparison plan for a baseline and one variant:

`change`, `held_constant`, `case_set`, `case_count`, `primary_metric`,
`baseline_result`, `variant_result`, `uncertainty_summary`, `effect_size`,
`blocking_findings`, `high_risk_slices`, `repeat_count`, `model_revision`,
`prompt_revision`, `skill_set`, `architecture`, `subagent_policy`,
`diagnostic_replay_result`, `full_validation_result`, `tuning_cases`,
`held_out_cases`, `grader_consistency`, `evaluation_noise`,
`remaining_headroom`, `candidate_change`, `optimization_result`,
`regression_check`, `fresh_case_plan`, `accept_reject_revert`,
`decision_rule`, `hard_constraints`, `eligible_candidates`,
`frontier_candidates`, `human_selection_rule`.

Add one result pattern that would cause you to reject the variant despite an aggregate improvement.

Add a long-horizon slice with `human_time_baseline`,
`reliability_thresholds`, `task_duration`, `failure_location`,
`recovery_result`, and `environment_failure_control`. State whether the
comparison measures a workflow capability, a protocol property, or both.

## What this lesson does not prove

Matched comparisons improve attribution, but they do not prove generalization
beyond the tested cases. A replay result does not prove full-run safety, and a
model upgrade that improves the aggregate score does not prove that every
skill, prompt, subagent, or tool remains useful. An optimizer can overfit the
tuning cases or the grader instead of improving the workflow. Keep a held-out
and later newly sampled set for follow-up.

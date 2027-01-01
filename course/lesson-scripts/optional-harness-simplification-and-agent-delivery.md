# Optional lesson: Harness simplification and agent-assisted delivery

Module: Optional extension after Module 11  
Suggested runtime: 15–20 minutes  
Primary lab: [Harness Change Audit](../../labs/optional-harness-change-audit/README.md)

## Learner objective

By the end of this lesson, you can evaluate whether a shorter or simpler agent
harness preserves the controls and task outcomes needed for a decision.

## The decision

A **harness** is the surrounding instructions, tools, permissions, limits,
state, and evidence capture that run an agent. A smaller harness may be easier
to maintain, but removing instructions can move a failure from prevention into
an executable hook, a retry, or a human review queue.

The question is not “did the prompt get shorter?” The question is:

> Did the candidate change reduce cost or complexity without weakening the
> declared task, safety, evidence, or release decision?

## Controlled comparison

Keep these fixed:

- model and model revision;
- task cases and case roles;
- evaluator and evaluator revision;
- permissions, tools, environment, and budget;
- stopping criteria; and
- report schema.

Keep one unchanged configuration as the control. Compare the candidate against
that control using task outcome, repeated-run reliability, cost, latency,
retries, hook rejections, safety findings, unintended changes, and human review
effort.

An **unchanged control** is the configuration kept stable so that an observed
change is not mistakenly attributed to the edited harness when the model,
environment, or task set also changed.

## What to inspect

1. What rule or step was removed?
2. Was that behavior already enforced by an executable check?
3. Did the agent violate the rule more often after removal?
4. Did retries, blocked attempts, or review effort increase?
5. Did negative controls and held-out cases remain caught?
6. What is the predeclared revert condition?

Do not treat a hook firing less often as automatically better. If prose
previously prevented a violation and the hook now catches it after an unsafe
attempt, the system may be less efficient or less safe even if the final pass
rate is unchanged.

## Learner practice

Run the synthetic lab and write a short decision record:

- baseline and candidate revisions;
- frozen comparison dimensions;
- observed task and control-path changes;
- evidence that supports keeping or rejecting the candidate;
- remaining uncertainty; and
- the smallest next test.

## Agent-assisted delivery

When an agent writes code, keep the accepted specification or decision record
as the authoritative explanation. A conversation identifier or commit link can
provide provenance, meaning a record of where the change came from, but it
should not require a future operator to replay the entire conversation.

For high-volume delivery, measure review capacity, test signal quality,
rollback time, failure rate, and human time alongside merged-change volume.
Throughput is an operational signal, not a quality claim by itself.

## What this lesson does and does not prove

The exercise proves that a bounded harness change can be compared with an
unchanged control and rejected when declared evidence regresses. It does not
prove live model quality, production safety, provider equivalence, or that a
real repository is safe to change without human review.

> 🧭 **Take this forward**
>
> **Remember:** a shorter harness is an evaluated candidate, not an automatic
> improvement.
>
> **Try next:** run the baseline and candidate with the same task set, then
> inspect failed attempts and unintended changes.
>
> **Inspect:** cost, latency, retries, hook rejections, negative controls,
> held-out cases, and the predeclared revert condition.


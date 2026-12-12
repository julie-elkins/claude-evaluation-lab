# Research Note Template

Use this learner-facing template for evaluation experiments in this course.
Keep examples public and synthetic. Each note should make the evidence,
limitation, and next learning step visible.

## Question

What are we trying to learn, and what decision could the result support?

## Hypothesis

What do we expect to observe, and why?

## Baseline

What comparison condition will we use?

Examples: the current workflow, a simpler evaluator, a common model or agent,
or a deliberately degraded case.

## Method

What tasks, data, tools, versions, procedure, sample size, and stopping rule
will we use?

Record the outcome being measured and the evidence required to trust it.

## Controls

What positive, negative, held-out, or evidence-completeness checks will help us
detect a false pass, false fail, evaluator bias, or environment effect?

## Result

What happened?

Include the denominator, attempt budget, uncertainty, and relevant cost or
latency. Keep task success separate from evaluator success, evidence
completeness, and infrastructure status.

## Failure Cases

What failed, behaved unexpectedly, or remained ambiguous?

Classify the cause as task, model, agent, tool, harness, evaluator,
environment, infrastructure, or data. Record whether recovery was possible.

## What This Result Does Not Establish

What claims would be unsupported?

State the limitation directly. A synthetic offline lab can demonstrate a
control or reasoning pattern; it does not establish live model quality,
production safety, or mastery of the broader skill.

## Next Experiment

What is the smallest useful follow-up test, and what uncertainty will it
address?

## Learner handoff

What should you carry into the next lesson, lab, or real-world review?

## Review checklist

- [ ] I stated the question and baseline.
- [ ] I recorded the method well enough to repeat it.
- [ ] I included a control or deliberately degraded case.
- [ ] I separated task, evaluator, and infrastructure failures.
- [ ] I recorded what the result does not establish.
- [ ] I named the next experiment or learning step.

# Research & Evaluation Foundations: Context, Memory, and Runtime

This is the recommended front door for learners who are new to research or
evaluation engineering. It explains how the role approaches a question, builds
evidence, breaks a benchmark, and communicates limits before asking the learner
to use a provider or framework.

## Six short units

### 1. Understand the field 🧭

Separate research engineering, evaluation engineering, FDE work, and model
building. A research engineer turns a question into a reproducible protocol.
An evaluation engineer turns a product or risk question into cases, evidence,
an evaluator, and a decision rule. An FDE, or forward-deployed engineer,
connects those controls to a real operating environment and its constraints.

### 2. Read a research paper 📘

Extract the question, construct, data, baseline, intervention, metric,
uncertainty, limitations, and claim boundary. Do not treat a chart or benchmark
score as the conclusion until you know what was measured and what was excluded.

### 3. Define the question 🎯

Write the decision before choosing a metric. Name terminal success, acceptable
partial progress, blocking failures, and the evidence that would make you stop,
continue, or escalate.

### 4. Build cases and a rubric 🧪

Create normal, edge, adversarial, and recovery cases. Try to hack the benchmark:
look for leakage, shortcuts, evaluator gaming, contamination, distribution
shift, and cases where the score improves while the target capability does not.
Turn each confirmed weakness into a regression case.

### 5. Analyze the evidence 🔬

Evaluate the final response, individual steps, the trajectory, and the
thread/session separately. Inspect context selection, memory reads and writes,
tool authority, state transitions, latency, cost, and recovery. Partial progress
is evidence about the path; it is not terminal success unless the contract says
it is.

### 6. Write and defend the conclusion 📝

State what changed, what the evidence supports, what remains uncertain, and what
you would test next. A useful interview answer names the failure boundary rather
than blaming the model by default.

## Interview practice: partial progress

> I define terminal success before measuring the task. Then I break the workflow
> into observable milestones and record each one as complete, partial, blocked,
> or not evaluated. I report partial progress separately from final completion.
> If an agent retrieved the correct source and drafted an answer but failed
> validation or approval, I record the intermediate progress but hold the task as
> incomplete because the terminal evidence is missing. I inspect the trace to
> determine whether the failure came from retrieval, generation, tool use, state,
> evaluator design, or the control path, and I add the case to the regression set.

## Frontier runtime extension

Use the [Context and Runtime Assurance Lab](https://github.com/julie-elkins/agent-assurance-harness/tree/main/examples/context-runtime-assurance-lab)
after the introductory evaluation labs. It practises memory scope, context
truncation, checkpoint/resume, delegated agents, runtime identity, and budget
stop conditions. The lab is synthetic and does not prove a real sandbox or
microVM.

## What this does not prove

Completing this path does not establish research employment, production
security approval, live model quality, or mastery. It produces inspectable
practice evidence and a vocabulary for the next human-reviewed project.

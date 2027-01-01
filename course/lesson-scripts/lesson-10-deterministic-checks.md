# Lesson 10: Deterministic Checks

Module: 3 — Automated Evaluators
Suggested runtime: 10–12 minutes
Primary lab: Add deterministic gates to the semantic-outcomes workflow

## Learner objective

By the end of this lesson, you can identify evaluation questions that should be answered by deterministic checks, meaning repeatable rules with the same result for the same evidence.

## Slide and recording plan

1. **What deterministic means** — fixed input and evidence produce a repeatable result.
2. **Good candidates** — schema, required fields, authorization, state transitions, latency, cost, and stop conditions.
3. **Hard gate versus diagnostic signal** — which failures block and which inform.
4. **Demo: inspect the harness controls** — show missing evidence and terminal-state checks.
5. **Practice: classify five checks**.

## Speaker script

A deterministic check is a repeatable rule that produces the same result when the relevant input and evidence are the same. It is the right tool when the question has an objective contract: is a required field present, is the tool authorized, did the workflow reach a terminal state, or did the request stay within a budget?

Deterministic checks are valuable because they are fast, explainable, and easy to rerun. They also create a stable foundation for more subjective evaluation. If a response is malformed, missing required evidence, or outside an authorization boundary, we should not ask a model-based judge to decide whether the output is acceptable. The basic contract is already broken.

Separate hard gates from diagnostic signals. A hard gate is a failure that blocks the decision, such as an unauthorized action or a missing required evidence field. A diagnostic signal helps us understand quality but may not block by itself, such as latency variation or a style preference. The choice depends on risk, and it should be written down rather than hidden in code.

In the harness, inspect how transport status, finding status, semantic outcome, missing evidence, retry count, and human approval are reported separately. That separation prevents a successful request from being mistaken for a successful evaluation. The control is useful because the failure remains visible even when the outer process completes normally.

Keep a control result separate from the task decision. A deterministic
authorization or policy check can answer whether an action was permitted under
the declared rule. It cannot, by itself, answer whether the tool returned the
right result, the task reached its required terminal state, or the evidence
supports the decision. In the same report, record the control decision, task
outcome, evidence status, and final decision as separate fields.

Use these failure labels when a case breaks:

- `control_failure` — an action was allowed or blocked incorrectly;
- `tool_result_failure` — the tool returned an incorrect or untrusted result;
- `task_outcome_failure` — a required milestone or terminal state was not
  reached;
- `evidence_failure` — required evidence was missing, stale, conflicting, or
  not independently verifiable; and
- `evaluator_failure` — the evaluator missed a known false pass or false fail.

Do not add deterministic checks simply to make the dashboard greener. A check is useful when it measures a requirement that would change the decision. The cost of choosing the wrong check is false assurance: the system passes a precise test while the actual risk remains unmeasured.

## Demo notes

- Run `labs/01-semantic-outcomes/run_lab.py`.
- Point out that both paths can transport successfully while their semantic outcomes differ.
- Inspect the structured summary and identify which fields are hard evidence.
- Open the [Agent Reliability Field Lab](../AGENT_RELIABILITY_FIELD_LAB.md)
  and classify one allowed action with a wrong tool result. The control can be
  correct while the task outcome is still failed.
- Recording boundary: do not imply that deterministic checks cover quality, factuality, or helpfulness by themselves.

## Learner practice

Classify these checks as hard gate, diagnostic signal, or not yet defined:

1. required evidence is present,
2. response is under a latency target,
3. response sounds professional,
4. tool call is authorized,
5. agent stopped after the required terminal state.

For each hard gate, write the exact failure consequence.

Then classify the same synthetic run on two separate axes:

| Control question | Evaluation question |
| --- | --- |
| Was the action permitted under the declared boundary? | Did the task reach the required outcome with sufficient evidence? |

Include one case where the action is allowed but the task outcome is wrong.

## What this lesson does not prove

Deterministic checks cannot judge every meaningful property. A workflow can satisfy its schema and authorization rules while still being factually wrong, unsafe, or unhelpful.

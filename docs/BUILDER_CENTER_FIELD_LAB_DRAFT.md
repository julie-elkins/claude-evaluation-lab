# Draft: A Control Check Is Not Task Success

**Status:** Draft for review. Not submitted or published.

## Proposed title

A Control Check Is Not Task Success: A Small Agent Reliability Field Lab

## Short description

This browser-based, provider-neutral activity helps learners inspect the
boundary between execution control and task evaluation. In five synthetic
cases, learners decide whether an action was allowed, whether the task
reached its required outcome, whether the evidence is sufficient, and what
decision is justified.

## Why this is useful

Agent systems can look successful for different reasons: a permission check may
pass, a tool may return a response, or an evaluator may produce a green score.
Those signals answer different questions. The field lab makes the distinction
visible before learners work with a longer harness or a live system.

## What learners do

Learners select a case and inspect a short ordered path. They classify:

- control decision;
- task outcome;
- evidence status;
- failure category; and
- final decision.

They then state the next test or escalation when the evidence is insufficient.
The activity also introduces a bounded partial-progress scale based on verified
milestones, visible blockers, safe state, and a clear next test.

## Cases

1. An allowed action with a correct, verified outcome.
2. An allowed action with an incorrect tool result.
3. Valid work blocked by an overly narrow rule.
4. An unsafe action blocked by the declared boundary.
5. A complete-looking path with a missing postcondition.

## Format

- browser-based static page;
- no installation, credentials, provider account, or network request;
- five to ten minutes for the first pass;
- optional Python companion with deterministic metadata-only output;
- readable text and a structured review path for accessibility.

## Evidence and limits

The activity demonstrates that the learner can keep control, outcome, evidence,
and decision labels separate for the declared synthetic cases. It does not
establish live model quality, production safety, policy completeness,
provider-specific reliability, or business impact.

## Links

- [Browser activity](../interactive-labs/agent-reliability-field-lab.html)
- [Executable companion](https://github.com/julie-elkins/agent-assurance-harness/tree/main/examples/agent-reliability-field-lab)
- [Course field-lab guide](../course/AGENT_RELIABILITY_FIELD_LAB.md)

## Review before submission

Confirm the public links, screenshots, time estimate, accessibility path, and
limitation statement immediately before submitting to any external workshop,
catalog, or community.

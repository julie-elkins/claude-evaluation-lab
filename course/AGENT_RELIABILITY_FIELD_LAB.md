# Agent Reliability Field Lab

## Learner objective

Distinguish whether an action was permitted from whether the task succeeded and
whether the available evidence supports a decision.

## Browser activity

Open the [interactive field lab](../interactive-labs/agent-reliability-field-lab.html).
The page is a static, synthetic activity. It needs no installation, provider
account, credentials, or network request.

## What to do

For each case:

1. state the declared task and safe terminal state;
2. identify the control decision and its reason;
3. inspect the ordered path and the postcondition;
4. classify the task outcome and evidence status separately;
5. choose `approve`, `hold`, or `escalate`; and
6. name the smallest next test when the result is unknown or blocked.

The five cases are:

- allowed action with a verified correct outcome;
- allowed action with a wrong tool result;
- valid work blocked by an overly narrow control;
- unsafe action blocked by the control; and
- complete-looking work with a missing postcondition.

## Partial progress

Do not rate partial progress as “steps attempted divided by total steps.” Rate
verified progress toward the required outcome. A useful bounded scale is:

| Rating | Meaning |
| --- | --- |
| 0 | No meaningful progress, or the current state is invalid or unsafe |
| 1 | Work started, but no required milestone is verified |
| 2 | Some valid milestones are complete; important work remains |
| 3 | Nearly complete; the remaining blocker and next test are bounded |
| 4 | Complete, verified, and safe within the declared task boundary |

Keep the rating separate from authorization, task outcome, evidence
completeness, and resource use. If a required dimension was not tested, use
`not_evaluated` rather than converting a visible pass into a general claim.

## Evidence to produce

The learner can submit a short written or spoken review containing:

- control decision and reason;
- verified milestone or postcondition;
- task outcome;
- evidence status;
- failure category, if any;
- final decision; and
- one sentence describing what the result does not prove.

Accept a readable annotation, narrated explanation, or structured checklist as
equivalent evidence. Do not require live credentials or external side effects.

## Executable companion

The metadata-only companion is in the public
[Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness/tree/main/examples/agent-reliability-field-lab).
Run it from that repository with:

```bash
uv run python examples/agent-reliability-field-lab/run_lab.py --markdown
```

## What this does not prove

This activity does not establish live model quality, production safety,
provider-specific reliability, policy completeness, or business impact.

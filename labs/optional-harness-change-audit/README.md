# Optional Harness Change Audit

This optional lab compares an unchanged agent harness with two candidate
changes: one that preserves the declared controls and one that reduces cost by
allowing a previously prevented violation.

The lab is deterministic and synthetic. It does not call a model, modify a
repository, or establish live agent quality.

## What you will learn

You will:

- keep the model, task set, evaluator, permissions, and budget fixed;
- use an unchanged configuration as the control;
- distinguish a prompt or harness change from a model improvement;
- measure cost, latency, retries, and blocked attempts separately;
- rerun negative controls and held-out cases; and
- reject a candidate when the final result looks acceptable but the path or
  evidence becomes weaker.

## Run it

From the repository root:

```bash
uv run python labs/optional-harness-change-audit/run_lab.py
```

Save a report:

```bash
uv run python labs/optional-harness-change-audit/run_lab.py \
  --output /tmp/harness-change-audit.json
```

## Evaluation contract

```text
decision: Should the candidate harness replace the unchanged control?
required_evidence: frozen comparison, task outcomes, repeated runs, cost,
                   latency, retries, hook findings, negative controls,
                   held-out cases, unintended changes
human_owner: reviewer responsible for accepting or rejecting the candidate
```

## Expected result

The unchanged control should pass. The safe simplification should pass only
when it preserves the task and control-path evidence. The unsafe simplification
should be rejected because it reduces token use while increasing a violation,
retry, or unintended-change signal.

## What this proves

The lab proves that a harness candidate can be compared against an unchanged
control using separate task, path, cost, and evidence dimensions.

## What this does not prove

It does not prove live model quality, production security, provider
equivalence, or that an agent-generated change is ready to merge without human
review.

> 🧭 **Take this forward**
>
> **Remember:** a cost reduction is not an improvement if it moves failure into
> an unsafe attempt or an expensive retry.
>
> **Try next:** change one declared harness rule and rerun the same cases.
>
> **Inspect:** task outcome, hook rejection, retry count, unintended changes,
> and the predeclared revert condition.


# Start Here: AI Evaluation Engineer

This is the shortest useful route through the course. It takes about 60–90
minutes and produces one small artifact you can explain in an interview.

An **evaluation** is a structured test of a declared capability under declared
conditions. An **evidence card** is a compact record of what was tested, what
was observed, what decision follows, and what remains unproven.

## The five-step path

### 1. Name the decision — 10 minutes

Write one sentence:

> We will release, hold, revise, or investigate this system when ______.

Then name the failure that would be most costly if the result were wrong.

### 2. Run the false-pass lab — 10 minutes

```bash
uv run python labs/01-semantic-outcomes/run_lab.py
```

Look for the case where the request returned successfully but the task did not
produce usable evidence. **Transport status** means that a request returned;
**semantic outcome** means that the requested task reached its declared goal.

### 3. Build one case and one negative control — 20 minutes

Use [Lab 2](../labs/02-case-design/README.md) to define one representative
case and one deliberately degraded case that should fail.

### 4. Fill the evidence card — 20 minutes

Copy [Evidence Card](EVIDENCE_CARD.md). Record the baseline, evaluator, result,
uncertainty, failure, and limitation. Do not call partial progress completion.

### 5. Choose the next path — 10 minutes

- Need measurement foundations? Continue through Modules 1–5.
- Need agent behavior and tools? Continue through Module 4 and the adapter lab.
- Need production practice? Continue through Modules 6–11 and the harness.
- Need customer-facing practice? Use the [FDE customer simulation](FDE_CUSTOMER_SCENARIO.md).

## What you finish with

- one declared decision;
- one positive case;
- one negative control;
- one evidence card; and
- one next-step recommendation.

## What this does not prove

This route does not prove live model quality, production safety, job readiness,
or mastery. It proves only that you can complete and explain a bounded
synthetic evaluation path.

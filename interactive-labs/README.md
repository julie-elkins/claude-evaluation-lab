# Interactive Evaluation Labs

This is a static, browser-based companion to the public LLM and Agent
Evaluation Lab. It gives learners a fast way to explore three evaluation
concepts before running the repository labs:

1. transport status versus semantic outcome;
2. evaluator composition and blocking evidence; and
3. agent trajectories, partial progress, and recovery; and
4. terminal-task success versus evidence-supported claim support.

The interaction uses synthetic, deterministic data. It does not call a model,
require credentials, store questions, or claim production readiness.

## Run locally

From this repository:

```bash
python3 -m http.server 8000
```

Open `http://localhost:8000/interactive-labs/`.

## Learner contract

Each interaction follows the same path:

- **Try** — change one declared condition.
- **Observe** — inspect the visible result.
- **Explain** — connect the change to the decision.
- **Verify** — check the evidence and limitation.

The catalog links to separate lab pages so learners can focus on one concept at
a time, return to the catalog, and continue deeper into the related course
lesson and executable repository lab.

## Worked artifact and feedback checkpoint

The trajectory lab is paired with a [worked Training Builder artifact](../course/WORKED_TRAINING_ARTIFACT_TRAJECTORY.md).
Use it to see how an objective, ordered learning path, evidence requirement,
accessibility path, assessment boundary, and limitation fit together.

Before adding provider-connected or live-model behavior, collect learner and
trainer feedback about clarity, accessibility, missing failure cases, and
false-pass risk through the public [learner feedback issue form](https://github.com/julie-elkins/claude-evaluation-lab/issues/new?template=learner-feedback.yml).
Keep reports public-safe: do not include credentials, private traces, personal
records, exam content, or confidential work. Feedback review is a prerequisite
for deciding whether a live extension is warranted.

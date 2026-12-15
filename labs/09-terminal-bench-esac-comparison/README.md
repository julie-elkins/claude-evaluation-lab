# Lab 9: Terminal-task success versus ESAC claim support

This offline lab compares two views of the same synthetic agent cases:

- a **terminal-task benchmark view**, which asks whether the task verifier
  accepted the result; and
- an **ESAC view**, which asks whether the completion claim is supported by
  outcome, recovery safety, evidence completeness, and claim support.

The lab is inspired by the difference between coding-agent task benchmarks and
evidence-supported assurance. It does not run Terminal-Bench, call a model, or
produce a provider or leaderboard score.

## Run it

```bash
uv run python labs/09-terminal-bench-esac-comparison/run_lab.py
uv run python labs/09-terminal-bench-esac-comparison/run_lab.py --json
```

## Try this

1. Predict which cases will pass the terminal-task view.
2. Predict which of those passes will remain supported under ESAC.
3. Run the lab and inspect the divergent cases.
4. Explain whether the appropriate action is release, hold, rollback, review,
   or revision.
5. Open the browser lab's code-review section and identify the metadata field
   that changes the decision.

The important cases are:

- a correct-looking result with missing evidence;
- a successful retry that duplicates a side effect;
- a final state reached from stale evidence; and
- a task verifier rejection.

## Expected result

The synthetic fixture contains five cases. Four pass the terminal-task view,
but only one supports the completion claim under all four ESAC dimensions.
That divergence is the teaching result; it is not a model score.

## What this lab proves

It demonstrates that task outcome and evidence-supported claim are separate
measurements and that a passing task result can still require hold, rollback,
or human review.

## What this lab does not prove

It does not establish live coding-agent reliability, production recovery,
Terminal-Bench performance, model quality, or learner outcomes. A live
comparison would require a separately frozen task-set revision, environment,
denominator, model and harness revisions, permissions, budget, stopping rules,
receipt boundary, and failed-attempt repository inspection.

## Related artifacts

- [Terminal-Bench repository](https://github.com/harbor-framework/terminal-bench)
- [Terminal-Bench paper](https://arxiv.org/abs/2601.11868)
- [ESAC-Bench repository](https://github.com/julie-elkins/esac-bench)
- [ESAC-Bench comparison protocol](https://github.com/julie-elkins/esac-bench/blob/main/docs/terminal-bench-esac-comparison.md)
- [ESAC-Bench Recovery Track](https://github.com/julie-elkins/esac-bench/blob/main/docs/benchmark-spec.md#recovery-track)
- [Interactive browser lab](../../interactive-labs/terminal-bench-esac.html)
- [Lesson 26: Benchmark Categories](../../course/lesson-scripts/lesson-26-benchmark-categories.md)

## What ESAC adds

ESAC is not a second task-benchmark score. It keeps four questions separate:

- Did the declared outcome occur?
- Was recovery safe, including after interruption or retry?
- Is the required evidence complete?
- Does that evidence support the completion claim?

That distinction makes it possible for a task-verifier pass to remain a hold,
rollback, review, or revision decision when the evidence path is incomplete or
unsafe. The comparison fixture is synthetic and does not produce a
Terminal-Bench result or a live ESAC score.

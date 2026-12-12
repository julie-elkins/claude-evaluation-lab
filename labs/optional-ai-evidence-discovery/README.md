# Optional Lab: AI Evidence Discovery & Validation 🔎

This offline lab teaches the difference between finding a source and validating
it for a decision. **Validation** means checking that a source is current,
relevant, within scope, and actually supports the claim.

## What you will learn

You will use a synthetic source set to distinguish supported, insufficient, and
conflicting evidence. You will record a search plan, inspect source status,
compare a robust evaluator with a deliberately weak evaluator, and write a
bounded decision.

## Why this matters

A fluent answer can cite a related source without proving its claim. If that
false pass is accepted, a trainer, evaluator, or decision-maker may treat
discovery as evidence and act on stale, incomplete, or conflicting information.

## Starting state

The lab is self-contained and uses only public synthetic data. It does not call
the network, a model provider, or an external search service.

The synthetic source set includes:

- a current source within scope;
- a related source that is not sufficient;
- a stale source;
- a current conflicting source; and
- an unavailable source.

## Run it

From the repository root:

```bash
uv run python labs/optional-ai-evidence-discovery/run_lab.py
```

To inspect the synthetic source inventory:

```bash
uv run python labs/optional-ai-evidence-discovery/run_lab.py --show-sources
```

## Expected result

The summary should show:

- four claim cases and five synthetic sources;
- robust results of `supported`, `insufficient`, `insufficient`, and
  `conflicting`;
- the related-source case caught as a negative control;
- the weak evaluator producing a false pass for the related-source case; and
- an evidence record containing the decision, search paths, source statuses,
  results, stopping rule, and limitations.

The lab should exit with code `0`. A zero exit code means the synthetic
assertions passed; it does not prove that a real information workflow is ready
for production use.

## Workflow map

```text
decision
   |
   v
direct -> alternative -> disconfirming -> gap search
   |
   v
source status -> claim/evidence check -> act, search, defer, or escalate
```

## Evidence to inspect

Review these fields in the JSON output:

- `source_set_revision`
- `search_paths`
- `robust_evaluator.results`
- `weak_evaluator.false_passes`
- `negative_control`
- `evidence_record.source_statuses`
- `evidence_record.stopping_rule`
- `what_it_does_not_prove`

## Try the failure

The negative control is `related-not-enough-001`. Its source is current and
related to the topic, but it does not support the approval claim. The robust
evaluator must return `insufficient`; the intentionally weak evaluator must
incorrectly return `supported`.

This is a negative control, meaning a deliberately bad case that checks whether
the evaluator can detect the failure it claims to measure.

## What this does not prove

This is an offline synthetic teaching control. It does not establish the truth
of real-world sources, live retrieval quality, citation correctness in a
production system, or the quality of a real decision.

## Optional extension

Add one source whose scope is correct but whose revision is unknown. Require the
learner to return `not_evaluated` instead of `supported`, and add the case to a
separate local fixture without changing the original synthetic baseline.

## Source to learning artifact

After the evidence record is complete, use the
[paper-to-learning-artifact template](../../docs/templates/paper-to-learning-artifact-template.md)
to design one small learner activity from a reviewed source. This is a
source-to-lesson transformation, not automatic course generation.

The learner should record:

- the audience, prerequisites, decision, and measurable objective;
- the source, revision, scope, provenance, and claims selected;
- one figure, equation, parameter, or data representation to inspect;
- what to try, observe, explain, and verify;
- one question that checks understanding rather than source recall;
- an equivalent text or static path for learners who cannot use the
  interactive representation;
- a related-but-insufficient or polished-but-unsupported negative control; and
- what remains unverified and requires human review.

The source can provide evidence and a useful representation. It does not
automatically provide the learner's reasoning, a complete lesson, or proof of
mastery. Keep the first activity public, synthetic where needed, and small
enough for another trainer to review.

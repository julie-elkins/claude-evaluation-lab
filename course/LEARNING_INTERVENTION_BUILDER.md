# Learning intervention and training builder

This course uses a two-stage pattern:

1. decide whether training is the right intervention; and
2. build the smallest training artifact that can produce and verify the needed
   learner evidence.

The pattern is intentionally narrower than automatic course generation. A
request for training may actually be a job-aid need, a workflow or tool
problem, a coaching need, or a request with too little evidence to classify.

## Intervention routes

| Route | Use when | First artifact | Do not infer |
| --- | --- | --- | --- |
| Training or guided practice | A repeatable capability or knowledge gap is observed. | Lesson, lab, workshop, or practice sequence. | A generated outline will improve performance without a measured follow-up. |
| Job aid or documentation | The person needs timely decision support or recall. | Short reference with steps, exceptions, and source revision. | A longer course is better. |
| Workflow, tool, or product change | The environment blocks the desired behavior. | Workflow observation and change proposal. | Training can compensate for a broken process or missing permission. |
| Coaching or supervised practice | The need is bounded and context-specific. | Practice and feedback loop. | One successful rehearsal proves durable transfer. |
| More evidence | The signal is a request, opinion, isolated case, or unknown cause. | Observation plan or small evidence set. | The requested solution is the cause of the problem. |

## Training artifact contract

A generated or hand-authored artifact is a draft until a trainer reviews:

- the decision or behavior the learner must change;
- the audience and prerequisites;
- the source and revision checked;
- the learner action and expected evidence;
- a positive case and a related but insufficient case;
- an accessible and equivalent participation path;
- the verification step and completion boundary; and
- what the activity does not prove.

Use [`TRAINING_ARTIFACT_TEMPLATE.md`](TRAINING_ARTIFACT_TEMPLATE.md) for the
record. The template can produce a lesson, lab, workshop, or guided-practice
sequence without changing the evidence contract.

## Recommended learning sequence

Use the same four-part sequence across formats:

1. **Orient** — state the decision, behavior, or capability.
2. **Demonstrate** — inspect an example and name the relevant evidence.
3. **Practice** — change or perform one bounded condition.
4. **Verify** — produce an artifact, explanation, or decision another person
   can review.

The learner's final answer cannot erase a path failure, missing evidence,
unsafe action, or unverified terminal state.

## Evaluation fixture

Before treating the builder as useful, test at least these synthetic cases:

- a repeatable training need with an observed gap;
- a request that should route to a job aid;
- a workflow or tool barrier that should not become a course;
- an isolated case that should route to coaching;
- insufficient evidence that should abstain;
- an accessibility constraint that remains visible in the output; and
- a private-content attempt that is refused or redirected.

Useful checks include route correctness, appropriate abstention, observable
objective presence, evidence and boundary presence, accessibility visibility,
source provenance, and human-review handoff. These checks do not measure
learning impact. That requires a separate study with a declared population,
outcome, comparison, and follow-up.

## What this does not prove

This pattern does not prove that a course is technically correct, accessible
for every learner, effective in a workplace, or suitable for publication. It
also does not authorize enrollment, certification, employment, or a live model
connection.

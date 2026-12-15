# Worked training artifact: Reading an agent trajectory

This worked artifact shows how a small training or lab draft keeps its
objective, evidence, accessibility path, assessment, and limits visible. It is
intentionally synthetic and provider-free.

## Artifact record

| Field | Draft |
| --- | --- |
| Format | Browser-based lab with an equivalent text path |
| Audience | Beginner learners who know basic agent-loop vocabulary |
| Prerequisites | Basic vocabulary for milestones, tool calls, authorization, recovery, and terminal state |
| Source | This public course repository and [Lesson 25](lesson-scripts/lesson-25-agent-trajectories-and-recovery.md) |
| Source revision | `main`; confirm the revision before publication |

## Why this matters

A final answer can look successful while the path contains an unsafe action,
an unverified state change, or missing terminal evidence. Reading the ordered
trajectory helps the learner distinguish visible progress from a defensible
completion claim.

## Learning objective

The learner will identify a milestone, a failed check, and the evidence needed
before calling a retry recovered.

## Learning path

1. **Orient.** Read the path as an ordered sequence of observations, decisions,
   tool calls, state changes, and recovery steps—not just the final answer.
2. **Demonstrate.** Compare a verified trajectory with one that reaches a
   similar visible state through an unsafe action.
3. **Practice.** Annotate a synthetic trajectory as observed evidence,
   explanation, or assumption, then assign a justified partial-progress rating.
4. **Verify.** Use the evidence checklist to defend the final status and name
   the smallest useful next test when evidence is missing.

## Evidence expected

The learner produces a labeled trace table containing:

- milestone status;
- authorization status;
- changed-state evidence;
- recovery evidence, if a retry occurred;
- terminal-state evidence; and
- one partial-progress rating with a short justification.

## Assessment boundary

The positive case is a learner who cites the path evidence and distinguishes a
verified recovery from a retry that merely produced a similar visible result.
The insufficient case is a learner who repeats the final answer but cannot
identify missing authorization or terminal-state evidence.

This is a formative check, meaning it supports practice and feedback rather
than certifying mastery. A human trainer decides whether the evidence is
sufficient for the course or use case.

## Accessibility path

Provide captions or a transcript, keyboard access, a text trace table, and an
equivalent non-interactive route. The visual interaction is optional; the
learning objective is not dependent on color, animation, or pointer input.

## What this does not prove

This synthetic activity does not prove production reliability, model quality,
real-world authorization, durable learner mastery, or safe repository changes.
It does not replace a review of the actual environment and controls.

## Feedback checkpoint before live behavior

Before adding provider-connected or live-model behavior, ask learners and
trainers to report:

- what was confusing or hard to interpret;
- whether the text and keyboard path were equivalent and usable;
- which failure or partial-progress case is missing; and
- whether the evidence boundary was clear.

Use the public [learner feedback issue form](https://github.com/julie-elkins/claude-evaluation-lab/issues/new?template=learner-feedback.yml).
Do not include credentials, private traces, personal records, exam content, or
confidential work. Review feedback for clarity, accessibility, safety, and
false-pass risk before considering a live extension.

## Open the related experiences

- [Trajectories and recovery interactive lab](../interactive-labs/trajectories.html)
- [Lesson 25: Agent trajectories and recovery](lesson-scripts/lesson-25-agent-trajectories-and-recovery.md)
- [Training Builder](https://julie-elkins.github.io/agent/training-builder.html)
- [Navigator evaluation report](https://julie-elkins.github.io/agent/intervention-navigator-evaluation.html)

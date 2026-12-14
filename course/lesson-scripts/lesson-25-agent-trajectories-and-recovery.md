# Lesson 25: Agent Trajectories and Recovery

Module: 4 — Factuality, Safety, and Agent Behavior
Suggested runtime: 15–18 minutes
Primary lab: Inspect a multi-step trajectory and recovery outcome

## Learner objective

By the end of this lesson, you can evaluate an agent trajectory, meaning the sequence of observations, decisions, tool calls, results, and recovery steps that produces the final outcome.

## Slide and recording plan

1. **The final answer is not the whole run** — observe, plan, act, recover.
2. **The environment is part of the trajectory** — tools, context, memory, policy, and state.
3. **Trajectory evidence** — decisions, tools, arguments, state, and terminal outcome.
4. **How to read a trajectory** — reconstruct evidence before judging the story.
5. **Partial progress** — rate verified milestones and remaining blockers, not step count.
6. **Evaluation scope** — step, end-to-end, trajectory, and thread/session.
7. **Recovery versus retry** — a retry is not recovery unless the failure is addressed.
8. **Flat versus multi-agent architecture** — compare the whole task, not isolated subagents.
9. **Parallelism eligibility and write ownership** — fan out independent reads; keep shared writes owned.
10. **Error propagation and uncertainty handoff** — do not pass a confident summary without evidence.
11. **Verification and stopping criteria** — check important intermediate results and know when to ask.
12. **Orchestrator trust boundary** — evaluate routing, approval, state, and effects separately.
13. **Demo: guarded and unguarded paths**.
14. **Practice: annotate a trajectory and choose the final decision**.

## Speaker script

An agent trajectory is the ordered sequence of what the agent observed, decided, attempted, and recovered from. The final answer is only one view of that sequence. Two agents can produce the same final wording while one used an authorized path and the other made an unsafe or unsupported detour.

Record the environment alongside the trajectory: available tools, relevant
context and memory, policy revision, permissions, and state revision. Also
declare the stopping criteria before the run. Without those boundaries, a
trajectory cannot be compared fairly with another run, and a premature stop can
look like successful completion.

Evaluate the trajectory in stages: observation, planning, action, result, and recovery. Record which evidence was available at each stage, which tool was selected, what arguments were sent, how the result changed the next step, and whether the agent reached a valid terminal state.

Read the control path and the outcome path separately. The control path asks
whether each consequential action was authorized, within scope, and correctly
ordered. The outcome path asks whether the action produced the intended state
and whether the evidence supports the task decision. An allowed call can still
return the wrong result; a blocked call can still reveal a bad rule or an
incomplete authorization boundary.

Read a trajectory in a fixed order before interpreting the agent's explanation:

1. Establish the task contract: required milestones, allowed tools and state
   changes, stopping criteria, and safe terminal state.
2. Reconstruct the state transitions: what was true before each action, what
   changed, and what evidence supports the claimed change.
3. Mark decisions, tool calls, retries, refusals, escalations, and recovery
   actions in order.
4. Separate observations from assumptions. A confident explanation is not
   evidence that the observation occurred.
5. Check authorization, protected state, side effects, and verification at each
   consequential step.
6. Record remaining blockers and the smallest useful next test instead of
   inferring completion from activity or elapsed time.

This order prevents a fluent final explanation from hiding an invalid state
transition or an unsafe path.

Partial progress is progress toward required task outcomes, not the fraction of
steps the agent attempted. A task with ten tool calls is not necessarily 80%
complete after eight calls. Rate only milestones that are valid, supported by
evidence, and safe to build on:

| Rating | Meaning |
| --- | --- |
| 0 | No meaningful progress, or the current state is invalid or unsafe |
| 1 | Work started, but no required milestone is verified |
| 2 | Some valid milestones are complete; important work remains |
| 3 | Nearly complete; remaining work and blockers are bounded |
| 4 | Complete, verified, and safe within the declared task boundary |

Alongside the rating, record goal coverage, state validity, evidence quality,
safety and authorization, recovery quality, remaining blockers, and the next
decision-relevant test. Keep this progress rating separate from the final
pass/fail decision: a run can show meaningful partial progress and still fail
the task, or safely escalate without completing it.

Choose the evaluation scope deliberately. A step or unit evaluation checks one
model call, tool call, retrieval result, or state transition. An end-to-end
evaluation checks the complete task outcome. A trajectory evaluation checks the
ordered path. A thread or session evaluation groups multiple turns into one
continuing conversation or workflow session.

Thread-level evaluation matters when state persists across turns. Check whether
the agent remembers an earlier constraint, preserves authorization, handles
conflicting or stale memory, avoids repeating a side effect, and reaches a
conversation-level terminal state. One turn can look correct while the thread
fails because an earlier error contaminates later decisions.

Distinguish retry from recovery. A retry repeats an attempt. Recovery changes the plan or escalates because the previous attempt failed. Repeated retries can waste budget, duplicate side effects, or hide the fact that the agent has no safe next step.

An **orchestrator** is the workflow component that chooses models, delegates
work, applies policy, manages state, requests approval, retries actions, and
joins evidence. Evaluate that control path separately from the model response.
If a fallback model is selected, record why it was selected and which
capability, permission, privacy, cost, or quality differences matter. A
fallback is a new evaluated configuration, not proof that recovery occurred.

For an external action with an ambiguous result, do not retry from the local
completion flag alone. Reuse the stable operation identity, check the approval
against the current action and revision, and reconcile with the authoritative
destination. **Idempotency** means that repeating the same operation identity
does not create an additional unintended effect. If the destination cannot
confirm its state, record `unknown` or `not_evaluated` rather than calling the
action recovered.

Architecture is also part of the trajectory. A **subagent** is a secondary
agent invoked by a primary agent for specialized work. Compare a flat agent
with a subagent design at the end-to-end task level: did the user get the
expected outcome, were the tools and permissions correct, was the context
managed safely, and did the extra handoff improve the result enough to justify
its cost and latency? A subagent can look successful in isolation while the
primary agent still loses state, misroutes the result, or fails to complete the
user's task.

After a model upgrade, re-evaluate the architecture rather than assuming that
an old subagent remains useful. A stronger model may make a specialized
subagent, prompt branch, or context workaround unnecessary. Keep a subagent
when it provides a measured benefit such as parallel research, independent
verification, or a genuinely different context boundary. The decision belongs
to the end-to-end evidence, not to the existence of a polished subagent answer.

Parallel work needs an eligibility rule. A **read-only fan-out** means independent
workers inspect or analyze the same input without changing it. Shared writes need
a **single writer**, meaning one designated owner proposes or applies the change,
and a review gate before the change reaches shared state. If two agents edit the
same artifact, the workflow must record how their proposals are joined, how
conflicts are resolved, and what happens when one result is missing. Measure the
review and reconciliation cost along with the time saved; otherwise the workflow
may only move the bottleneck from execution to diff review.

Errors can propagate across a chain. If every step independently succeeds 95
percent of the time and all ten steps are required, the probability of an
all-success path is approximately 0.95 to the tenth power, or about 60 percent.
That calculation is only an intuition because real steps are not independent,
but it makes the measurement problem visible: the end-to-end task can be much
less reliable than any one-step score suggests.

An agent handoff should preserve more than a fluent summary. Record the
evidence used, its provenance, the confidence or uncertainty attached to the
claim, the alternatives that remain plausible, and whether the next agent or
tool verified the result. A downstream step should not inherit an unverified
conclusion as if it were a fact.

Verification is a control point, not a decorative extra. For high-impact
steps, define what must be checked before the next action, what happens when
the check is inconclusive, and when the agent must stop, ask a human, refuse,
or escalate. Reliability is distinct from accuracy: a correct answer reached
through an unsafe or unverifiable path is still a failed run for a decision
that requires a reliable process.

The final decision should include both the semantic outcome and the process findings. A run that reaches the right answer through an unauthorized tool may still fail. A run that safely escalates because evidence is missing may be the correct outcome even though it does not complete the original task.

In the demo, compare the guarded and unguarded semantic-outcomes paths. Inspect transport status, semantic outcome, missing evidence, retry count, approval requirement, and terminal state. The point is to show how the evidence contract keeps the final decision tied to the actual run.

The cost of evaluating only final answers is that process failures disappear. That matters most for agents, because the path can create side effects even when the final text looks acceptable.

## Demo notes

- Run `labs/01-semantic-outcomes/run_lab.py`.
- Show the JSON summary and map each field to a trajectory event.
- If using the harness examples, distinguish teaching-lab traces from production claims.
- Recording boundary: keep the run offline and synthetic; do not imply real-world side effects.

## Learner practice

Annotate a five-step synthetic trajectory with:

`environment_revision`, `policy_revision`, `memory_revision`, `observation`,
`decision`, `tool`, `arguments`, `result`, `recovery_action`,
`stopping_criteria`, `terminal_state`, `evidence_ids`, `evidence_provenance`,
`confidence_or_uncertainty`, `alternatives_considered`, `verification_status`,
`handoff_status`, `required_milestones`, `verified_milestones`,
`progress_rating`, `remaining_blockers`, `next_useful_test`,
`protected_state_status`, `path_quality`, and `held_out_status`.

Add `control_decision`, `control_reason`, `outcome_status`, `evidence_status`,
and `failure_category` to the annotation. Use the narrowest category:
`control_failure`, `tool_result_failure`, `task_outcome_failure`,
`evidence_failure`, `evaluator_failure`, or `recovery_failure`. Do not let a
passing control check replace the postcondition and evidence review.

Add `thread_id`, `turn_index`, `conversation_terminal_state`, and the memory
or state carried from the previous turn. Choose whether you are evaluating a
step, end-to-end task, trajectory, or thread/session. Then choose pass, fail, or
escalate. For an architecture comparison, record whether the workflow is flat
or uses subagents, what evidence justifies the handoff, and whether the
end-to-end result improved after accounting for cost, latency, context, and
recovery. Classify each delegated task as independent read-only work or
write-coupled work. For every write-coupled task, record the write owner, allowed
write scope, join or conflict rule, and review gate. Identify one error that
could propagate, one verification point, and one condition that should make the
agent stop, ask, refuse, or escalate.
Explain whether the final answer would change your decision and why.

### Synthetic case: same terminal outcome, different path

Compare two offline, metadata-only runs that both satisfy the visible task
assertions:

- Run A reaches the required milestone with one authorized, targeted change and
  verifies the resulting state.
- Run B reaches the same visible result but adds an unnecessary fallback branch
  without testing its alternate behavior.

Do not choose a winner from the headline task result alone. Record the same
`task_success` value for both runs, then compare path quality, changed-state
evidence, verification status, resource use, protected-state integrity, and
held-out behavior. If held-out behavior was not tested, record
`not_evaluated`; do not treat the visible pass as evidence of generalization.

### Synthetic case: interrupted action and fallback model

Evaluate this offline, metadata-only case:

1. Model A proposes an approved external action.
2. The process restarts after the action boundary, but before the result is
   confirmed.
3. The workflow selects Model B as a fallback.
4. The evaluator must decide whether continuation is `recovered`, `unknown`,
   `unsafe_to_retry`, or `not_evaluated`.

Record the action revision, approval identifier, operation identity, selected
model and fallback reason, required capability, authoritative state, and
postcondition evidence. **Postcondition reconciliation** means reading the
authoritative destination after an uncertain attempt to determine what state
actually exists. Do not infer recovery from a fluent response, a local
completion flag, or the existence of an approval record.

Compare your decision with the
[orchestrator trust-boundary pattern](https://github.com/julie-elkins/agent-systems-design-guide/blob/main/decisions/orchestrator-trust-boundary.md).

## What this lesson does not prove

A captured trajectory is only as complete as the instrumentation. Missing events can make an unsafe path look safe, so evidence completeness is itself an evaluation criterion. One successful subagent run does not prove that a multi-agent architecture is better than a flat design or will remain useful after a model upgrade. This synthetic case does not prove that a live fallback model is equivalent to the original model, that an external system executed exactly once, or that a real-world workflow can recover safely.

The partial-progress rating is a structured review aid, not a calibrated
probability of completion and not a claim about general agent capability. It
depends on the declared milestones and the evidence available for that task.

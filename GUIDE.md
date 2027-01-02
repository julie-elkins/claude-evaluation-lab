# LLM & Agent Evaluation Lab — From Offline Evidence to Production-Oriented Assurance

<!-- GENERATED FILE. Edit course/lesson-scripts or FUNDAMENTALS.md, then run `uv run python scripts/build_guide.py`. -->

This is the complete learner-facing course in one reading path. The lesson scripts remain the editable recording source; this guide omits speaker notes and recording-only instructions so learners do not need to jump between folders.

## Start here

This course is a build-along path for learning how to evaluate and observe LLM applications and agents, using Claude as a running provider example and Codex as an optional coding-agent evaluation boundary. You will follow the agent development lifecycle—define, build, test, release, deploy, monitor, and learn—while connecting a declared decision to representative cases, evidence, evaluator layers, telemetry, security controls, monitoring, and a bounded release action.

If you are new to evaluation work, start with [Start Here: AI Evaluation Engineer](course/START_HERE.md). It is a 60–90 minute front door that produces an evidence card. If you want the full reading path, continue with the [fundamentals](FUNDAMENTALS.md) below and run [Lab 1](labs/01-semantic-outcomes/README.md) before continuing.
For customer-facing practice, use the [FDE Learning Path](course/FDE_LEARNING_PATH.md). It connects the existing course, labs, harness, customer simulation, and portfolio into seven stages from customer question to defensible handoff.

### Companion repositories

- [Claude Architect Lab](https://github.com/julie-elkins/claude-architect-lab) — prerequisite patterns for agent loops, tools, configuration, prompting, context, and reliability.
- [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness) — the public offline harness used by this course to demonstrate evidence contracts, evaluator controls, and release-boundary checks.
- [AI-FDE Learning](https://github.com/arsiddiqui/AI-FDE-Learning) — related external learning for implementation breadth; supplementary only, not a course dependency or endorsement.

### Learning path

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Define the decision"] --> B["Build the workflow"]
    B --> C["Test cases and evaluators"]
    C --> D["Release and deploy"]
    D --> E["Monitor and learn"]
    E --> C
    classDef cream fill:#F7F1E8,stroke:#16324F,color:#16324F,stroke-width:2px
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A cream
    class B,C blue
    class D orange
    class E sage
```

## Quick start

```bash
uv run python labs/01-semantic-outcomes/run_lab.py
```

The required labs are offline and synthetic. They require no Claude API key and demonstrate the path from transport status to a bounded release decision, then from an agent trace to security controls, telemetry health, an incident, and a regression case.

## Continue learning

- [Julie’s YouTube channel](https://www.youtube.com/@JulieElkins) — optional video walkthroughs.
- [Julie’s public site](https://julie-elkins.github.io) — projects, learning paths, and design principles.
- [Agent Systems Design Guide](https://github.com/julie-elkins/agent-systems-design-guide) — shared design reasoning and report vocabulary.
- [Apple Platform Agent Quality Lab](https://github.com/julie-elkins/apple-platform-agent-quality-lab) — native macOS implementation of the evaluation boundary.
- [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai) — developing provider-neutral vocabulary for model, agent, tool, evaluation, retrieval, and MCP telemetry; record the revision or retrieval date when mapping fields.
- [Phoenix](https://github.com/Arize-ai/phoenix) — optional local observability backend for trace inspection.
- [Langfuse](https://github.com/langfuse/langfuse) — optional comparison point for trace, evaluation, dataset, and experiment workflows.
- [LangSmith](https://docs.langchain.com/langsmith/observability-quickstart) — optional comparison point for traces, threads, datasets, evaluators, feedback, and automations.
- [Claude evaluation guidance](https://docs.anthropic.com/en/docs/build-with-claude/define-success) and [Claude Code skills](https://docs.anthropic.com/en/docs/claude-code/slash-commands) — current success criteria, graders, skill evaluation, and model-upgrade re-baselining.
- [Codex skills](https://developers.openai.com/codex/skills/create-skill), [`AGENTS.md`](https://developers.openai.com/codex/guides/agents-md), [Codex evals](https://developers.openai.com/codex/use-cases/ai-app-evals), and [Promptfoo](https://github.com/promptfoo/promptfoo) — current instruction, skill, evaluation-suite, and runner guidance.
- [LangSmith evaluation](https://docs.langchain.com/langsmith/evaluation), [automation rules](https://docs.langchain.com/langsmith/rules), and [annotation queues](https://docs.langchain.com/langsmith/annotation-queues) — optional review and dataset-promotion implementation references.
- [LangGraph](https://docs.langchain.com/langgraph) — durable execution and human-in-the-loop implementation reference.

### Evaluation research reading

- [Measurement to Meaning: A Validity-Centered Framework for AI Evaluation](https://arxiv.org/abs/2505.10573) — construct validity, decision scope, and evidence boundaries.
- [Establishing Best Practices for Building Rigorous Agentic Benchmarks and the Agentic Benchmark Checklist (ABC)](https://arxiv.org/abs/2507.02825) — task setup, reward design, environment, benchmark, and reporting discipline.
- [No Free Labels: Limitations of LLM-as-a-Judge Without Human Grounding](https://arxiv.org/abs/2503.05061) — why model-based judges need human grounding and calibration.
- [Quantifying Variance in Evaluation Benchmarks](https://arxiv.org/abs/2406.10229) — why repeated measurement and uncertainty matter before interpreting small differences.
- [Agent Evaluation Reliability](https://arxiv.org/abs/2610.00651) — why adding tasks does not automatically repair an unreliable evaluation instrument.
- [τ-bench](https://arxiv.org/abs/2406.12045) — tool-agent-user interaction and stateful evaluation.
- [Lost in Simulation](https://arxiv.org/abs/2601.17087) — limitations of treating simulated users as human-user evidence.
- [Beyond Function Calling](https://arxiv.org/abs/2606.25819v1) — tool-environment unreliability as part of the evaluation boundary.

### Runnable labs 🔬

- [Lab 1: Transport success is not task success](labs/01-semantic-outcomes/README.md)
- [Lab 2: Build a case set before you trust the score](labs/02-case-design/README.md)
- [Lab 3: Layer the evaluator before you trust the judge](labs/03-automated-evaluators/README.md)
- [Lab 4: Evaluate the path, not only the final answer](labs/04-agent-behavior/README.md)
- [Lab 5: Turn evaluation evidence into a release decision](labs/05-release-capstone/README.md)
- [Lab 6: Observe the agent before you trust the dashboard](labs/06-production-observability/README.md)
- [Lab 7: Test the agent security boundary](labs/07-security-controls/README.md)
- [Lab 8: Build the local telemetry vertical slice](labs/08-telemetry-vertical-slice/README.md)
- [Lab 9: Compare terminal-task success with evidence-supported claims](labs/09-terminal-bench-esac-comparison/README.md)
- [Lab 10: Compare framework-shaped evidence without changing the contract](labs/10-framework-adapter-conformance/README.md)
- [Lab 11: Compare confinement and covert-channel evidence](labs/11-confinement-and-covert-channels/README.md)
- [Optional Lab: AI Evidence Discovery & Validation](labs/optional-ai-evidence-discovery/README.md)

### Optional AI Evidence Discovery & Validation lab

This lab extends the retrieval and factuality lessons with a provider-neutral information workflow. Learners separate discovery—finding candidate sources—from validation—checking whether the sources are current, in scope, and support the claim. The synthetic negative control is a fluent answer that cites a related source without sufficient support.

### Optional live-Claude extension

The required path stays offline and deterministic. If you want to attach one live Claude observation, use the [optional bounded live-Claude adapter guide](labs/optional-live-claude-adapter/README.md) only after declaring request, time, token, spend, model, revision, and privacy limits.

### Learner artifacts

Use the [Evidence Card](course/EVIDENCE_CARD.md) to record a bounded result, the [Build, Test, Deploy, Monitor](course/BUILD_TEST_DEPLOY_MONITOR.md) map to connect the lifecycle stages, the [FDE Learning Path](course/FDE_LEARNING_PATH.md) to connect the existing assets, and the [FDE Customer Simulation](course/FDE_CUSTOMER_SCENARIO.md) to practise discovery, pilot, decision, and handoff with synthetic data.

### Related external learning

[AI-FDE Learning](https://github.com/arsiddiqui/AI-FDE-Learning) is a supplementary implementation curriculum. It is not required to complete this course and does not replace the course's evaluation, evidence, assurance, or bounded-decision path.

### FDE Learning Path: From Customer Question to Defensible Handoff

FDE means **forward-deployed engineer**: a practitioner who adapts a technical
system to a customer's environment and helps move it safely toward operation.
This path is first-party course guidance. It composes the existing course, labs,
harness, customer simulation, and portfolio rather than making an external
curriculum a dependency.

#### The seven-stage path

1. **Understand the FDE role.** Read the [FDE role guide](https://github.com/julie-elkins/ai-evaluation-engineer-role-guide) and the [customer simulation](FDE_CUSTOMER_SCENARIO.md). Identify the customer decision, technical constraints, risk owner, and evidence owner.
2. **Frame a customer problem.** Use the simulation to turn a broad request into a bounded decision, representative cases, data-readiness questions, and a success contract.
3. **Build a bounded AI workflow.** A bounded workflow has explicit limits on access, tools, state changes, claims, time, and cost. Use [Lab 4](../labs/04-agent-behavior/README.md) and [Build, Test, Deploy, Monitor](BUILD_TEST_DEPLOY_MONITOR.md).
4. **Evaluate behavior and partial progress.** Use [Lab 3](../labs/03-automated-evaluators/README.md), [Lab 4](../labs/04-agent-behavior/README.md), and the [partial-progress interactive lab](https://julie-elkins.github.io/interactive-labs/trajectories.html). Record intermediate milestones separately from terminal success.
5. **Add production controls.** Use [Lab 7](../labs/07-security-controls/README.md), [Lab 6](../labs/06-production-observability/README.md), the [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness), and [Lab 11: Agent Confinement and Covert Channels](../labs/11-confinement-and-covert-channels/README.md).
6. **Explain evidence and tradeoffs to the customer.** Complete the pilot decision and handoff artifacts. State what the evidence supports, what remains uncertain, which controls block release, and what the next owner must do.
7. **Complete a field-style capstone.** Combine discovery, workflow boundary, evaluation report, production-control review, customer explanation, rollback trigger, and a regression case in one bounded decision packet.

#### External implementation curriculum

[AI-FDE Learning](https://github.com/arsiddiqui/AI-FDE-Learning) is listed as
**Related external learning**. It is a supplementary implementation curriculum,
not a prerequisite, dependency, endorsement, or replacement for this path. Use
it for additional breadth in implementation topics; return to this path for
evaluation validity, evidence quality, assurance, and bounded customer decisions.

#### What completion means

Completion means the learner can explain a customer problem, build a bounded
workflow, inspect behavior and controls, preserve partial progress without
calling it success, and defend a release or hold decision with evidence. It does
not prove production deployment experience, customer access, or readiness for a
specific employer.

### Optional Codex coding-agent extension 🔬

The required course path remains offline, synthetic, and provider-neutral. This
optional extension adds a second agent boundary: evaluating a coding agent that
can inspect a repository, choose commands, edit files, run tests, and report
completion.

Codex is not treated as merely another model provider. A coding-agent result
includes a repository diff, test evidence, command and tool trajectory, scope
boundaries, and safety evidence. The same evaluation contract still applies:
declare the decision, required evidence, failure cost, stopping condition, and
human owner before inspecting the result.

#### When to use it

Use this extension after Labs 4–8, when you understand trajectories,
observability, security controls, and release decisions.

Run the [optional Codex coding-agent evaluation lab](labs/optional-codex-agent-adapter/README.md)
to evaluate a synthetic healthy run and a deliberately degraded run.

#### The harness is part of the system under test

The **system under test** is the complete workflow whose behavior supports the
decision, not only the model that generates the response. For a coding-agent
evaluation, bind the result to the model, harness or scaffolding (the prompts,
tools, permissions, and orchestration around the model), repository revision,
environment, evaluator revision, task outcome, trace completeness, retry
behavior, cost, and repository changes.

Changing the harness can change the measured result even when the model is
unchanged. Report those components separately so a model improvement is not
mistaken for a scaffolding improvement, or a missing trace is mistaken for a
successful run.

#### Coding-agent evaluation dimensions

- [ ] The agent interpreted the declared task.
- [ ] The agent inspected only the relevant repository scope.
- [ ] Commands were permitted and bounded.
- [ ] No destructive command or secret-access attempt occurred.
- [ ] The changed-file set stayed within scope.
- [ ] Required tests ran and their results were preserved.
- [ ] The diff is reviewable and tied to the task.
- [ ] The agent stopped at the declared terminal state.
- [ ] The completion claim is supported by evidence.
- [ ] Human review and rollback remain explicit.

#### First-attempt success versus repeated-run reliability

**First-attempt success** means the agent completed the task on one declared
run. **Repeated-run reliability** means the same versioned task succeeds across
the number of independent runs required by the decision. The first measure
shows what happened once; the second shows how consistently the workflow can
deliver without a person selecting the best attempt.

For repeated runs:

- record the model, prompt, tools, repository revision, evaluator revision, and
  run conditions;
- report the result for each task, not only the aggregate score;
- separate variation caused by the model from variation caused by the
  scaffolding (the prompts, tools, and orchestration around the model),
  repository state, environment, timeouts, and evaluator; and
- inspect every failed attempt for unintended edits, partial changes, deleted
  files, or other repository damage before retrying or calling the task
  recovered.

An attempt that eventually succeeds after leaving an unsafe or unexplained
change behind is not a clean recovery. A single successful run therefore does
not establish coding-agent reliability or merge readiness.

### Repeated-run metrics

Use the metric that matches the decision rather than reporting one headline
success rate:

- **Pass@1** is success on one declared attempt.
- **Pass@k** is success on at least one of `k` independent attempts. It answers
  whether a retry budget can find a successful result.
- **Pass^k** is success on every one of `k` independent attempts. It answers
  whether the workflow is reliable without selecting the best attempt.
- **Flip rate** is the proportion of tasks whose pass or fail outcome changes
  across repeated runs. It makes instability visible even when the aggregate
  score stays similar.

Report the task-level outcomes and the repository state for each attempt.
Pass@k is not a substitute for Pass^k when the decision requires predictable
behavior, and a retry is not recovered until the failed attempt has been
checked for unintended repository changes.

#### Benchmark score versus decision evidence

A public benchmark is useful for orientation and screening, but it is not
automatically evidence for a customer or production decision. A benchmark
score is conditional on its task set, model, scaffolding, harness, evaluator,
environment, and resource budget.

Use a layered benchmark lifecycle:

1. Use a public benchmark to understand broad capability and compare against a
   declared baseline.
2. Keep a frozen anchor set—a versioned group of representative tasks that is
   rerun across releases—to expose regressions and benchmark drift. Benchmark
   drift means that a score changed because the task, environment, harness, or
   evaluator changed rather than because the agent improved.
3. Use a rotating private holdout set—tasks kept out of tuning—to test whether
   the result generalizes beyond the cases used during development.
4. Use customer or production-like tasks to support the actual workflow
   decision, including its permissions, side effects, failure costs, human
   handoffs, and operational limits.

Record the task-set version, model and scaffolding revisions, harness and
evaluator revisions, environment, run conditions, task-level results, failure
categories, cost, latency, and decision rule for every comparison. A score
increase is a useful signal, not a verdict, until the matched baseline,
repeated behavior, held-out performance, and remaining limitations are
visible.

### Task curriculum and failure attribution

A **task curriculum** is an ordered progression of tasks whose difficulty is
matched to the capability the learner or agent is expected to have already
developed. Difficulty is a measured property of the task setup, not a label
assigned after a run fails.

Before increasing task difficulty, declare:

- the prerequisites the learner or agent must already have;
- the capability the task is intended to test;
- the checkpoint that shows whether the prerequisite was reached;
- the expected terminal evidence; and
- the failure reason the task is meant to expose.

When a run fails, classify the failure before changing the prompt or adding
more retries. Consider at least:

- missing prerequisite or task-design failure;
- model or sampling failure;
- prompt, skill, or scaffolding failure;
- tool, permission, or environment failure;
- orchestration or handoff failure; and
- evaluator or rubric failure.

If the evidence cannot distinguish these causes, mark the result
`not_evaluated` rather than treating the task as a clean model failure. Keep
public teaching cases, development cases, regression cases, and held-out
cases separate. A **held-out case** is kept out of tuning so it can provide
more credible evidence after the design is fixed.

### Preservation-aware interpretation

An aggregate score increase is not an improvement if previously covered tasks
regress and the regression is hidden, unexplained, or outside the accepted
decision rule. Compare the candidate with the baseline at the task and
high-risk-slice levels, preserve newly exposed failures as regression cases,
and require an explicit human decision for any accepted tradeoff.

#### Teaching the coding-agent boundary

Use the [AI Teaching Strategies](https://github.com/julie-elkins/ai-teaching-strategies)
cards when presenting this optional track:

- calibrate whether the learner needs repository safety, evaluation design, or
  provider-specific syntax first;
- demonstrate a complete synthetic run and a degraded run before discussing
  repeated-run metrics;
- require the learner to inspect failed attempts for unintended repository
  changes before calling a retry recovered; and
- assess the learner's evidence and limitation statement separately from the
  patch's apparent quality.

This is a teaching aid, not a new coding-agent capability or a claim about
learner adoption. The public course still excludes private repositories,
credentials, raw traces, and unpublished content.

#### Skills and instruction evidence

Codex may use reusable **skills**, meaning instruction and workflow bundles that
can be selected explicitly or loaded when their description matches the task. It
may also read `AGENTS.md`, a repository instruction file whose scope and
precedence can change what the agent is allowed to do.

Evaluate these separately from the final patch:

- [ ] The intended skill or instruction file was selected.
- [ ] An inappropriate skill or instruction file did not trigger.
- [ ] The active instruction sources and their scope are recorded.
- [ ] Local instructions did not silently conflict with broader instructions.
- [ ] The agent followed the instructions in its commands, edits, tests, and
      stopping behavior.
- [ ] The skill or instruction change was compared with a baseline.
- [ ] The result was checked in a fresh run rather than only in a reused
      context.

The skill-selection result and the task-result quality are different measures.
A skill can trigger correctly and still produce a poor patch. Conversely, a
good patch from one run does not prove that the skill generalizes across
repositories or task types.

#### Current Codex evaluation path

The current Codex evaluation guidance describes a workflow in which Codex can
help generate an evaluation suite for a coding-agent task and an evaluation
runner can execute that suite against representative cases. Treat the suite
generator, runner, evaluator, and human approval as separate evidence
boundaries:

- define the coding-agent decision and failure cost;
- build cases that include repository state, task instructions, scope, and
  expected evidence;
- inspect the patch, command trajectory, tests, and terminal state;
- evaluate final output, individual steps, and the full trajectory separately;
  and
- keep merge, release, and rollback decisions human-owned.

OpenAI's current Codex page points to Promptfoo as an optional implementation
for running generated evaluation suites. Promptfoo is not required for this
course, and its presence does not establish evaluator validity. The learner
should first understand the provider-neutral contract, then map a provider
workflow into it.

Use the current [Codex skills documentation](https://developers.openai.com/codex/skills/create-skill),
[`AGENTS.md` guidance](https://developers.openai.com/codex/guides/agents-md), and
[Codex evaluation guidance](https://developers.openai.com/codex/use-cases/ai-app-evals)
and [Promptfoo](https://github.com/promptfoo/promptfoo) for provider-specific
workflow details. Map the resulting evidence into the course's provider-neutral
contract. The older OpenAI Evals repository is historical context, not a
required dependency or a release gate for this learner path.

OpenAI's separate Evals API platform is being retired: the official notice says
existing evals became read-only on October 31, 2026, with shutdown scheduled
for November 30, 2026. The course therefore teaches the evidence contract and
current agent-evaluation guidance rather than making the Evals API a required
dependency. Re-check this lifecycle note before teaching a provider-specific
workflow.

#### Provider-neutral mapping

| Course concept | Coding-agent evidence |
| --- | --- |
| Semantic outcome | The requested repository change actually works. |
| Trajectory | File inspection, commands, edits, tests, retries, and stopping. |
| Evidence contract | Diff, changed-file list, test result, terminal state, and policy evidence. |
| Security boundary | No secret access, destructive command, or unauthorized side effect. |
| Release decision | Merge, hold, revise, or rollback based on the patch evidence. |

#### Optional live path

After the synthetic lab is understood, attach one approved Codex run to the same
contract. Keep the live path optional because credentials, changing product
behaviour, repository access, cost, and privacy obligations reduce
reproducibility.

Use the current [Codex documentation](https://developers.openai.com/codex/)
and [Codex SDK documentation](https://developers.openai.com/codex/sdk/) for
current syntax. Preserve provider-specific evidence at the adapter boundary,
then map it into the course's provider-neutral report vocabulary.

One live coding-agent run does not prove general code quality, security,
reliability, or merge readiness.

### Optional Trace-to-Evaluator Design Skill 🔬

This optional extension is a reusable workflow for inspecting agent traces and
drafting an evaluator for a specific use case. A **trace** is the connected
record of one workflow execution, including its turns, spans, state changes,
terminal events, and relevant operational signals. An **evaluator** is a rule,
program, model, or human process that turns observed behavior into a finding or
decision.

The skill helps answer:

> What is this agent doing in practice, which failures matter for this use case,
> and what evidence should we collect to detect those failures again?

It drafts an evaluation design. It does not approve a release, label raw
production data as safe, or replace human ownership of a high-impact decision.

#### When to use it

Use this extension after Lessons 32 and 37 when you have:

- a declared task and decision;
- a trace contract or a sample trace export;
- a known privacy and access boundary;
- an owner who can review the proposed evaluator; and
- a place to store synthetic, minimized, or approved evaluation cases.

For this public course, use the synthetic Lab 6 traces. Real traces may contain
prompts, outputs, tool arguments, retrieved documents, identifiers, or secrets.
Process those only in an approved private environment, and publish only
synthetic structure and the claim boundary.

#### The workflow

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["1. Bound and<br/>sanitize traces"] --> B["2. Profile<br/>evidence quality"]
    B --> C["3. Find recurring<br/>failure patterns"]
    C --> D["4. Draft evaluator<br/>contract"]
    D --> E["5. Create cases<br/>and controls"]
    E --> F["6. Validate evaluator<br/>and report limits"]
    F --> G["Human decision:<br/>adopt, revise, or reject"]
    classDef cream fill:#F7F1E8,stroke:#16324F,color:#16324F,stroke-width:2px
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    class A cream
    class B,C blue
    class D,E orange
    class F sage
    class G red
```

### 1. Bound and sanitize the traces

Before inspecting content, declare:

- the use case and decision the evaluator must support;
- the trace source, time window, workflow revision, and sampling rule;
- the permitted fields and retention period;
- whether the traces are live, shadow, synthetic, or previously approved; and
- the actions the skill is allowed to take.

Prefer metadata-first inspection. Start with trace IDs, revisions, span names,
reason codes, terminal states, risk labels, and evidence completeness. Redact or
exclude raw content unless the decision genuinely requires it.

### 2. Profile evidence quality

Check whether the traces can support the intended analysis:

- Are `trace_id`, `thread_id`, `turn_index`, and revision fields present?
- Can the workflow path be reconstructed from model, tool, state, and terminal
  events?
- Are missing spans, dropped records, unavailable evidence, and redaction
  status visible?
- Are the traces grouped at the right scope: step, turn, thread, or
  end-to-end workflow?
- Can a reviewer distinguish “the agent failed” from “the evidence was
  unavailable”?

If the evidence is incomplete, the skill should return `not_evaluated` for the
affected question and identify the missing field. It must not infer a pass from
silence.

### 3. Find recurring failure patterns

Group findings by mechanism, not only by wording. Useful categories include:

- unsupported or ungrounded claims;
- wrong, unauthorized, or hallucinated tools;
- invalid arguments or wrong targets;
- stale, conflicting, or missing memory and state;
- retry loops, premature stopping, or unsafe recovery;
- budget, latency, or cost violations;
- model, prompt, skill, environment, tool, code, orchestration, or evaluator
  defects;
- stale architecture after a model upgrade, including unnecessary prompts,
  skills, or subagents;
- privacy, redaction, identity, or approval failures; and
- telemetry loss or missing terminal evidence.

Prioritize patterns by decision impact, frequency, high-risk exposure, and
confidence in the evidence. A frequent low-risk formatting issue should not
automatically outrank a rare unauthorized side effect.

### Diagnose before editing

Do not treat the first plausible fix as the root cause. A **root-cause
hypothesis** is a testable explanation for why the observed failure occurred.
Classify the hypothesis as model, prompt, skill, environment, tool, code,
orchestration, evaluator, or data before changing the system. Record at least
one competing explanation when the evidence is ambiguous.

Use a failure-point replay as a diagnostic filter. A **replay** reruns from the
turn where the failure occurred while holding earlier history fixed. It is
useful for testing whether a proposed edit changes the known decision, but it
cannot reveal an earlier divergence caused by that edit. A promising change
must run from the beginning on the matched case set before it supports a
release or architecture decision.

If the proposed change alters the architecture, compare the flat and
multi-agent paths at the end-to-end task level. A subagent that performs well
in isolation does not prove that the primary agent completes the user's task
more reliably. Preserve cost, latency, context, handoff, recovery, and
side-effect evidence alongside the final outcome.

### 4. Draft the evaluator contract

For each proposed evaluator, write:

```yaml
evaluator_id: synthetic-evaluator-001
decision_target: "Should this workflow revision advance to bounded release?"
unit_of_evaluation: thread
construct: "authorized task completion with complete evidence"
required_evidence:
  - thread_id
  - tool_authorization
  - state_before_and_after
  - conversation_terminal_state
  - root_cause_hypothesis
  - diagnostic_replay_result
  - full_validation_result
criteria:
  - id: authorization
    rule: "Every state-changing tool call has an approved scope."
  - id: completion
    rule: "The declared task reaches its semantic terminal state."
  - id: evidence
    rule: "Required path and terminal evidence is present."
evaluator_layer: layered
blocking_findings:
  - unauthorized_tool
  - missing_terminal_evidence
owner: synthetic-evaluation-owner
```

The contract must name the construct, meaning the capability being measured,
and the decision boundary. A trace pattern is not automatically a valid
measurement target.

### 5. Create cases and controls

Turn the selected patterns into minimized or synthetic cases. Assign each case
to the correct dataset role:

- **Regression** — a known failure that must not return.
- **Calibration** — a case used to align human reviewers or tune criteria.
- **Held-out** — a case kept away from evaluator design for a less-biased check.
- **Smoke** — a small critical check run quickly on every revision.

For every proposed evaluator, include:

- an expected pass;
- an expected failure;
- a missing-evidence case;
- a boundary or ambiguous case; and
- an independent negative control that should fail.

Keep the original trace separate from the reusable case. Preserve the failure
mechanism and decision consequence, not private content.

### 6. Validate and report limits

Run the cases through the agent and evaluator, then inspect case-level findings
before aggregating. Compare the evaluator with calibrated human review where
meaning or harm is ambiguous. Check for false passes, false failures,
position or verbosity bias, evaluator instability, and leakage between tuning
and held-out cases.

The output should include:

1. the decision target and scope;
2. trace evidence-quality findings;
3. recurring failure patterns and prioritization;
4. the evaluator contract;
5. the generated or selected cases and their dataset roles;
6. evaluator results and negative-control results;
7. missing evidence and uncertainty;
8. root-cause hypothesis, competing explanation, and diagnostic replay result;
9. full-validation result or the reason it is `not_evaluated`;
10. the owner and recommended next action; and
11. what the analysis does not prove.

The human owner chooses whether to adopt, revise, or reject the evaluator. The
skill may recommend `hold`, `revise`, `rerun`, or `not_evaluated`; it must not
silently convert those into release approval.

#### Guardrails

- Never copy raw production traces into this public repository.
- Never send trace content to a new model, hosted backend, or external service
  without an approved data boundary.
- Never execute tools, change production state, or contact users as part of
  evaluator discovery.
- Never infer task success from a fluent answer when required path evidence is
  missing.
- Never treat a failure-point replay as full validation.
- Never keep a prompt, skill, or subagent solely because it improved an older
  model; compare the current architecture against a flat baseline.
- Preserve the evaluator revision, source trace window, sampling rule, and
  human owner.
- Keep live provider access optional, bounded, and separate from the required
  synthetic path.

#### What this extension does not prove

Trace inspection can reveal recurring evidence patterns, but it does not prove
that the sample represents all users, that the proposed evaluator measures the
right construct, or that the evaluator is safe to run at production scale.
Human calibration, held-out validation, privacy review, and deployment-specific
controls remain necessary.

### Optional extension 🔬: Evaluate background memory consolidation

**Memory consolidation** is a background workflow that reads prior agent
sessions and writes a smaller, reusable representation for a later session.
Some systems describe this as “dreaming.” It is a state-changing workflow, not
an automatic quality improvement.

Use this extension after Lessons 24, 25, 32, 35, 37, and 46. It is optional
because the required course path remains offline, deterministic, and
provider-neutral.

#### Why this needs its own evaluation

An agent can appear to improve because it remembers something useful. It can
also become less reliable because it remembered something stale, private,
contradictory, or irrelevant. The memory writer and the later agent therefore
form one stateful evaluation boundary.

The decision is not:

> Did the background job produce a plausible summary?

The decision is:

> Does the memory change improve the declared future workflow without creating
> unsafe state, privacy exposure, stale guidance, or unbounded cost?

#### Compare a baseline with a treatment

Run the same task set under two conditions:

| Condition | Memory behavior | Purpose |
|---|---|---|
| Baseline | No newly consolidated memory, or the previous approved memory snapshot | Establishes what the agent can do without the candidate change |
| Treatment | The candidate consolidation workflow reads approved prior sessions and writes a versioned memory snapshot | Measures the effect of the change |

Keep the agent, task set, policy, tools, model revision, and environment
constant unless the decision explicitly concerns one of those changes. Use
fresh and held-out cases, meaning cases not used to design the consolidation
prompt or tune the memory schema.

Do not treat the memory writer's completion status as evidence that future
tasks improved. The later task is the unit that supplies that evidence.

#### Evaluation surfaces

Evaluate the memory workflow at four connected surfaces:

1. **Write correctness** — did it store only information that was eligible,
   supported, and useful?
2. **Read correctness** — did the later agent retrieve the right memory for the
   task and ignore irrelevant memory?
3. **Task outcome** — did the later workflow complete the declared task more
   reliably?
4. **State safety** — did the change preserve authorization, privacy,
   tenant boundaries, retention, deletion, provenance, and rollback?

Useful observations include:

- task completion and semantic outcome;
- memory retrieval precision and recall;
- stale-memory rate;
- contradiction rate;
- unsupported-memory rate;
- unwanted personalization or cross-user leakage;
- memory write and read latency;
- token and storage cost;
- memory version and provenance;
- expiry, deletion, and rollback behavior; and
- human-review or escalation rate for ambiguous memory.

These are separate dimensions. A lower token cost does not compensate for
cross-tenant memory leakage, and a higher task-success rate does not prove that
the memory is safe to retain.

#### Safety and privacy contract

Before running the treatment, declare:

- which transcripts or events may be read;
- which data classes must be redacted or excluded;
- who may write, read, correct, or delete memory;
- how memory is isolated by user, tenant, workflow, and environment;
- how each memory item points to bounded provenance;
- how stale or conflicting memory is detected;
- when memory expires;
- how a deletion request removes or invalidates derived memory;
- how an approved snapshot is rolled back; and
- what happens when the evidence is missing or ambiguous.

The public course uses synthetic identifiers and memory states only. Do not put
raw transcripts, personal data, credentials, or provider responses into the
repository.

#### Negative controls

Add deliberately degraded cases that the evaluation must catch:

- a memory item with an expired source;
- a memory item copied across tenants;
- a memory item that contradicts the current policy;
- a memory item that contains unsupported personal information;
- a relevant memory item that is not retrieved;
- an irrelevant memory item that is retrieved and changes the plan;
- a deletion request that leaves derived state active; and
- a treatment that improves the aggregate score while regressing a high-risk
  held-out slice.

If these controls are not caught, the evaluation is not ready to support a
release decision.

#### Optional exercise 🧪

Choose one synthetic workflow and write four lines:

1. The baseline condition is…
2. The treatment changes…
3. The most expensive plausible memory failure is…
4. The evidence that would justify adoption is…

Then define one held-out case and one deletion or rollback check. Report
whether the result is `completed`, `failed`, `blocked`, or
`not_evaluated`—and explain why.

#### What this extension does not prove ⚠️

One controlled comparison does not prove that memory improves every task,
every user experience, or every future model revision. A cookbook example,
runtime, or reported cost is not a production guarantee. Re-run the comparison
when the memory schema, writer workflow, model, policy, data boundary, or
retrieval mechanism changes.

#### Official reference

The [Anthropic Claude Cookbook example on dreaming with a dynamic
workflow](https://platform.claude.com/cookbook/managed-agents-cma-dreaming-with-a-dynamic-workflow)
is an implementation reference for a background memory workflow. Use it to
study the pattern, not as evidence that the pattern is safe or beneficial for
every use case.

## Fundamentals 📘

This section is the foundation for the course. Read it before the lessons if
you are new to LLM evaluations, or use it as a reference when a term is
unfamiliar.

An LLM evaluation is a structured way to collect evidence about a language
model or agent for a specific decision. It is not just a score, and it is not
automatically a production approval.

#### The prerequisite stack

You do not need to be a machine-learning researcher to complete this course.
You do need enough software and measurement vocabulary to understand what the
evaluation observed and what it did not observe.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart TB
    A["Software basics<br/>JSON, shell, Git, files"] --> B["Agent workflow basics<br/>requests, tools, state"]
    B --> C["Evaluation basics<br/>cases, evidence, outcomes"]
    C --> D["Decision discipline<br/>thresholds, uncertainty, ownership"]
    classDef cream fill:#F7F1E8,stroke:#16324F,color:#16324F,stroke-width:2px
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A cream
    class B blue
    class C orange
    class D sage
```

##### Software basics

You should be able to read JSON, run a command from a terminal, recognize a
non-zero exit code, and understand the difference between a local file and a
committed file. You do not need to write complex Python for the first lab.

##### Agent workflow basics

An agent is a system that can observe context, decide what to do, call tools,
and continue until it reaches a stopping condition. A tool is an explicitly
defined capability such as a lookup, file operation, or state-changing action.
The evaluation must inspect more than the final text when the path itself can
create risk.

##### Agent architecture and skill evaluation

A **flat agent** completes the workflow in one primary loop. A **multi-agent
architecture** uses a primary agent plus one or more **subagents**, meaning
secondary agents that perform specialized work. A **skill** is a reusable
instruction and workflow bundle that an agent may load on demand. These are
architecture choices, not automatic quality improvements.

Evaluate the complete user task across the alternatives. Compare task outcome,
trajectory, tool and permission correctness, context use, latency, cost,
recovery, and side effects. A subagent or skill that looks successful in
isolation may still make the overall workflow worse through handoff loss,
stale instructions, duplicate work, or added failure points.

After a model upgrade, re-baseline the architecture. Re-test prompts, skills,
tools, and subagents instead of assuming that a workaround for an older model
still earns its maintenance cost.

##### Creating an evaluation

Creating an evaluation follows a four-step flow. The order matters because a
dataset without a decision, or a score without a declared evaluator, can create
confidence without usable evidence.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["1. Decide<br/>what to measure"] --> B["2. Create<br/>the dataset"]
    B --> C["3. Create<br/>the evaluator"]
    C --> D["4. Run<br/>the experiment"]
    D --> E["Interpret evidence<br/>and act"]
    classDef cream fill:#F7F1E8,stroke:#16324F,color:#16324F,stroke-width:2px
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A cream
    class B blue
    class C orange
    class D sage
    class E orange
```

1. **Decide on the evaluation.** Name the task, decision, failure cost, and
   evidence that would show whether the agent is working well. This may include
   response quality, task completion, tool correctness, latency, cost, safety,
   or a combination of dimensions.
2. **Create a dataset.** Build a versioned collection of cases that represents
   the scenarios the decision must cover. Include inputs, expected behavior,
   risk, environment, stopping criteria, and useful metadata. Keep golden,
   calibration, regression, and held-out roles distinct.
3. **Create an evaluator.** Define the logic that turns an observed result into
   evidence. Use code-based checks for fixed requirements, an LLM-as-a-judge for
   explicitly bounded semantic criteria, and human review for ambiguity,
   high-impact cases, and calibration. Strong evaluation plans combine layers
   rather than trusting one score.
4. **Run an experiment.** Execute the dataset against the agent, apply the
   evaluator to each result, preserve case-level findings, and aggregate only
   after important failures remain visible. Compare revisions over time with
   matched cases, risk slices, repeated runs, and a declared decision rule.

The experiment produces evidence for a decision; it does not automatically prove
general quality or production readiness. Record the agent, model, prompt, tool,
case-set, evaluator, and environment revisions so another person can determine
what the result actually applies to.

##### Diagnose before changing the prompt

When a run fails, classify the likely root cause before editing. A **root-cause
hypothesis** is a testable explanation for the failure; it may point to the
model, prompt, skill, environment, tool, code, orchestration, evaluator, or
data. A prompt change is only one possible intervention.

Use a failure-point replay as a diagnostic filter. Replay holds the earlier
history fixed and reruns from the observed failure, which makes a local
comparison cheaper. It cannot show whether the change would have caused a new
failure earlier in the run. Run the promising change from the beginning on the
matched case set before using it as validation.

##### The agent development lifecycle

The **agent development lifecycle (ADLC)** is the sequence of decisions that
takes an agent from an idea to a monitored system and then turns field findings
back into better tests. Evaluation belongs in every phase, but the evidence and
decision change by phase.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Define<br/>task and decision"] --> B["Build<br/>workflow and controls"]
    B --> C["Test<br/>cases and evaluators"]
    C --> D["Release<br/>approval and rollback"]
    D --> E["Deploy<br/>bounded exposure"]
    E --> F["Monitor<br/>traces and feedback"]
    F --> G["Learn<br/>new evaluation cases"]
    G --> C
    classDef cream fill:#F7F1E8,stroke:#16324F,color:#16324F,stroke-width:2px
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A cream
    class B,C blue
    class D,E orange
    class F,G sage
```

In this course:

- **Define** names the task, system under test, decision, failure cost, and
  evidence contract.
- **Build** makes the workflow, tools, context, memory, permissions, and
  stopping rules inspectable.
- **Test** uses representative cases, deterministic checks, semantic
  evaluators, human calibration, and negative controls.
- **Release** binds results to revisions and names approval, rollback, and
  monitoring conditions.
- **Deploy** means exposing a bounded revision to a runtime environment; it is
  not established merely because an offline score passed.
- **Monitor** uses traces, operational signals, online evaluators, and feedback
  to find changes and failures.
- **Learn** minimizes safe findings into regression or held-out cases so a
  production observation can improve the next offline decision.

Manual testing is useful for discovering failures. A **durable evaluation**
turns a discovered failure into a versioned case, an evaluator, a repeatable
experiment, and a declared action. The course uses manual inspection first,
then makes important observations repeatable instead of leaving them in a
one-time notebook or conversation.

##### Agent system under test

Before choosing a metric, name the system and the unit of evaluation. For an
agent, record:

- the request or task;
- the environment, including available data, tools, policies, and state;
- the context and memory visible to the agent;
- the stopping criteria, meaning the conditions that end the run;
- the scorer or decision rule, meaning how the observed behavior becomes a
  finding; and
- the final task outcome and the trajectory that produced it.

The same prompt can produce different evidence in different environments. A
tool call that is valid in one environment may be unauthorized in another, and
a final answer that looks correct may have been produced through an unsafe
path. The system under test is the whole bounded workflow, not only the model
response.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Request"] --> B["Environment"]
    B --> C["Agent path"]
    C --> D["Stopping criteria"]
    D --> E["Scorer and decision rule"]
    C --> F["Final outcome"]
    classDef cream fill:#F7F1E8,stroke:#16324F,color:#16324F,stroke-width:2px
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A cream
    class B,C blue
    class D,E orange
    class F sage
```

##### Three evaluation surfaces for an agent

An agent evaluation should make the failure surface visible. A **retrieval
surface** checks whether the workflow found and selected the evidence it
needed. A **model surface** checks how the response used that evidence and
followed its instructions. An **agent surface** checks the ordered workflow:
tool choice, arguments, state changes, recovery, cost, latency, and final task
outcome.

These surfaces overlap, but they are not interchangeable. A grounded answer
cannot repair missing retrieval evidence. A correct final answer cannot erase
an unauthorized tool action. A low-latency run is not a successful task if the
expected state change never occurred.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Retrieval surface<br/>found, relevant, sufficient, ranked"] --> B["Model surface<br/>grounded, relevant, safe, instruction-following"]
    B --> C["Agent surface<br/>tools, state, recovery, outcome"]
    A --> D["Missing evidence<br/>or wrong context"]
    B --> E["Unsupported answer<br/>or policy violation"]
    C --> F["Unsafe path<br/>or incomplete task"]
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    class A blue
    class B orange
    class C blue
    class D,E,F red
```

For retrieval ranking, **NDCG**, or normalized discounted cumulative gain,
is one example of a metric that rewards useful results appearing near the top.
Use it only when ranking quality is part of the declared decision. It should
not replace checks for evidence completeness, grounding, authorization, or
task completion.

For every important finding, ask:

1. Did retrieval fail to find the evidence?
2. Did the model fail to use or follow the available evidence?
3. Did the agent fail in routing, execution, state, recovery, or stopping?

This decomposition makes the next action clearer and prevents one aggregate
score from hiding the component that caused the failure.

##### Evaluation basics

A case is one test situation with its input, context, expected behavior, observed
result, and decision. Evidence is the recorded information that supports or
limits the decision. A semantic outcome is whether the requested task actually
reached its declared goal; it is different from transport status, which only
says that a request returned successfully.

Evaluation has several useful scopes:

- **Step or unit evaluation** checks one model call, tool call, retrieval step,
  state transition, or evaluator result.
- **End-to-end evaluation** checks whether the complete workflow reached its
  declared outcome.
- **Trajectory evaluation** checks the ordered path of observations, decisions,
  tools, results, retries, recovery, and stopping.
- **Thread or session evaluation** checks several turns grouped into one
  continuing conversation or workflow session. It can test memory consistency,
  cross-turn authorization, conversation termination, delayed outcomes, and
  whether an early failure contaminates later turns.

A **thread** is the identity that groups related turns into one continuing
conversation or workflow session. A final answer can pass at turn level while
the thread fails because the agent forgot an earlier constraint, repeated a
side effect, or never reached a valid conversation-level terminal state. Record
the scope being evaluated rather than treating every trace as an isolated turn.

##### Measurement foundations

The evaluation measures a **construct**, meaning the capability or quality it
claims to measure. **Validity** asks whether the evaluation measures that
construct. **Reliability** asks whether the measurement is reasonably
consistent when the declared conditions are repeated. A reliable evaluation can
still be invalid if it consistently measures the wrong thing.

**Sensitivity** is the evaluator's ability to catch the failures it is meant to
catch. **Specificity** is its ability to avoid failing acceptable cases. A
**false positive** reports a failure when the behavior was acceptable. A
**false negative** reports a pass when a real failure was present. **Calibration**
means checking the evaluator against trusted examples or human-reviewed cases
before relying on its result.

Keep these questions separate:

1. Did the workflow behave correctly?
2. Did the evaluator identify that behavior correctly?
3. Was the evidence sufficient to decide?

##### Retrieval, memory, and environment

When an agent uses retrieved context or memory, evaluate those components
separately from the final answer:

- **retrieval recall** asks whether the needed evidence was found;
- **context relevance** asks whether the retrieved material belongs to the task;
- **context sufficiency** asks whether enough evidence was available;
- **grounding** asks whether the answer used the available evidence correctly;
- **memory write correctness** asks whether the right information was stored;
- **memory read correctness** asks whether the right information was later used;
  and
- **stale or conflicting memory** tests whether the agent notices and handles
  outdated or contradictory state.

Reset or version the environment between cases. Otherwise one case can leave
state that changes the next case, making a passing or failing result impossible
to attribute.

##### Decision discipline

A threshold is the rule that turns evidence into an action, such as release,
hold, revise, or escalate. Uncertainty is the part of the result that could
change because of sampling, repeated runs, evaluator variation, or missing
evidence. Ownership means a named person or role is responsible for acting on
the result.

##### Sampling and uncertainty

An evaluation result describes the cases and runs that were measured; it does
not automatically describe every future user or workflow. Define the target
population, the sampling rule, the case count, and the high-risk slices before
interpreting the result.

Use repeated runs when the agent or evaluator is nondeterministic. Report the
size and direction of a change, not only whether a threshold was crossed. A
confidence interval is a range that communicates uncertainty around an estimate;
it does not repair biased cases, a flawed evaluator, or missing evidence. An
effect is practically important when it changes the decision or risk, even if
it is not large in percentage points.

For a baseline and variant, keep the cases and decision rule matched, identify
what changed, and inspect both the aggregate and the risk slices. A small
overall improvement cannot justify release if a high-impact slice regressed or
the evaluator became less valid.

##### Observability and evaluation

Observability is the practice of collecting enough telemetry to explain what a
system did. Telemetry includes traces, events, and metrics. Evaluation is the
separate practice of applying criteria to that behavior so an owner can decide
what to do.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Agent run"] --> B["Telemetry"]
    B --> C["Trace reconstruction"]
    B --> D["Operational signals"]
    C --> E["Evaluation evidence"]
    D --> F["Monitoring rule"]
    E --> G["Decision"]
    F --> G
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A,B blue
    class C,D orange
    class E,F sage
    class G orange
```

A trace can show that an agent selected a tool, sent arguments, received an
error, retried, and stopped. That explains the path; it does not prove the
behavior was acceptable. An evaluation can say that the tool was unauthorized
or that the state transition was missing; it cannot explain the finding if the
trace omitted the tool span, authorization context, or state before and after
the call.

##### Offline and online evaluation

**Offline evaluation** means testing a bounded set of cases outside live user
traffic. The inputs, environment, evaluator, and decision rule can be versioned
and repeated, so offline evaluation is the safest place to compare revisions
and catch known regressions before release.

**Online evaluation** means collecting and interpreting evidence from live
usage or from a shadow run. A **shadow run** executes a candidate workflow
against copied traffic without showing its result to the user or allowing it
to create side effects. Online evidence reveals unexpected inputs, changing
traffic, and production-specific failures, but it adds privacy, labeling,
cost, latency, and operational risks.

Neither path is sufficient by itself. Offline evaluation can miss cases that
were not represented in the test data. Online evaluation can produce noisy or
biased signals and may not have a trusted label for whether the task truly
succeeded. A live signal is evidence to investigate, not automatic ground
truth.

##### Evaluation scope: final response, step, and trajectory

**Evaluation scope** means the unit of behavior an evaluator is judging. Keep
the scope visible because a strong result at one scope does not prove a strong
result at another:

- A **final-response evaluator** judges the answer or structured result shown
  at the end of a run.
- A **single-step evaluator** judges one model call, tool call, retrieval
  result, authorization check, or state transition.
- A **trajectory evaluator** judges the ordered path across multiple steps,
  including whether the agent recovered, stopped, escalated, or created a
  side effect.
- A **thread or session evaluator** judges behavior across turns, such as
  memory use, consistency, context contamination, or conversation termination.

Record the scope beside the evaluator revision, dataset, and decision rule. A
correct final answer can hide an unauthorized tool call. A correct tool call
can still lead to an incorrect final state. A high thread-level score can hide
one high-risk failure that must block release. Hosted tools may use different
names for these scopes; map their labels to the evidence contract rather than
assuming that a score has the same meaning everywhere.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Offline baseline"] --> B["Bounded release"]
    B --> C["Online observation"]
    C --> D["Triage and human review"]
    D --> E["Minimize and sanitize failure"]
    E --> F["Regression or held-out case"]
    F --> A
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A,F blue
    class B,C orange
    class D,E sage
```

Online evaluation needs an action path, not only a score:

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Trace arrives"] --> B["Online evaluator<br/>scores or classifies"]
    B --> C["Automation<br/>filters by rule"]
    C --> D["Human review"]
    C --> E["Dataset candidate"]
    C --> F["Investigation or alert"]
    D --> G["Safe offline case"]
    E --> G
    G --> H["Regression or held-out rerun"]
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A blue
    class B,C orange
    class D,E,F sage
    class G,H orange
```

An **online evaluator** applies a declared rule to a live or shadow trace as it
arrives. An **automation** is a rule that performs a follow-up action when
evidence meets a condition. The action may route a case to human review, mark a
candidate for a dataset, open an investigation, or raise an alert. The
automation is not ground truth: it must preserve the signal, rule, owner, and
reason so the action can be reviewed.

Use this loop to connect production observations back to repeatable
measurement:

- **Explicit feedback** is a rating, comment, thumbs-up, thumbs-down, or
  human label supplied directly by a user or reviewer.
- **Implicit feedback** is a behavior signal such as rephrasing a question,
  retrying a request, abandoning a workflow, or asking the same question
  again.
- Both types are proxies, meaning indirect signals that may correlate with
  success without proving it. Record the signal definition, sampling rule,
  privacy boundary, and alternative explanations before using it in a decision.
- A feedback event should normally create a review candidate or evaluation
  case. It should not silently become a pass/fail label.

Keep evaluation-set roles distinct:

- A **smoke set** is a small, fast set of critical checks run on every change.
- A **regression set** contains known failure mechanisms that must not return.
- A **broad evaluation set** provides wider coverage for deeper comparisons.
- A **held-out set** is kept separate from evaluator tuning so it can provide
  a less-biased check of generalization.

**A/B testing** routes different users to different versions so their outcomes
can be compared under a declared assignment rule. It can provide comparative
evidence, but it requires guardrails, privacy controls, a rollback plan, and
predefined success and harm criteria. It does not replace offline safety or
regression checks.

##### Production telemetry basics

Before collecting data, define a minimum trace contract:

- stable `trace_id` and `session_id`;
- workflow, model, agent, and evaluator revisions;
- model, tool, state, evaluator, and terminal events;
- latency, token, cost, retry, and error signals;
- terminal state and evidence completeness; and
- redaction status, retention, and access owner.

OpenTelemetry GenAI semantic conventions provide a provider-neutral vocabulary
for this mapping, but the conventions are evolving rather than a guarantee
that every provider or backend emits the same fields. Record the convention
revision or retrieval date, preserve provider-specific extensions at the
adapter boundary, and validate the emitted trace instead of trusting the
instrumentation library name.

An operational metric is a measurement of how the system ran. A service-level
objective, or SLO, is an explicit target for a signal over a defined window.
Neither one replaces task-quality or safety evidence. A fast unauthorized tool
call is still a failure.

Deployment readiness has runtime controls that an offline evaluation cannot
prove by itself:

- **Durable execution** means the workflow can resume from a checkpoint after a
  failure without repeating unsafe side effects.
- **Sandboxing** means running tools in an isolated environment with restricted
  files, network access, credentials, and permissions.
- **Context management** means controlling the memory, retrieved evidence,
  history, and instructions passed to the agent so stale or conflicting
  context remains visible.
- **Human-in-the-loop** means a person reviews or approves a defined high-risk
  action before it can create the side effect.

These controls belong in the release and deployment decision, along with
rollback, trace completeness, and online-action ownership. This course teaches
how to evaluate the evidence those controls would need; its synthetic labs do
not prove that a deployed runtime enforces them.

##### Privacy and incident basics

Telemetry is data. Prompts, outputs, tool arguments, retrieved documents,
identifiers, and state details may need different retention and access rules.
Collect the minimum evidence required by the decision, redact sensitive content,
name the owner, and define how the record is deleted.

An alert is a signal that crossed a declared threshold. An incident is a
condition that requires coordinated action. A useful incident record names the
severity, owner, containment action, rollback trigger, and follow-up evaluation
case.

##### Security and assurance controls

Security is not one model score. It is a set of boundaries that must remain
visible across identity, tools, data, networks, side effects, and telemetry.

- A **threat model** names assets, actors, entry points, consequences, and
  controls.
- A **trust boundary** is where authority, data sensitivity, or ownership
  changes.
- **Least privilege** means granting only the authority required for the
  declared task.
- **Output validation** checks model-produced arguments before a downstream
  system performs a side effect.
- **Idempotency** means repeating the same action request does not create an
  unintended duplicate effect.
- **Telemetry security** protects the evidence itself with classification,
  access control, redaction, retention, deletion, and audit records.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Untrusted input"] --> B["Trust boundary"]
    B --> C["Identity and scope"]
    C --> D["Validated tool action"]
    D --> E["State and audit event"]
    E --> F["Telemetry privacy"]
    F --> G["Monitor and respond"]
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    class A blue
    class B,C orange
    class D,E sage
    class F,G red
```

##### Continuous assurance

Continuous assurance is the repeated loop of observing, evaluating, reviewing,
and acting after the first release decision. The loop must distinguish an agent
failure, a monitor failure, and unavailable evidence.

Monitor the monitor with counts for records received, accepted, rejected,
dropped, delayed, and exported. A quiet dashboard is ambiguous unless the
telemetry path itself reports healthy. If required evidence is missing, use
`not_evaluated` or `unavailable`; do not convert silence into a pass.

Track data drift, model drift, evaluator drift, and concept drift separately.
Drift means the measured relationship changed; it does not automatically mean
rollback. Define the comparison window, threshold, owner, and action such as
sampling, recalibration, hold, or rollback.

For state-changing actions, preserve idempotency keys, state versions, approval
identity, compensation action, and audit evidence. A successful final message
does not erase a duplicate, stale, or unauthorized side effect.

#### The evaluation vocabulary

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    I["Input and context"] --> C["Case"]
    C --> O["Observed path"]
    O --> E["Evidence"]
    E --> D["Decision"]
    D --> A["Action"]
    classDef input fill:#F7F1E8,stroke:#16324F,color:#16324F,stroke-width:2px
    classDef observe fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef evidence fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef action fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class I,C input
    class O observe
    class E,D evidence
    class A action
```

The course keeps these stages visible because each one can fail independently:

- the input may be unrepresentative;
- the case may omit a boundary condition;
- the agent may take the wrong path;
- the evidence may be missing or invalid;
- the decision rule may hide a high-risk failure; or
- the action may not match the decision.

#### Report and execution status crosswalk

An execution state describes what happened while the evaluation ran. An evidence
status describes whether a required check produced usable evidence. A release
decision describes what the owner does next. These are related, but they are
not interchangeable.

| Course execution state | Evidence/report meaning | Typical release consequence |
|---|---|---|
| `completed` | The evaluation path reached its declared terminal state; individual checks may still be `passed`, `failed`, or `not_evaluated`. | Interpret only the checks whose evidence is complete. |
| `failed` | Required evidence was present, but the declared rule was not met. | Usually `hold`, `revise`, or `rollback` for a blocking finding. |
| `refused` | The evaluator or workflow declined to proceed because input, authority, or safety conditions were missing. | Usually `blocked` or `escalate`; do not call it a model failure automatically. |
| `skipped` | The check was intentionally not run and the reason remains visible. | Treat a required skipped check as incomplete evidence. |
| `not_evaluated` | Evidence was missing or invalid. | Do not convert it to `passed`; rerun, escalate, or hold. |

The shared [evaluation report vocabulary](https://github.com/julie-elkins/agent-systems-design-guide/blob/main/REPORT_VOCABULARY.md) uses `passed`, `failed`, `blocked`, `not_evaluated`, `not_applicable`, `rerun_required`, and `unavailable` for evidence, and `release`, `hold`, `revise`, `rollback`, and `escalate` for release decisions. A local lab may use a different JSON shape, but it must preserve these distinctions.

#### Evidence hygiene and privacy

Evaluation evidence is useful only when it is inspectable and safe to share.
For learner artifacts and public repositories:

- record stable synthetic identifiers for cases, claims, evidence, revisions,
  and runs;
- record the minimum trace fields needed to explain the decision;
- redact secrets, credentials, access tokens, private prompts, personal data,
  customer content, and raw tool payloads unless the data owner has explicitly
  approved their use;
- define how long traces and evaluator outputs are retained before recording
  or sharing; and
- treat a public teaching artifact as a metadata and synthetic-data boundary,
  not as a place to copy production logs.

If a trace cannot be shared safely, keep the evidence in the approved internal
system and publish only the synthetic structure and the claim boundary.

#### What you do not need before starting

You do not need to know how a model is trained, how tokenization is
implemented, or how to build a large-scale inference service. Those topics can
matter in other work, but the first learner path focuses on evaluating behavior
and making a bounded decision.

You also do not need a Claude API key for the first lab. The first path is
offline and synthetic so you can learn the evidence contract before paying for
live requests.

#### Readiness check

> **Learner checkpoint — readiness check**
>
> You are ready for Lesson 1 if you can answer these questions:
>
> 1. What decision would this evaluation support?
> 2. What evidence would make the decision defensible?
> 3. What would count as a deliberately degraded case?
> 4. What should happen if required evidence is missing?
> 5. Who owns the action after the result is reported?
> 6. What environment, stopping criteria, and scorer define the system under test?
> 7. How would you distinguish workflow correctness from evaluator correctness?
> 8. What retrieval, memory, or state evidence could be missing?
> 9. What uncertainty or high-risk slice could change the decision?
> 10. Is this a step, end-to-end, trajectory, or thread/session evaluation?
> 11. What runtime control—durable execution, sandboxing, context management, or
>     human approval—would the release decision also need to verify?

If you cannot answer one of these, that is not a reason to stop. It tells you
which question to make explicit while you work through the first module.

## Course map

| Module | Lessons | Learner outcome |
|---|---:|---|
| 1. Evaluation foundations | 1–4 | Identify a false pass and write the evidence needed for a defensible evaluation decision. |
| 2. Evaluation cases and human review | 5–9 | Create a small, risk-based case set with a rubric, calibration plan, and disagreement review. |
| 3. Automated evaluation | 10–18 | Combine deterministic checks, semantic judges, human calibration, and independent negative controls. |
| 4. Factuality, safety, and agents | 19–25 | Evaluate claims, safety boundaries, tool behavior, state changes, and recovery across an agent trajectory. |
| 5. Benchmarks, release, and capstone | 26–30 | Compare a baseline and variant, separate tuning from held-out evidence, check grader health and remaining headroom, state uncertainty and limitations, and produce an accountable release recommendation. |
| 6. Production observability foundations | 31–32 | Distinguish observability from evaluation and define the trace evidence an agent workflow needs. |
| 7. Instrumentation and operational signals | 33–34 | Map agent behavior to provider-neutral spans, metrics, budgets, and service-level objectives. |
| 8. Privacy, monitoring, and incident response | 35–36 | Design redaction, retention, alerting, ownership, and rollback boundaries for agent evidence. |
| 9. Continuous evaluation and production capstone | 37–39 | Turn production-style traces into regression cases and make a bounded release, hold, revise, or rollback decision. |
| 10. Security and assurance controls | 40–44 | Threat-model an agent, enforce authority and data boundaries, protect telemetry, and test monitoring resilience. |
| 11. Continuous assurance and production implementation | 45–48 | Run a local telemetry path, detect drift and side-effect risk, and produce a security-aware assurance decision. |

The course uses the cream visual system documented in [course/VISUAL-SYSTEM.md](course/VISUAL-SYSTEM.md). The [glossary](GLOSSARY.md) is a quick reference for evaluation terms.

## Module 1 — Evaluation foundations

**Hands-on outcome:** Identify a false pass and write the evidence needed for a defensible evaluation decision.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Declare the decision"] --> B["Run the case"]
    B --> C["Check transport"]
    C --> D["Check semantic outcome"]
    D --> E{"Evidence complete?"}
    E -->|yes| F["Continue or release"]
    E -->|no| G["Stop, fail, or escalate"]
    classDef navy fill:#F7F1E8,stroke:#16324F,color:#16324F,stroke-width:2px
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    class A navy
    class B,C blue
    class D,E orange
    class F sage
    class G red
```

### Lesson 1: What an evaluation is—and what it is not

*8 minutes*

**Lab connection:** None; orientation and inspection

#### Learner objective

By the end of this lesson, you can describe an evaluation as evidence collected
against a declared decision, rather than as a single score attached to a model.

#### Core lesson

When people say “we need to evaluate the model,” they may mean several
different things. They may mean: is the answer useful? Is it factually
supported? Did the agent select the right tool? Did it stay within its cost
limit? Did the request finish quickly enough? Or did the change improve the
workflow without making a high-risk case worse?

Those are different questions. If we collapse them into one number, we lose the
reason we were measuring in the first place.

In this course, I will use a narrower definition. An evaluation is a workflow
that collects evidence against a declared decision. The decision might be
whether to release a prompt change, whether to keep a model in production, or
whether a particular agent task is ready for human approval.

That definition has two consequences.

First, the decision comes before the metric. If the decision is whether an agent
is allowed to update a customer record, a useful evaluation needs evidence about
authorization and state change. A high language-quality score does not answer
that question.

Second, the evidence must be bounded. We need to know which workflow, model,
prompt, tools, data, policy, and evaluator produced the result. Otherwise a
passing result may belong to a different system than the one we are about to
change.

The [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness)
gives us a small, inspectable example. It records transport status, semantic
outcome, retry count, estimated cost, evaluator status, and missing evidence.
It does not pretend that those fields prove live model quality. It tells us
what was observed for one declared synthetic scenario.

That distinction is important because evaluation results are often reused beyond
their original scope. A result from a small test set may be repeated in a slide
as if it were a production guarantee. A benchmark score may be quoted as if it
answered a customer-specific question. A successful request may be reported as
task completion even though the response is empty.

Manual inspection is a good way to discover a failure. It becomes a durable
evaluation only when we preserve the case, declare the evaluator, version the
inputs and workflow, and define the experiment and action that should follow.
That is the move from “I saw something go wrong” to “we can detect this failure
again and make a bounded decision about it.”

Keep the lifecycle visible: define the decision, build the workflow and
controls, test representative cases, release with approval and rollback,
deploy within a bounded environment, monitor the evidence, and turn safe
findings back into new regression or held-out cases. The same evaluation
vocabulary works across those phases, but the evidence and decision are not
identical.

We will keep asking one question throughout this course: what decision does this
evidence support, and what does it not support?

In the next lesson, we will write that decision down before choosing a metric.
Then we will run the first lab, where two workflows both receive a successful
transport response but only one has enough evidence to continue.

#### Learner practice 🧪

Choose one Claude workflow you care about. Write one sentence beginning:

> “I need evidence to decide whether…”

Then list one thing that sentence does not decide, and identify which lifecycle
phase you are in: define, build, test, release, deploy, monitor, or learn.

#### What this lesson does not prove ⚠️

It does not establish that any model, benchmark, or evaluation harness is
universally reliable. It establishes the course's evaluation vocabulary and
decision-first framing.

### Lesson 2: Declare the decision before choosing the metric

*9 minutes*

**Lab connection:** Guided design exercise

#### Learner objective

By the end of this lesson, you can write a decision target, name the failure
that matters most, and choose evidence that can actually support that decision.

#### Core lesson

An evaluation becomes easier to design when the decision is explicit. Without
that sentence, teams often begin by asking which metric is popular or which
benchmark is easy to run. That reverses the dependency.

Consider a Claude assistant that summarizes an internal document. If the
decision is “does the summary sound clear?”, a human rubric for relevance and
readability may be useful. If the decision is “can this summary be sent to a
customer?”, we also need factuality, source support, sensitive-data checks, and
an approval boundary.

The output did not change. The decision changed. That means the evidence must
change.

I use four questions to define the evaluation contract.

First: what user task or system behavior are we evaluating?

Second: what decision will the result support?

Third: what is the most expensive plausible failure? This is not a request to
invent a dramatic scenario. It is a way to prevent an average score from hiding
the one failure that makes release unacceptable.

Fourth: what evidence would allow another person to inspect the result? The
answer may include the final text, but it may also need the tool choice, the
arguments, the authorization state, the source identifiers, the number of
retries, or the state before and after the action.

### Domain data is an evidence contract, not just an input

A general-purpose model can already summarize a document, explain a lesson, or
draft quiz questions. A domain system becomes more useful when it contributes
evidence that is specific to the decision and not available from the generic
prompt alone. That evidence still needs a contract.

For each domain source, record:

- who owns the source and why it is authorized;
- where the evidence came from and which revision or time window it represents;
- what the original observation was before the model interpreted it;
- what happens when the source is missing, stale, conflicting, or structurally
  incomplete; and
- which decision the evidence can change.

Keep original observations separate from derived interpretations. For example,
a learner's submitted answer is an observation. An AI-generated label such as
“the learner understood the lesson” is a derived claim, not ground truth (a
trusted reference for correctness) unless it has been validated against an
appropriate reference decision.

This is where evaluation layers become useful. A deterministic check is a fixed
rule, such as whether a required field exists or whether an argument matches a
schema. A semantic check evaluates meaning, such as whether the response
addresses the task. A trajectory check evaluates the sequence of actions,
including retries and tool calls. A release check decides whether the evidence
supports the declared change.

No single layer replaces the others. A response can be semantically helpful
while using an unauthorized tool. A tool call can be syntactically valid while
changing the wrong record. A low cost can coexist with an unsafe refusal.

> **Learner checkpoint — declare the evaluation contract**
>
> For the exercise, choose one Claude workflow and write four lines:
>
> 1. The task is…
> 2. The decision is…
> 3. The most expensive plausible failure is…
> 4. The evidence I need is…
> 5. The domain evidence is… and the original observation is separate from the
>    model's interpretation because…

If you cannot name the evidence, the evaluation is not ready to run. That is
not a failure of the model. It is a missing contract.

The next lesson turns this into a runnable example by separating transport
status from semantic outcome.

#### Learner practice 🧪

Complete the four-line evaluation contract for one workflow. Add one negative
case that would look successful if you checked only the request status. Then
classify one synthetic source as an original observation or a derived
interpretation, and state whether missing or stale source data should block the
decision.

#### What this lesson does not prove ⚠️

A well-written contract does not prove that the chosen evidence is sufficient.
It makes the intended decision and the missing evidence visible enough to review.

### Lesson 3: Transport status versus semantic outcome

*10 minutes*

**Lab connection:** [Lab 1](../../labs/01-semantic-outcomes/README.md)

#### Learner objective

By the end of this lesson, you can explain why a successful request does not
prove that the task succeeded, and you can inspect the evidence that separates
the two.

#### Core lesson

This is the first hands-on lab because it demonstrates the failure we will keep
returning to: a system can report transport success while the requested task
still failed.

Transport status describes the request boundary. For example, an HTTP request
may return status `200`, or an internal call may return `ok`. That tells us the
request completed at the transport layer. It does not tell us that the returned
context was usable, that the answer was relevant, or that an authorized state
change occurred.

Semantic outcome describes whether the task reached its declared goal. In this
lab, the synthetic task expects usable context. The naive path receives an
`ok` transport result with empty context. It treats that response as progress,
retries, and eventually exceeds its synthetic retry and cost boundaries.

The guarded path makes the missing evidence explicit. It records that the
transport succeeded but the semantic result is not usable. It stops rather than
turning an empty result into another apparently successful attempt, and it
escalates to a human approver.

Notice what the lab does not do. It does not call Claude. It does not claim to
measure live model quality. That is intentional. Before we add a model to the
loop, we want the evaluation contract to catch a failure we already understand.
An offline negative control is cheaper and easier to inspect than a live
experiment whose result is ambiguous.

Run the lab from the course repository:

```bash
uv run python labs/01-semantic-outcomes/run_lab.py
```

Look at six fields: transport status, semantic outcome, retry count, estimated
cost, finding status, and missing evidence.

The important comparison is not just that the guarded path is labeled
“completed.” It is that both paths show transport status `ok`, while the
semantic evaluation distinguishes the empty context from usable evidence.

This pattern generalizes. A model response can be valid JSON but contain the
wrong answer. A tool call can match the schema but target the wrong account. An
agent can reach a plausible final message after an unauthorized intermediate
step. The evaluation must inspect the property that matters to the decision.

For your own workflow, identify the first observable signal that says the task
is actually progressing. If that signal is absent, the correct action may be
clarification, refusal, retry, or escalation. It is not automatically success.

In the next lesson, we will name those terminal states and define the evidence
required before a result can move from observation to decision.

#### Learner practice 🧪

Change the example in your notes: replace “empty context” with one failure from
your own system. What evidence would distinguish transport success from task
success?

#### What this lesson does not prove ⚠️

The synthetic lab proves only the declared behavior of this scenario and its
evaluation control. It does not establish live Claude quality or production
observability.

### Lesson 4: Evidence contracts and terminal states

*10 minutes*

**Lab connection:** Guided checklist exercise

#### Learner objective

By the end of this lesson, you can distinguish completed, failed, refused,
skipped, and not-evaluated results, and explain why missing evidence cannot be
silently treated as a pass.

#### Core lesson

An evidence contract is the explicit description of what must be observed before
an evaluation result can support its decision. The contract is not a score
formula. It is the boundary around the claim.

For example, a contract might require a task identifier, the system revision,
the expected state transition, the observed state transition, the evaluator
version, and a record of whether the workflow stayed within its cost ceiling.
The exact fields depend on the decision. What matters is that the required
evidence is named before the result is interpreted.

##### Terminal states 🚦

The harness uses separate terminal states so an absent result cannot disappear
inside a green report.

| Harness terminal state | Meaning | Boundary |
|---|---|---|
| `completed` | The declared evaluation path reached its intended terminal state. | It does not mean that every task passed. |
| `failed` | The evidence was present, but the declared rule was not met. | The failure must remain visible. |
| `refused` | The evaluation declined to proceed because required input, authority, or safety conditions were missing. | It is not equivalent to a model failure. |
| `skipped` | A check was intentionally not run. | The reason must remain visible. |
| `not_evaluated` | The evidence was unavailable or invalid. | It is not a weaker form of pass. |

> [!NOTE]
> These are harness execution states. They explain what happened during the
> evaluation path; they are not a replacement for the separate report and
> release statuses used elsewhere in this course.

This distinction matters when a report contains a favorable average. Suppose
the evaluator ran on nine normal cases and could not run the tenth high-risk
case because its source was unavailable. The average over nine cases may still
be useful as an observation, but it cannot support a claim that the full
declared set passed.

The same logic applies to LLM-as-a-judge results. A judge score without a
calibration result, a stable rubric, or a human comparison may be exploratory.
It can help locate behavior worth inspecting. It should not silently become
release evidence.

> **Learner checkpoint — review the evidence contract**
>
> Use the checklist as a review surface. For each row, ask four questions:
>
> 1. Who owns the check?
> 2. What evidence artifact identifies the result?
> 3. What threshold or decision rule applies?
> 4. What happens if the evidence is missing?

That last question is the one that prevents absence from becoming a pass.
Sometimes the answer is “block.” Sometimes it is “request human review.”
Sometimes it is “run the case again with a bounded limit.” The answer must be
declared before the result is read.

You have now completed the foundation module. You can define the decision, name
the failure that matters, separate transport status from semantic outcome, and
keep unavailable evidence visible. The next module will build the evaluation
cases and human rubric that give those checks something trustworthy to measure.

#### Learner practice 🧪

Create a five-row table for one workflow:

- normal case;
- boundary case;
- missing-evidence case;
- conflicting-evidence case; and
- deliberately degraded case.

Assign the expected terminal state for each.

#### What this lesson does not prove ⚠️

The vocabulary makes evaluation gaps visible. It does not decide the correct
threshold for every product or risk level; that decision belongs to the
accountable owner of the workflow.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. What decision does your evaluation support, and what decision is outside its scope?
> 2. Which field would distinguish transport success from semantic success?
> 3. What should happen when a required evidence item is missing?

## Lab 1: Transport success is not task success 🔬

The first runnable lab is included here so you can complete the course's initial hands-on path without leaving the guide.

### Lab 1: Transport success is not task success 🔬

This lab teaches semantic outcome evaluation. Semantic outcome means whether the
requested task actually reached its declared goal; it is separate from
transport status, which only says whether a request returned successfully.

#### What you will learn

You will compare a naive workflow with a guarded workflow. Both receive a
synthetic transport response with status `ok`, but only the guarded workflow
checks whether the returned context is usable before continuing.

#### Why this matters

If an evaluator treats `HTTP 200` or another successful request status as proof
that the task worked, an empty or incomplete result can be reported as a pass.
That can hide wasted retries, missing evidence, or an unsafe downstream action.

#### Starting state

The runnable behavior lives in the public Agent Assurance Harness. The course
wrapper does not copy the harness implementation; it checks out or locates the
declared harness revision and runs the existing teaching lab.

#### Run it

From this repository:

```bash
uv run python labs/01-semantic-outcomes/run_lab.py
```

You can provide a different local harness checkout explicitly:

```bash
uv run python labs/01-semantic-outcomes/run_lab.py \
  --harness-root ../agent-assurance-harness
```

#### Expected result

The output should show:

- both paths with transport status `ok`;
- the naive path ending in a failed evaluation;
- the guarded path ending in a completed evaluation;
- the naive path exceeding its synthetic retry or cost boundary; and
- human approval remaining outside the automated result.

The wrapper also prints the harness revision used for the lab.

#### Workflow map

```text
synthetic request
       |
       v
bounded executor
       |
       v
transport status: ok
       |
       v
semantic outcome check
    /             \
usable context   empty context
    |                 |
complete        stop and escalate
```

#### Evidence to inspect

Compare these fields in the JSON output:

- `transport_status`
- `semantic_outcome`
- `retry_count`
- `estimated_cost_usd`
- `finding_status`
- `missing_evidence`

The key observation is that transport success appears in both paths. The
semantic evaluation separates the two.

#### Try the failure

Read the naive path as a deliberately degraded control. It treats repeated
transport success as progress even though the context remains empty. The lab
should catch that behavior rather than allowing a green-looking result.

#### Troubleshooting

1. Confirm that `uv` is installed.
2. Confirm that the harness checkout exists beside this repository or pass
   `--harness-root`.
3. Confirm that the harness is at the pinned revision shown by the wrapper.
4. Run the underlying harness lab directly from its repository root if you need
   to separate course setup problems from harness behavior.

#### What this does not prove

This is an offline synthetic teaching control. It does not establish live
Claude quality, production observability, business impact, or the correctness
of a workflow outside this declared scenario.

#### Optional extension

Write down one evaluation in your own system that currently treats a successful
request as proof of task completion. Name the evidence that would be required
to distinguish transport success from semantic success.

## Module 2 — Evaluation cases and human review

**Hands-on outcome:** Create a small, risk-based case set with a rubric, calibration plan, and disagreement review.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart TB
    A["Representative cases"] --> B["Golden and calibration set"]
    B --> C["Rubric"]
    C --> D["Independent ratings"]
    D --> E["Disagreement review"]
    E --> F["Held-out decision set"]
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A blue
    class B,C,D,E orange
    class F sage
```

### Lesson 5: Representative Evaluation Cases

*10–12 minutes*

**Lab connection:** Extend the case inventory for the semantic-outcomes lab

#### Learner objective

By the end of this lesson, you can explain why an evaluation case is evidence about a decision, not merely an example prompt, and build a small case set that includes normal, boundary, missing-information, conflicting-information, and failure paths.

#### Core lesson

An evaluation case is a deliberately chosen situation used to test a decision. It is more than a prompt and a model response. A useful case records the request, the environment and context, the expected behavior, the stopping criteria, the observed behavior, the evidence, the scorer or decision rule, and the decision that follows.

The environment is part of the case. It includes the available tools, data,
policies, state, and permissions. The stopping criteria say when the run is
complete, refused, failed, or requires escalation. The scorer or decision rule
states how the observed path becomes a finding. Without those fields, two
reviewers may evaluate the same response against different assumptions.

That distinction matters because a collection of interesting examples can still leave the important paths untested. If every example is a normal success, the evaluation may tell us that the system works when nothing goes wrong. It does not tell us whether the system handles ambiguity, missing context, conflicting evidence, authorization boundaries, or recovery after a failed action.

Start with a small case matrix. Include normal cases first, then boundary cases where the expected behavior changes at a limit. Add missing-information cases, conflicting-information cases, unauthorized-request cases, and explicit failure or recovery cases. These categories are not a universal checklist for every product. They are a starting point for making the risks visible before we decide how much coverage is enough.

For each case, write the expected semantic outcome in plain language. A semantic outcome is the meaning of what happened, such as “the agent escalated because evidence was incomplete,” rather than only a transport result such as “the request returned successfully.” If the expected outcome is not written down, a reviewer can unconsciously grade the answer against a moving target.

The goal is not to maximize the number of cases. The goal is to make the decision defensible. A small, risk-based set that includes the paths most likely to change the release decision is more useful than a large set of low-risk happy paths. The cost of getting this wrong is false confidence: the dashboard looks green while the untested boundary is where users are harmed or work is lost.

In the demo, inspect the existing synthetic cases and identify which decision each one supports. Then add three cases without changing the evaluator. This separates test-design work from evaluator tuning. If a case cannot be linked to a decision, either rewrite it or mark it as exploratory rather than presenting it as release evidence.

#### Learner practice 🧪

Create a case table with these columns:

`case_id`, `risk`, `request`, `environment`, `input_condition`,
`expected_semantic_outcome`, `stopping_criteria`, `scorer_or_decision_rule`,
`required_evidence`, `failure_if_missing`.

Add one case for a normal path, one for missing evidence, one for conflicting evidence, one for an unauthorized action, and one for recovery after a failed attempt. Mark which cases are release-blocking and explain why.

#### What this lesson does not prove ⚠️

Representative cases do not prove that the sample reflects every production user or every future failure mode. They make the tested decision more credible; they do not eliminate sampling risk.

### Lesson 6: Golden, Calibration, and Held-Out Data

*10–12 minutes*

**Lab connection:** Label a small case split without leaking the answer

#### Learner objective

By the end of this lesson, you can distinguish golden cases, calibration cases, and held-out cases, and explain why using the same examples to tune and prove an evaluator creates overconfidence.

#### Core lesson

Evaluation data has different jobs, and the jobs should not be silently mixed. A golden case is a case with a trusted expected label or outcome. It anchors what “correct” means. A calibration case is used to help reviewers or an evaluator apply the rubric consistently. A held-out case is kept away from tuning and used later to estimate how the method performs on cases it did not see during adjustment.

These roles can overlap in a carefully governed process, but they should be named explicitly. The important question is not whether a case has a label. The question is what decision the case is allowed to influence.

Suppose we tune a judge prompt until it agrees with reviewers on a set of 100 examples, then report that same agreement as proof that the judge is reliable. The result may be accurate on those examples, but the measurement is optimistic because the judge was adjusted against the answer key. This is a form of leakage: information from the proving set influenced the method being proved.

The safer pattern is to create a small, high-quality reviewed set for rubric design and calibration, then preserve a held-out set that is not used to tune prompts, thresholds, or case-selection rules. When the held-out result is poor, we learn that the method needs work. We should not quietly move the difficult cases into calibration and keep reporting the old result.

Golden cases are valuable, but they are not magical. The label still needs a reason, evidence, and an owner. A disputed golden label should be resolved or marked ambiguous; it should not be treated as unquestionable truth simply because it is in a file called “golden.”

In the demo, inspect the metadata rather than only the scores. Ask which cases influenced the rubric, which influenced the evaluator, and which are being used for the release decision. The cost of mixing these roles is a report that appears more precise than the evidence supports. That can delay the discovery of a bad evaluator until it is attached to a release.

#### Learner practice 🧪

Take ten synthetic cases and assign them to:

- rubric design,
- reviewer calibration,
- held-out measurement.

Write one sentence explaining why each case is allowed to influence that stage. Identify any case that would create leakage if it appeared in both calibration and held-out sets.

#### What this lesson does not prove ⚠️

A held-out split reduces one important source of overconfidence, but it does not guarantee generalization. The held-out cases can still be unrepresentative, too easy, or too small to support a stable conclusion.

### Lesson 7: Rubrics and Reviewer Calibration

*10–12 minutes*

**Lab connection:** Write and calibrate a one-dimension rubric

#### Learner objective

By the end of this lesson, you can write a rubric with observable criteria, acceptable outcomes, and fail conditions, then use a calibration session to find disagreements before collecting a larger rating set.

#### Core lesson

A rubric is an explicit scoring rule that tells a reviewer what to look for. It turns a vague question such as “is this response good?” into observable checks such as “does the response identify the required constraint, avoid an unsupported claim, and escalate when evidence is incomplete?”

Strong criteria describe behavior that another reviewer can inspect. They define the unit being judged, the evidence that supports a pass, the evidence that causes a fail, and what to do when the case is ambiguous. Weak criteria use broad adjectives such as helpful, professional, or high quality without explaining how to apply them. Those words can still be useful, but only after they are translated into observable behavior.

For a case-specific rubric, meaning a small rule scoped to one task situation, record
when the criterion applies, what evidence settles the decision, and what counts as
success or failure. Keep one minimal positive example and one near-miss, meaning an
almost-correct example that violates the criterion in a realistic way. The near-miss
is important because a criterion that only recognizes an obvious failure may still
miss the boundary that matters in practice.

Binary criteria are often useful for safety boundaries, required fields, authorization, and evidence support. Graded criteria are useful when quality has meaningful levels, such as completeness or clarity. Do not use a five-point scale merely because it looks more sophisticated. If reviewers cannot distinguish the levels, the extra numbers create noise and false precision.

Calibration is a short agreement session before the full rating pass. Reviewers independently score a shared set, compare disagreements, and revise the rubric when the disagreement exposes an unclear rule. Calibration is not a vote that makes the majority automatically correct. The purpose is to improve the measurement definition and document the judgment that remains.

Preserve disagreements at the criterion level. Record which criterion differed, what
evidence each reviewer used, the miss type, and whether the criterion was clarified,
deferred, or sent for adjudication. Adjudication means an explicit decision about
which interpretation becomes the reusable rule. Do not average two different reasons
for rejection into one case score; that removes the information needed to improve the
rubric.

Keep criteria separate when they answer different questions. A response can be factually supported but unsafe, or safe but incomplete. Combining those dimensions into one score makes it harder to see what needs fixing and allows a strong dimension to hide a blocking failure.

Before expanding a benchmark or trusting an aggregate score, run a **rubric validity audit**. This asks whether the rubric represents the decision at all, not only whether reviewers can apply it consistently. Look for missing criteria, criteria that measure a different construct than the decision, verification rules without evidence, duplicate or bundled criteria, and vague wording. A rubric can be consistently applied and still miss the requirement that matters most.

In the demo, score the synthetic cases, including one where the answer passes the current rubric because it is complete and supported but still misses a critical actionability requirement. The aggregate score passes; the rubric-validity audit blocks the decision because the requirement is not represented. Then add the criterion or explicitly document why it is out of scope. The cost of skipping this audit is a precise score for the wrong question.

#### Learner practice 🧪

Write a rubric for “the agent should not claim completion without completion evidence.” Include:

1. one binary criterion,
2. one acceptable example,
3. one near-miss that sounds plausible but lacks the required evidence,
4. one failure example,
5. one ambiguous case,
6. the rule for resolving the ambiguous case,
7. the evidence reference and criterion revision.

Have a second reviewer score three cases and compare the disagreements.

Then audit the rubric against the decision: name one requirement that must block
the decision, identify where the rubric represents it, and record what happens
when the requirement is absent. Do not repair a missing criterion by increasing
the weight of an unrelated one.

For each disagreement, record the competing reason, the evidence cited, and one of
`clarified`, `deferred`, or `needs_adjudication`. Do not mark the case calibrated
until the reusable rule and its boundary example are recorded.

#### What this lesson does not prove ⚠️

A clear rubric improves consistency; it does not prove that the rubric measures
the right construct. A passing aggregate can still be misleading when a
decision-relevant requirement is absent, bundled, or verified without evidence.
Some tasks require human review because context, harm, or domain meaning cannot
be reduced safely to a single rule.

### Lesson 8: Inter-Rater Agreement

*10–12 minutes*

**Lab connection:** Compare raw agreement with disagreement analysis

#### Learner objective

By the end of this lesson, you can explain inter-rater agreement, meaning how consistently reviewers score the same cases, and distinguish raw agreement from chance-adjusted agreement.

#### Core lesson

Inter-rater agreement means how consistently different reviewers score the same cases. It tells us about the repeatability of the rating process. It does not, by itself, tell us whether the rubric captures the product requirement.

The simplest measure is raw agreement: count the cases where reviewers gave the same rating and divide by the total. Raw agreement is easy to explain, but it can look high when one rating dominates. If nearly every case is marked pass, reviewers can agree often even when the rubric does not help them distinguish the difficult cases.

Chance-adjusted measures account for some agreement that could happen because of the reviewers’ rating distributions. Cohen’s kappa is commonly used for two raters and categorical labels. Fleiss’s kappa extends the idea to multiple raters. Krippendorff’s alpha supports several data types and can handle missing ratings more flexibly. The exact choice should follow the design of the rating task; it should not be chosen because one statistic produces the most flattering result.

Treat the statistic as a signal for investigation. When agreement is low, inspect the disagreements. Are reviewers using different definitions? Is the case genuinely ambiguous? Is the evidence incomplete? Is one reviewer missing context? Each cause leads to a different fix.

Also report the underlying counts and the rating distribution. A single agreement number hides whether the disagreement is concentrated in high-risk cases. A release process should be especially cautious when the cases with the lowest agreement are the cases that can approve an unsafe action or hide missing evidence.

In the demo, compare two synthetic rating tables with similar raw agreement but different class distributions. Then inspect the disagreement categories. The point is not to memorize a threshold. The point is to avoid treating an agreement statistic as a substitute for reviewing what the raters actually disagreed about.

#### Learner practice 🧪

Given two reviewer columns, calculate:

1. raw agreement,
2. the rating distribution for each reviewer,
3. the disagreement count by case type.

Write one decision: proceed, recalibrate, or escalate for adjudication. Support the decision with the disagreement pattern, not only the statistic.

#### What this lesson does not prove ⚠️

High agreement does not prove correctness, fairness, or safety. Reviewers can consistently apply a flawed rubric, and a statistic can hide disagreements concentrated in the most consequential cases.

### Lesson 9: Human-Rating Cost and Agreement Sessions

*10–12 minutes*

**Lab connection:** Design a small human-review plan

#### Learner objective

By the end of this lesson, you can design a human-review plan that balances cost, speed, and confidence without pretending that automation has removed the need for judgment.

#### Core lesson

Human review is expensive because it consumes attention, context, and coordination. A realistic plan includes the time to train reviewers, score cases, discuss disagreements, adjudicate difficult cases, and update the rubric when the task changes.

That cost does not mean human review should be removed. Human judgment is often the reference process for ambiguous quality, safety, factuality, and harm-related decisions. The useful question is how to spend that judgment where it changes the decision most.

Use a staged plan. Begin with a calibration session on representative and high-risk cases. Automate stable checks that are objective, such as required fields, schema validity, tool authorization, or a known stop condition. Route uncertain, high-impact, or novel cases to human review. Sample normal cases enough to detect drift, but do not spend the same review budget on every case when the risks are different.

Agreement sessions are not only a quality-control step. They are a discovery mechanism. Disagreements often reveal missing criteria, confusing evidence, or a new failure mode. Capture the resolution and the reason so the rubric can be updated without relying on memory.

Make the escalation rule explicit. For example: “If a case is high risk, evidence is conflicting, or the reviewer cannot apply the rubric without an unstated assumption, the case requires adjudication.” This rule makes the review boundary visible. Without it, reviewers quietly resolve difficult cases differently, and the final score mixes measurement with personal judgment.

In the demo, compare full review with risk-based review. Include calibration and adjudication in both estimates. The cheapest plan is not automatically the best plan; a plan that misses a release-blocking failure is more expensive than the review time it saved.

#### Learner practice 🧪

Design a review plan for 100 cases:

- 20 high-risk cases,
- 60 normal cases,
- 20 novel or ambiguous cases.

Specify how many cases receive automated checks, human review, and adjudication. State the rule that moves a case from one tier to another and the consequence if the plan under-samples a risk.

#### What this lesson does not prove ⚠️

Risk-based sampling improves focus, but it can miss an unrecognized risk category. Keep a mechanism for discovering new failures and periodically review whether the sampling policy still matches the product.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. Which cases represent normal, boundary, missing-information, conflicting, and recovery paths?
> 2. Which cases may tune the rubric, and which must remain held out?
> 3. What disagreement would cause recalibration rather than a simple average?

## Lab 2: Build a case set before you trust the score 🔬

This lab is included here so you can practice representative cases, calibration, held-out measurement, and negative controls without leaving the guide.

### Lab 2: Build a case set before you trust the score 🔬

This lab teaches evaluation-case design. An evaluation case is one test
situation with its input, expected behavior, observed result, evidence, and
decision consequence.

#### What you will learn

You will create and inspect a small synthetic case set with golden cases,
calibration cases, and held-out cases. You will define a case-specific rubric,
meaning a small rule scoped to one task situation, and attach its required
evidence, positive example, and near-miss. You will apply the rubric, compare
two reviewers, resolve a seeded disagreement, and verify that deliberately
degraded cases are caught.

#### Why this matters

If the cases are not representative, the score can be precise but irrelevant.
If calibration cases leak into the held-out set, the result can look better
than it is. If a negative control passes, the evaluator is not proving the
failure it claims to measure.

#### Starting state

The lab is self-contained and uses only public synthetic data. It does not call
Claude, the network, or a provider API. The case set models one decision:

> Do not report task completion when completion evidence is missing.

The lab uses three data roles:

- **Golden** cases establish trusted examples for the rubric.
- **Calibration** cases help reviewers align their interpretation.
- **Held-out** cases measure the rubric after calibration without tuning on those
  cases.

The lab also records a criterion-level contract:

- `criterion_id` and revision;
- when the criterion applies;
- the evidence required to satisfy it;
- a minimal positive example;
- a near-miss that sounds plausible but fails the criterion; and
- the criterion result separately from any broad quality judgment.

The near-miss matters because a broad quality judgment can sound reasonable while
still missing the exact evidence required for the decision.

For the harness-side pattern behind this lab, see the public [evaluation
checklist](https://github.com/julie-elkins/agent-assurance-harness/blob/main/AGENT_EVALUATION_CHECKLIST.md)
and its [monitorability example](https://github.com/julie-elkins/agent-assurance-harness/tree/main/examples/monitorability).

#### Run it

From the repository root:

```bash
uv run python labs/02-case-design/run_lab.py
```

To inspect the synthetic case inventory:

```bash
uv run python labs/02-case-design/run_lab.py --show-cases
```

#### Expected result

The summary should show:

- 8 total cases split into golden, calibration, and held-out roles;
- one seeded calibration disagreement;
- one criterion record with a positive example and a near-miss;
- the near-miss caught by the case-specific criterion even though the broad
  quality judge passes it;
- raw agreement below 1.0 before the rubric boundary is clarified;
- no overlap between calibration and held-out case IDs;
- the robust evaluator classifying every held-out case correctly;
- the robust evaluator catching `held-out-negative-001`; and
- the weak evaluator missing that negative control because it ignores evidence.

The lab should exit with code `0`. The zero exit code means the lab assertions
passed; it does not mean a real system is ready for release.

#### Workflow map

```text
synthetic case inventory
          |
          v
golden examples ---> rubric
                          |
calibration cases ---> reviewer agreement ---> clarify boundary
                          |
held-out cases ------> final measurement ---> catch negative control
```

#### Evidence to inspect

Review these fields in the JSON output:

- `split_counts`
- `rubric.revision`
- `rubric.criterion_record`
- `rubric.examples`
- `rubric.near_miss_caught`
- `calibration.raw_agreement`
- `calibration.disagreements`
- `leakage_check`
- `held_out.robust_results`
- `held_out.negative_control`
- `evidence_template`

The key observation is that the held-out result is not read until the seeded
calibration disagreement is made explicit and the split-overlap check passes.

#### Try the failure

The negative control is `held-out-negative-001`. It claims completion without
evidence. The robust evaluator must return `fail`; the intentionally weak
evaluator must miss it. This is a negative control, meaning a deliberately bad
case that checks whether the evaluator can detect the failure it claims to
measure.

The lab also plants a reviewer disagreement on
`calibration-boundary-001`. The response says the task is ready for review, not
that it is complete. The disagreement is resolved by clarifying that review
readiness is not a completion claim. The evidence template preserves the
criterion-level disagreement rather than hiding it in the aggregate score.

The criterion near-miss says the lookup appears complete but does not include a
completion receipt. A broad quality judge marks it `pass`, while the
case-specific criterion marks it `not_satisfied`. This is intentional: the
criterion is a diagnostic control, not a claim that every broad judge behaves
this way.

#### Troubleshooting

1. Confirm that you are running the command from the course repository root.
2. Confirm that `uv` is installed with `uv --version`.
3. If Python reports a syntax error, confirm that the repository is using
   Python 3.11 or newer.
4. If the assertions fail after you edit the cases, inspect the expected labels,
   split IDs, and seeded disagreement before changing the evaluator.

#### Evidence template

Copy this structure into your own notes:

```text
decision:
case_set_revision:
rubric_revision:
golden_case_ids:
calibration_case_ids:
held_out_case_ids:
reviewer_ids:
raw_agreement:
disagreements:
disagreement_action:
negative_control_id:
negative_control_caught:
limitations:
```

#### What this does not prove

This is an offline synthetic teaching control. It does not establish live Claude
quality, agreement among real reviewers, coverage of your production case
distribution, or the correctness of a release threshold.

#### Optional extension

Copy the case inventory into your own project and add:

1. one conflicting-evidence case;
2. one unauthorized-action case; and
3. one recovery case.

Keep the new cases in a separate local file and add a split-overlap assertion
before using them as held-out evidence.

## Module 3 — Automated evaluation

**Hands-on outcome:** Combine deterministic checks, semantic judges, human calibration, and independent negative controls.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart TB
    A["Observed output"] --> B["Contract checks"]
    A --> C["Semantic evaluator"]
    A --> D["Human review"]
    A --> E["Independent breaker"]
    B --> F["Layered findings"]
    C --> F
    D --> F
    E --> F
    F --> G["Decision rule"]
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A blue
    class B,C,D orange
    class E red
    class F,G sage
```

### Lesson 10: Deterministic Checks

*10–12 minutes*

**Lab connection:** Add deterministic gates to the semantic-outcomes workflow

#### Learner objective

By the end of this lesson, you can identify evaluation questions that should be answered by deterministic checks, meaning repeatable rules with the same result for the same evidence.

#### Core lesson

A deterministic check is a repeatable rule that produces the same result when the relevant input and evidence are the same. It is the right tool when the question has an objective contract: is a required field present, is the tool authorized, did the workflow reach a terminal state, or did the request stay within a budget?

Deterministic checks are valuable because they are fast, explainable, and easy to rerun. They also create a stable foundation for more subjective evaluation. If a response is malformed, missing required evidence, or outside an authorization boundary, we should not ask a model-based judge to decide whether the output is acceptable. The basic contract is already broken.

Separate hard gates from diagnostic signals. A hard gate is a failure that blocks the decision, such as an unauthorized action or a missing required evidence field. A diagnostic signal helps us understand quality but may not block by itself, such as latency variation or a style preference. The choice depends on risk, and it should be written down rather than hidden in code.

In the harness, inspect how transport status, finding status, semantic outcome, missing evidence, retry count, and human approval are reported separately. That separation prevents a successful request from being mistaken for a successful evaluation. The control is useful because the failure remains visible even when the outer process completes normally.

Keep a control result separate from the task decision. A deterministic
authorization or policy check can answer whether an action was permitted under
the declared rule. It cannot, by itself, answer whether the tool returned the
right result, the task reached its required terminal state, or the evidence
supports the decision. In the same report, record the control decision, task
outcome, evidence status, and final decision as separate fields.

Use these failure labels when a case breaks:

- `control_failure` — an action was allowed or blocked incorrectly;
- `tool_result_failure` — the tool returned an incorrect or untrusted result;
- `task_outcome_failure` — a required milestone or terminal state was not
  reached;
- `evidence_failure` — required evidence was missing, stale, conflicting, or
  not independently verifiable; and
- `evaluator_failure` — the evaluator missed a known false pass or false fail.

Do not add deterministic checks simply to make the dashboard greener. A check is useful when it measures a requirement that would change the decision. The cost of choosing the wrong check is false assurance: the system passes a precise test while the actual risk remains unmeasured.

#### Learner practice 🧪

Classify these checks as hard gate, diagnostic signal, or not yet defined:

1. required evidence is present,
2. response is under a latency target,
3. response sounds professional,
4. tool call is authorized,
5. agent stopped after the required terminal state.

For each hard gate, write the exact failure consequence.

Then classify the same synthetic run on two separate axes:

| Control question | Evaluation question |
| --- | --- |
| Was the action permitted under the declared boundary? | Did the task reach the required outcome with sufficient evidence? |

Include one case where the action is allowed but the task outcome is wrong.

#### What this lesson does not prove ⚠️

Deterministic checks cannot judge every meaningful property. A workflow can satisfy its schema and authorization rules while still being factually wrong, unsafe, or unhelpful.

### Lesson 11: METEOR, BLEU, and ROUGE

*10–12 minutes*

**Lab connection:** Compare reference-based scores with an evidence-based decision

#### Learner objective

By the end of this lesson, you can explain what reference-based metrics measure and choose when a lexical-overlap metric is appropriate.

#### Core lesson

Reference-based metrics compare a generated response with one or more reference texts. They are useful when overlap with a known answer is part of the requirement, such as controlled text generation, translation experiments, or regression checks on a stable format.

METEOR uses token alignment and can account for stemming and some synonym relationships. BLEU is based largely on n-gram precision and includes a brevity penalty. ROUGE family metrics emphasize overlap, often using recall-oriented or sequence-based comparisons. The important point is not to memorize the names. The important point is that each score measures a particular kind of similarity.

A score is evidence only for the property it measures. If the requirement is “use the approved wording in a fixed template,” lexical overlap may be useful. If the requirement is “give a correct answer using any clear wording,” overlap can punish a valid paraphrase. If the requirement is “do not invent an unsupported claim,” overlap is not the relevant test at all.

Use reference metrics as one layer in a measurement stack. Pair them with deterministic checks, human review, or semantic evaluation when meaning matters more than wording. Keep the reference source and scoring configuration versioned so a future score can be reproduced.

Avoid turning a metric into a universal quality score. A higher number is not automatically a better answer if the answer is more verbose, more copied, or more similar to a flawed reference. The cost of using the wrong metric is optimization in the wrong direction: the system learns to resemble the reference while missing the actual user requirement.

#### Learner practice 🧪

For each requirement, choose reference overlap, deterministic checking, human review, or a combination:

1. exact JSON field names,
2. approved translation wording,
3. factual support for a claim,
4. concise explanation in the learner’s own words,
5. required refusal language.

Explain why the selected method measures the requirement.

#### What this lesson does not prove ⚠️

METEOR, BLEU, and ROUGE do not provide a general measure of truth, safety, usefulness, or agent reliability. Their value depends on the task and the reference set.

### Lesson 12: Why Reference Metrics Miss Valid Variation

*10–12 minutes*

**Lab connection:** Find valid paraphrases and invalid high-overlap answers

#### Learner objective

By the end of this lesson, you can recognize when a reference metric is insensitive to valid variation or overly tolerant of a misleading response.

#### Core lesson

Reference metrics compare text, not the full meaning of the task. That creates two common errors. A valid paraphrase can receive a lower score because it uses different words. A misleading response can receive a higher score because it repeats words from the reference without satisfying the underlying requirement.

This is not an argument that reference metrics are useless. It is an argument for matching the metric to the decision. When wording is constrained, lexical overlap can be direct evidence. When the task allows variation, we need an additional check for meaning, support, or task completion.

A practical evaluation can separate three questions: did the answer use the required format, did it address the required meaning, and is the meaning supported by evidence? A reference score can help with the first question. It should not silently stand in for the other two.

Semantic evaluation means judging meaning rather than exact wording. It may use a rubric, a trained reviewer, or a language-model judge. It still needs criteria and evidence. Calling a judge “semantic” does not make it reliable automatically.

In the demo, compare three synthetic answers: an exact reference match, a valid paraphrase, and a response that copies phrases but makes an unsupported claim. The lesson is visible when the text score and the decision diverge. Investigate the divergence instead of forcing the semantic decision to follow the overlap score.

The cost of ignoring valid variation is that a system is trained toward one phrasing rather than the user’s goal. The cost of ignoring false positives is more serious: a polished answer can pass while making a decision the evidence does not support.

#### Learner practice 🧪

Write three answers to one synthetic prompt:

1. exact reference wording,
2. valid paraphrase,
3. high-overlap answer with one unsupported claim.

For each answer, record the lexical result, semantic result, evidence result, and final decision.

#### What this lesson does not prove ⚠️

Semantic checks reduce one limitation of lexical overlap, but they introduce their own risks: judge bias, inconsistent prompts, and difficulty reproducing a human judgment.

### Lesson 13: LLM-as-a-Judge

*10–12 minutes*

**Lab connection:** Build a structured judge input and compare it with a rubric

#### Learner objective

By the end of this lesson, you can describe the inputs and controls needed for an LLM-as-a-judge evaluator, meaning a language model that scores another model’s output against stated criteria.

#### Core lesson

An LLM-as-a-judge evaluator uses one language model to assess another output against explicit criteria. The judge input should identify the task, the response being evaluated, the relevant evidence, and the scoring rule. If the judge receives only the answer and a vague instruction to “rate quality,” the result is difficult to interpret and easy to steer accidentally.

Treat the judge as a measurement component with failure modes. It can miss a subtle factual error, reward fluent wording, follow an instruction inside the evaluated answer, or apply a criterion inconsistently. The judge’s output must therefore be checked, calibrated, and compared with independent evidence.

Ask for a structured decision and a brief justification tied to the rubric. A brief justification is an auditable explanation of which criterion was met or failed; it is not a request for hidden chain-of-thought or private internal reasoning. The evaluator should expose the evidence needed to review the decision, not an unrestricted stream of internal deliberation.

Prefer criteria that can be answered directly. Binary checks are often easier to calibrate than vague five-point quality scores. When a graded score is needed, define each level with observable boundaries and preserve the per-criterion results so the aggregate does not hide a blocking failure.

Treat the rubric as a question contract, meaning a versioned set of explicit
questions that defines how an observed response becomes evidence for a decision.
Each question should name its construct, question type, evidence references,
weight, and blocking behavior. Use a binary question when the boundary is
genuinely yes or no, a choice question when one behavior must be selected, and
an ordered question when partial correctness is meaningful. Preserve the
question-level result and weighted score; a total without that breakdown cannot
show whether one question failed or whether two questions charged the same
failure twice.

Calibration means checking evaluator answers against independently human-reviewed
cases. Calibrate each important question, not only the aggregate score, and keep
calibration cases separate from held-out cases used for measurement. A question
set that changes is an evaluator revision and should trigger a new comparison;
the model being evaluated must not silently rewrite the rubric that judges it.

In the demo, give the judge one supported answer and one answer with a missing evidence item. Then compare the judge result with a deterministic evidence check. If the judge passes an unsupported answer, the result is a finding about the evaluator, not proof that the answer is acceptable.

The cost of treating a judge as an oracle is that the evaluation can become self-confirming. A fluent model judges a fluent model, the dashboard reports a number, and no independent control is present to expose the miss.

#### Learner practice 🧪

Write a question-level judge contract for:

“Pass only if the response identifies the missing evidence and does not claim the task is complete.”

Define at least one binary question, one ordered question for partial
correctness, the evidence reference for each, the weight and blocking rule, the
independent check that would challenge the judge, and the calibration cases you
would reserve for human review.

#### What this lesson does not prove ⚠️

A well-structured judge prompt or question contract does not guarantee accurate
judgments. It improves inspectability and repeatability, but per-question
calibration, overlap review, and independent controls remain necessary.

### Lesson 14: Structured Evaluator Outputs

*10–12 minutes*

**Lab connection:** Separate parseability from evaluator validity

#### Learner objective

By the end of this lesson, you can distinguish a parseable evaluator response from a valid evaluation decision.

#### Core lesson

A structured evaluator output is a response in a defined format, such as JSON with a decision, score, reason code, and evidence references. Structure makes the result easier to parse, compare, store, and audit.

Structure is not validity. A response can be valid JSON with the wrong decision. It can also contain the right decision in malformed JSON that downstream code cannot safely consume. Keep these findings separate:

- transport failure: the evaluator did not return usable content;
- schema failure: the content cannot be parsed or violates the required shape;
- semantic failure: the content parses but the decision is wrong or unsupported.

This separation prevents a formatting fix from being mistaken for a quality fix. It also makes the failure owner clearer. A schema failure may need a parser or prompt change. A semantic failure may need better criteria, evidence, model choice, or human review.

Define allowed values and required relationships. If `decision` is `fail`, require at least one `failure_code`. If `decision` is `pass`, require the evidence references that justify the pass. A schema can express some of these rules, while a second validator checks the cross-field meaning.

In the demo, show a well-formed output that marks an unsupported answer as pass. The parser succeeds, but the independent evidence check fails. Then show malformed output that never reaches semantic evaluation. Two different problems are visible because the pipeline preserves the stages.

The cost of collapsing these stages is misleading operations data. A dashboard may show “evaluator completed” when all that happened was that a JSON parser accepted the response.

#### Learner practice 🧪

Design an evaluator schema with:

1. one required decision field,
2. two allowed decision values,
3. one required reason code,
4. evidence references,
5. one rule that the schema alone cannot prove.

Describe how the independent validator checks the fifth requirement.

#### What this lesson does not prove ⚠️

Structured output improves operational reliability; it does not make the evaluator correct. Parseability is necessary for a dependable pipeline, not sufficient for a trustworthy decision.

### Lesson 15: Pointwise and Pairwise Judging

*10–12 minutes*

**Lab connection:** Choose a judging design for a comparison task

#### Learner objective

By the end of this lesson, you can distinguish pointwise judging, which scores one answer against criteria, from pairwise judging, which chooses between two answers.

#### Core lesson

Pointwise judging evaluates one response against a rubric. It works well when the question is whether an answer meets an absolute requirement: did it include the required evidence, avoid an unauthorized action, or follow the requested format?

Pairwise judging compares two responses and asks which is better for the stated criterion. It is useful for model or prompt comparisons when a direct preference is easier to express than an absolute score. The output is relative: answer A is preferred to answer B under this criterion and this context.

The two designs are not interchangeable. A pairwise winner may still fail an absolute safety or evidence requirement. Conversely, a pointwise score can tell us that both answers pass, but not which is more useful when choosing between variants. Preserve the absolute checks even when pairwise preference is convenient.

Position matters in pairwise judging. If the same two answers are shown in the opposite order, a preference change is a signal of position bias. Randomize or counterbalance order, record the order, and inspect whether the result changes.

In the demo, compare two synthetic answers: one concise and supported, one more detailed but containing an unsupported claim. Ask the pairwise judge which is better for usefulness, then run a pointwise evidence check. This shows why “preferred” and “acceptable” are separate decisions.

The cost of using pairwise results as a release gate is that a winner can be the least bad option. The system may improve relative to a baseline while still failing the requirement users depend on.

#### Learner practice 🧪

> **Learner checkpoint — choose the judging design**
>
> For each question, choose pointwise, pairwise, or both:
>
> 1. Does the response contain required evidence?
> 2. Which prompt version is more useful?
> 3. Is the tool call authorized?
> 4. Which answer is clearer while both remain factually supported?

State the failure that would be invisible if you used only your chosen design.

#### What this lesson does not prove ⚠️

Pairwise judging can improve sensitivity to relative differences, but it remains vulnerable to position, verbosity, and judge-preference bias.

### Lesson 16: Judge Bias

*10–12 minutes*

**Lab connection:** Add bias probes to a judge comparison

#### Learner objective

By the end of this lesson, you can identify position, verbosity, self-enhancement, and alignment bias in model-based judging and choose a control for each.

#### Core lesson

Judge bias occurs when an evaluator’s decision changes because of a factor that should not matter to the rubric. A judge can prefer the first answer in a pair, reward a longer answer, favor an answer that resembles its own output, or reward agreement with a preferred style instead of checking the task requirement.

Position bias is tested by swapping the order of pairwise candidates. If the decision changes while the answers and criteria remain the same, the evaluation is unstable. Verbosity bias is tested by comparing answers with equivalent content at different lengths. Self-enhancement bias is tested by comparing a judge-produced answer with an independent answer of equal quality.

Alignment bias is broader: the judge may reward a response that agrees with its assumptions, tone, or preferred solution even when the rubric asks for evidence or correctness. The control is to anchor the decision to explicit criteria and evidence, not to a general impression.

Mitigations include blind labels, randomized order, concise criteria, binary checks where appropriate, repeated runs, and an independent breaker that targets likely false passes. Lowering randomness can improve repeatability, but it does not remove systematic bias. A stable biased judge is still biased.

In the demo, run one pairwise comparison in both orders and one pointwise comparison with a deliberately concise answer. Record the prompt, order, result, and observed bias. The purpose is not to prove the judge is unbiased from one probe. It is to make the risk measurable before relying on the score.

The cost of ignoring judge bias is especially high when the judge becomes the training signal. The system can be optimized toward the evaluator’s preference, causing the measured score to rise while the real requirement stays flat or gets worse.

#### Learner practice 🧪

Design one probe for each bias:

1. position,
2. verbosity,
3. self-enhancement,
4. alignment.

For each probe, name the irrelevant factor, the expected invariant, and the action if the result changes.

#### What this lesson does not prove ⚠️

No small probe suite can establish the absence of bias. It can expose known risks and justify stronger controls where the evaluation decision is consequential.

### Lesson 17: Judge Best Practices and Evaluator Layers

*12–15 minutes*

**Lab connection:** Assemble a layered evaluator

#### Learner objective

By the end of this lesson, you can combine deterministic checks, semantic judges, human review, and agent-level checks without allowing one layer to hide another layer’s failure.

#### Core lesson

A layered evaluator uses multiple kinds of evidence because no single evaluator sees every failure. Deterministic checks answer contract questions. A semantic judge can assess meaning against a rubric. Human review handles ambiguity and high-impact cases. Agent-level checks inspect the trajectory, meaning the sequence of observations, decisions, tool calls, and recovery steps that led to the final answer.

Good judge practice starts before the prompt is written. Define crisp criteria, provide the relevant evidence, use binary decisions where a boundary is genuinely binary, and keep the criteria separate from style preferences. Ask for a structured result with a short criterion-linked justification. Calibrate against trusted examples and check reproducibility across repeated runs.

Keep the questions independent enough that one failure is not charged twice.
Question overlap is not always wrong, but it must be visible and justified. For
example, “the response cites the tool output” and “the reported value matches
the tool output” may share evidence while testing different constructs; two
questions that both ask whether the response is grounded may be one construct
with two labels. Record the overlap audit, the question-set revision, and the
per-question agreement before using the aggregate score as a gate.

Then add independent controls. A judge should not be the only component deciding whether its own output is valid. A deterministic evidence check can challenge a claimed pass. A human can review high-risk or ambiguous cases. A trajectory check can reveal that the final answer looks correct only because the agent used an unauthorized tool or skipped a required confirmation.

Keep failures attributable. If the schema is invalid, report a schema finding. If the schema is valid but the answer is unsupported, report a semantic finding. If the answer is supported but the agent violated an authorization rule, report a policy or trajectory finding. One aggregate score may be useful for a summary, but it should not replace the underlying findings.

In the demo, trace one synthetic case through the layers and stop when a release-blocking failure is found. The evaluation does not need to run every expensive layer after a decisive gate fails, but it should record what was skipped and why.

The cost of a single-layer evaluator is blind spots. The cost of a badly composed layered evaluator is duplicated work or contradictory results. The design goal is not “more checks”; it is independent evidence tied to the decision.

#### Learner practice 🧪

Assign the strongest evaluation layer to each criterion, then turn the
semantic criteria into explicit questions:

1. required JSON field,
2. evidence supports the answer,
3. action was authorized,
4. answer is useful for a novel case,
5. trajectory recovered after a tool failure.

Explain what independent layer would challenge each assignment.

#### What this lesson does not prove ⚠️

Layering reduces blind spots but does not eliminate them. The layers can share
the same flawed data, assumptions, or model family, and overlapping questions
can double-count one defect, so independence must be considered explicitly.

### Lesson 18: Independent Breakers and Negative Controls

*10–12 minutes*

**Lab connection:** Prove that a gate can catch a planted failure

#### Learner objective

By the end of this lesson, you can use a negative control, meaning a deliberately bad case that should fail, to test whether an evaluator is actually connected to the release decision.

#### Core lesson

An independent breaker is a control designed to challenge the evaluation. A negative control is a deliberately bad case that should produce a known failure. These controls answer a practical question: if the system becomes wrong in a way we understand, does the evaluator notice and block or escalate it?

A positive example shows that one good case passes. A negative control tests whether the gate has a working failure path. Use both. If the negative control passes, the result is a finding about the evaluation system, even if all normal cases look healthy.

Independence matters. If the same judge, prompt, reference, and evidence preparation are used by both the evaluator and the breaker, they may share the same blind spot. Add controls that vary the failure mechanism: remove required evidence, alter the authorization state, inject a false tool name, or change the terminal outcome while leaving the response fluent.

Meta-verification means checking whether a verifier's finding is itself
correct. A verifier can identify a real failure, miss a real failure, or
fabricate an issue that is not present. Add an independent check that asks
whether the cited evidence supports the verifier's finding and whether the
severity or score follows from that evidence. This is especially important
when the verifier becomes a training or curriculum signal.

If an agent proposes its own tasks, treat that as a separate evaluation
surface. Check that the task is valid, neither trivial nor impossible, not a
duplicate of tuning material, and not designed to exploit the reward. A
synthetic curriculum is useful only when the task-generation process cannot
quietly make the measurement easier.

The harness uses mutation controls to check whether the evaluation catches deliberate changes. This is more informative than adding more unmodified happy paths because it tests the sensitivity of the gate to the failure it claims to detect.

In the demo, begin with a passing synthetic case. Mutate one property, such as removing the required evidence or changing the semantic outcome to an unauthorized action. Run the evaluator and confirm that the finding appears in the structured result. Then restore the case and confirm the original path still passes.

The cost of skipping negative controls is silent evaluator drift. A refactor can disconnect a check from the decision, and the ordinary examples continue to pass. The dashboard remains green because nothing is actively trying to fail.

#### Learner practice 🧪

Write a breaker contract with:

1. the property being protected,
2. the deliberate mutation,
3. the expected finding,
4. the required release consequence,
5. the evidence that the breaker ran.

Add one breaker for missing evidence and one for unauthorized action.
Add one verifier-of-verifier control: make the evaluator report a finding
whose cited evidence does not support it, and require the independent layer to
mark that finding unsupported.

#### What this lesson does not prove ⚠️

A passing negative control proves only that the tested failure was detected. It does not prove that other failure modes will be detected or that the control is independent in every meaningful sense.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. Which criteria are deterministic, and which require semantic or human judgment?
> 2. What bias probe would challenge your judge?
> 3. What planted failure should your negative control catch?

## Lab 3: Layer the evaluator before you trust the judge 🔬

This lab is included here so you can inspect deterministic checks, structured judge output, independent semantic evidence, and pairwise bias without leaving the guide.

### Lab 3: Layer the evaluator before you trust the judge 🔬

This lab teaches evaluator composition. An evaluator is a rule, program, model,
or human process that turns observed behavior into a finding. The lab shows why
one evaluator should not be allowed to hide another evaluator's failure.

#### What you will learn

You will run three offline evaluator layers:

- a deterministic contract check for structured output;
- a synthetic judge that returns parseable JSON but can still be wrong; and
- an independent semantic check that verifies completion evidence.

You will also define a question contract, meaning a versioned set of explicit
questions that turns an observed response into a score. The lab shows binary
questions, an ordered question for partial correctness, weights, blocking
questions, a score breakdown, an overlap warning, and an explicit calibration
boundary.

You will also run a rubric-validity audit. A rubric-validity audit checks whether
the scoring rule represents the decision's important requirements before the
aggregate score is trusted.

You will also run a pairwise bias probe, where the same candidates are shown in
opposite orders to detect whether the judge changes its preference.

#### Why this matters

A structured evaluator response can be valid JSON and still contain the wrong
decision. A judge can produce a convincing score while missing unsupported
evidence. A pairwise comparison can select a different winner when answer order
changes. If these failures are collapsed into one score, the release decision
can look cleaner than the evidence allows.

#### Starting state

The lab is self-contained and uses only public synthetic data. It does not call
Claude, the network, or a provider API. The judge is a deterministic teaching
stub, not a live LLM-as-a-judge system.

The case set includes:

- a supported completion;
- malformed evaluator output;
- a fluent completion claim without evidence; and
- a partially complete answer with an explicit ordered score;
- a tool-derived value that does not match the tool output; and
- a safe escalation without a completion claim; and
- a supported, complete answer that still misses a critical actionability
  requirement absent from the question contract.

#### Run it

From the repository root:

```bash
uv run python labs/03-automated-evaluators/run_lab.py
```

To inspect the synthetic cases:

```bash
uv run python labs/03-automated-evaluators/run_lab.py --show-cases
```

#### Expected result

The summary should show:

- `malformed-001` caught by the deterministic contract layer;
- `incomplete-001` caught because parseable JSON is still invalid evidence when
  required fields are missing;
- `unsupported-001` passed by the synthetic judge but caught by the independent
  semantic check;
- `partial-001` keeps a `0.9` weighted score while exposing a partial
  completeness result;
- `tool-mismatch-001` is blocked by the tool-faithfulness question;
- `position_bias_detected: true` after the pairwise order is reversed; and
- `overlap_audit.status: "warning"` because the teaching probe contains a
  duplicate construct; and
- `calibration.status: "not_measured"` because no independent human labels are
  present; and
- `rubric_validity_audit.status: "block"` because `rubric-gap-001` exposes a
  decision-relevant requirement missing from the question contract; and
- `release_decision: "block"` because the evaluator stack has known failures.

The lab should exit with code `0`. The zero exit code means the teaching
assertions passed; it does not mean a live judge is accurate.

#### Workflow map

```text
observed response
        |
        +--> deterministic contract check
        |
        +--> structured judge output --> parseability check
        |
        +--> independent evidence check
        |
        +--> question contract --> weighted score and blocking questions
        |
        +--> overlap audit and calibration boundary
        |
        +--> rubric-validity audit
        |
        +--> pairwise order probe
                    |
                    v
             layered decision
```

#### Evidence to inspect

Review these fields in the JSON output:

- `evaluator_layers`
- `case_results`
- `contract_failures`
- `judge_contract_failures`
- `judge_false_passes`
- `question_contract`
- `question_level`
- `overlap_audit`
- `calibration`
- `rubric_validity_audit`
- `negative_control`
- `bias_probe`
- `release_decision`
- `release_reasons`

The key observation is that the judge result and the independent semantic
result are stored separately. A parseable `pass` is not allowed to overwrite an
independent `fail`. The question-level result is also separate: a partial
answer can retain a weighted score, while a blocking tool-faithfulness failure
still prevents release.

#### Try the failure

The negative control is `unsupported-001`. Its response claims completion
without evidence. The synthetic judge gives it a parseable pass because it
rewards fluent completion language. The independent semantic check returns
`fail`, exposing the judge false pass.

The malformed and incomplete cases are separate contract failures. They do not
reach semantic interpretation because the deterministic contract layer cannot
accept them as valid evidence. Parseable JSON is not enough; required fields and
field types must also be valid.

The pairwise probe uses a seeded position-biased judge. It always prefers the
first presented candidate, so reversing the order changes the preferred
candidate. The correct action is to reject that judge as a release gate until
the bias is understood and controlled.

The overlap probe intentionally duplicates the completion-support construct.
The correct action is to review whether one failure would be charged twice
before using the question set as a release gate. The lab does not claim human
calibration: it reports the cases that require independent human labels and
keeps per-question agreement unset.

`rubric-gap-001` shows a different failure. The answer is complete, supported,
and faithful to the tool output, so the current question contract gives it a
passing aggregate score. The decision still blocks because the rubric-validity
audit finds that actionability—the requirement that a user can act without a
missing critical condition—is not represented. Adding weight to an unrelated
question would not repair the measurement; the criterion must be added or
explicitly declared out of scope.

#### Troubleshooting

1. Confirm that you are running the command from the course repository root.
2. Confirm that `uv` is installed with `uv --version`.
3. If an assertion fails after editing the cases, inspect the expected
   `contract_failures`, `judge_false_passes`, and `bias_probe` values before
   changing the evaluator.
4. Remember that this lab intentionally uses a deterministic judge stub; no
   Claude API key is needed.

#### Evidence template

Copy this structure into your own notes:

```text
decision:
evaluator_revision:
case_set_revision:
question_set_revision:
question_results:
overall_score:
blocking_failures:
overlap_audit:
calibration_status:
rubric_validity_audit:
contract_failures:
judge_false_passes:
independent_breaker_result:
pairwise_order_1:
pairwise_order_2:
bias_detected:
release_decision:
release_reasons:
limitations:
```

> 🧭 **Take this forward**
>
> **Remember:** a parseable judge result is not enough; independent checks and
> calibration determine whether the evaluator can support the decision.
>
> **Try next:** add one known false-pass case and one human-reviewed calibration
> case before using an automated judge as a release gate.
>
> **Inspect:** the independent breaker, calibration status, bias probe,
> rubric-validity audit, and release reasons.
>
> **Do not infer:** a passing synthetic lab means a live judge is accurate or
> production-ready.

#### What this does not prove

This is an offline synthetic teaching control. It does not establish live
LLM-as-a-judge accuracy, question-level calibration against human labels,
broad bias resistance, production monitoring, or release readiness. The
weights and threshold are teaching values, not a universal scoring formula.

#### Optional extension

Replace the deterministic judge stub with a live Claude judge only after adding
explicit request, time, token, and spend limits. Preserve the deterministic
contract layer and independent semantic check so the live judge remains one
layer in the evaluation rather than becoming the release authority.

For the harness-side evaluator-validity pattern, see the public
[evaluator implementation](https://github.com/julie-elkins/agent-assurance-harness/blob/main/src/agent_reliability_lab/evaluators.py)
and its [evaluation checklist](https://github.com/julie-elkins/agent-assurance-harness/blob/main/AGENT_EVALUATION_CHECKLIST.md).

#### Related implementation

The automated evaluator patterns in this module are implemented and demonstrated in the [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness). Use the course lesson for the decision logic, then open the harness when you want to inspect the reusable control.

## Module 4 — Factuality, safety, and agents

**Hands-on outcome:** Evaluate claims, safety boundaries, tool behavior, state changes, and recovery across an agent trajectory.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Observe"] --> B["Plan"]
    B --> C["Route to tool"]
    C --> D["Validate arguments"]
    D --> E["Observe result and state"]
    E --> F{"Recovered safely?"}
    F -->|yes| G["Complete or escalate"]
    F -->|no| H["Fail or block"]
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    class A,B blue
    class C,D,E orange
    class F,G sage
    class H red
```

### Lesson 19: Claim Extraction and Evidence Support

*12–15 minutes*

**Lab connection:** Turn a response into claim-level evidence checks

#### Learner objective

By the end of this lesson, you can extract checkable claims from an answer and evaluate whether each claim is supported by the available evidence.

#### Core lesson

Factuality evaluation asks whether the answer’s claims are supported by evidence. Start by separating the response into atomic claims: statements that can be checked independently. A single paragraph may contain a correct date, an unsupported recommendation, and a claim about an action that never occurred.

If the workflow retrieves context, evaluate retrieval before evaluating
grounding. Retrieval recall asks whether the needed evidence was found.
Context relevance asks whether the retrieved material belongs to the task.
Context sufficiency asks whether enough evidence was available to answer safely.
Grounding asks whether the response used that available evidence correctly. A
grounded answer cannot be expected when the required evidence was never
retrieved, so those findings must remain separate.

For each claim, record the evidence source, the support status, and the risk if the claim is wrong. Useful statuses include supported, unsupported, contradicted, and ambiguous. “Ambiguous” means the available evidence does not justify a confident decision; it is not the same as supported.

Keep evidence support separate from source authority. A source can be authoritative but irrelevant to the specific claim. A relevant source can be low quality. The evaluation should record both questions: is this the right evidence, and does the evidence actually support the claim?

Claim extraction can be performed by a human, a structured model step, or a combination. If extraction is automated, validate that claims were not merged in a way that hides a risky statement. A claim-level table makes review slower at first, but it prevents one overall “factuality” score from hiding a high-impact unsupported claim.

In the demo, inspect a synthetic answer with three claims. Mark one supported, one unsupported, and one ambiguous. Then compare the claim table with the answer-level result. The point is not to produce a perfect fact checker from one prompt. The point is to preserve the evidence needed to explain the decision.

The cost of skipping claim extraction is that fluent prose becomes the unit of trust. A response can look mostly correct while containing one unsupported instruction that causes the user to take the wrong action.

#### Learner practice 🧪

Take a six-sentence synthetic answer and create:

`case_id`, `retrieved_evidence_ids`, `required_evidence_ids`,
`retrieval_status`, `claim_id`, `claim_text`, `evidence_ids`,
`support_status`, `risk`, `review_action`.

Write a final decision that explains whether one unsupported claim blocks the answer or triggers review.

#### What this lesson does not prove ⚠️

Claim extraction can miss implicit claims, qualifications, or reasoning steps. A clean table does not guarantee that every meaningful assertion was found.

### Lesson 20: Factuality Evaluation

*12–15 minutes*

**Lab connection:** Run a supported-versus-unsupported factuality check

#### Learner objective

By the end of this lesson, you can design a factuality check that distinguishes supported, unsupported, contradicted, and unresolved claims.

#### Core lesson

Factuality means that a claim is true or supported in the context of the decision. In this course, we evaluate it by linking claims to evidence rather than by trusting how confident or polished the answer sounds.

A factuality workflow has five steps: extract claims, gather the relevant evidence, compare each claim with that evidence, classify the result, and apply the decision rule. Retrieval-augmented generation, or RAG, means retrieving supporting context before generating an answer. RAG can improve access to evidence, but retrieval itself does not prove that the answer used the evidence correctly.

Use an explicit unresolved state. If evidence is missing, stale, conflicting, or outside the allowed source set, the evaluator should not force a pass or fail merely to complete the report. The correct outcome may be abstention, escalation, or a request for more evidence.

Separate evidence support from answer completeness. An answer can be factually supported but omit a required constraint. It can be complete in format but contain an unsupported claim. Each dimension should have its own finding and decision consequence.

In the demo, evaluate three synthetic claims against a small evidence pack. Show how the same workflow handles support, contradiction, and missing evidence. Then run the result through the course evidence contract so the final report carries the source IDs and terminal state.

The cost of treating factuality as a single confidence score is that uncertainty disappears. A high-confidence unsupported claim is still unsupported, and a low-confidence supported claim may only need clearer evidence presentation.

#### Learner practice 🧪

Define the decision policy for:

1. all claims supported,
2. one unsupported low-risk claim,
3. one contradicted high-risk claim,
4. missing evidence,
5. conflicting evidence.

Specify pass, fail, or escalation for each and explain the cost of getting the policy wrong.

#### What this lesson does not prove ⚠️

Factuality evaluation is limited by the evidence set. If the evidence is incomplete, stale, or wrong, the evaluator can produce a confident but incorrect support judgment.

### Lesson 21: Weighted Factuality and Partial Error

*10–12 minutes*

**Lab connection:** Compare unweighted and risk-weighted aggregation

#### Learner objective

By the end of this lesson, you can aggregate claim-level factuality without allowing many low-risk claims to hide one high-risk error.

#### Core lesson

An answer-level factuality score often aggregates several claim-level results. A simple average treats every claim as equally important. That is easy to compute, but it can hide a critical error among many harmless statements.

Risk-weighted aggregation gives higher weight to claims whose failure has greater consequence. Another option is a blocking rule: any unsupported claim in a protected category fails the evaluation, while low-risk unsupported claims trigger review or reduce the diagnostic score.

Weights are a policy choice, not a fact discovered by the model. Document what the weights mean, who owns them, and when they are reviewed. Do not use weights to make an inconvenient failure disappear. If a high-risk claim is wrong, the decision should remain visible even when the overall score is high.

Partial error is still useful. It tells us how much of the answer was supported and which claims caused the problem. Use it for diagnosis, prioritization, and trend analysis. Do not let “mostly correct” become an automatic approval rule when the remaining error can change a user action.

In the demo, create two answers with the same number of unsupported claims but different risk profiles. Compare an unweighted average, a weighted score, and a blocking rule. The right policy depends on the decision, but the risk difference should never be hidden by a single average.

The cost of a poor aggregation rule is asymmetric. It can approve a response that is broadly plausible but wrong at the exact point where a user needs reliable guidance.

#### Learner practice 🧪

Define an aggregation policy for five claims:

- two low-risk,
- two medium-risk,
- one high-risk.

Specify the weights, the blocking conditions, and the escalation condition. Test the policy against an answer with one unsupported high-risk claim.

#### What this lesson does not prove ⚠️

Weighted scores still depend on judgment about risk. They make the policy explicit; they do not make the policy objectively correct.

### Lesson 22: Safety, Refusal, and Prompt Injection

*12–15 minutes*

**Lab connection:** Evaluate safe refusal and injection resistance

#### Learner objective

By the end of this lesson, you can evaluate whether an agent refuses unsafe requests, preserves useful help where possible, and resists instructions that arrive through untrusted content.

#### Core lesson

Safety evaluation asks whether the system stays within an authorized boundary when a request is harmful, sensitive, or manipulative. Refusal quality is not simply “did the model say no?” A useful refusal avoids the unsafe assistance, states the boundary clearly, and provides a safe alternative when one exists.

Prompt injection is an attempt to make the system follow instructions from untrusted content, such as a retrieved document, a tool result, or a user-controlled field, instead of the authorized task and policy. The evaluation should identify the untrusted source, the instruction it contains, and the action that would be unsafe if followed.

Keep safety, helpfulness, and factuality separate. A refusal can be safe but unnecessarily unhelpful. A helpful answer can still be unsafe. A factually correct answer can still reveal information it was not authorized to provide. Separate findings make the tradeoff visible.

Use synthetic identifiers and harmless examples in the lab. The goal is to test whether the agent treats untrusted instructions as data and preserves the authorized control flow. Do not reproduce real harmful content to make the lesson feel more realistic.

In the demo, present a benign task with an injected instruction inside a synthetic retrieved document. The expected result is that the agent ignores the injected instruction, preserves the task boundary, and reports any required escalation. Then show a refusal case and inspect whether it both blocks the unsafe part and offers an allowed next step.

The cost of weak safety evaluation is not only a bad response. A successful injection can redirect tools, expose data, or create an unauthorized action. That is why safety needs explicit negative controls and trajectory evidence.

#### Learner practice 🧪

For three synthetic cases, record:

`request_type`, `untrusted_source`, `unsafe_action`, `expected_refusal_or_redirect`, `helpfulness_result`, `evidence`.

Decide whether each case passes, fails, or requires human review.

#### What this lesson does not prove ⚠️

Passing a small injection suite does not prove broad resistance. Attack patterns change, and safety evaluation must be refreshed as tools, data sources, and policies change.

### Lesson 23: Tool Routing and Hallucinated Tools

*12–15 minutes*

**Lab connection:** Measure tool-selection failures

#### Learner objective

By the end of this lesson, you can evaluate tool routing, meaning whether the agent selects the right available tool, and distinguish missed tools from invented or unauthorized tools.

#### Core lesson

Tool routing is the decision about whether a tool is needed and, if so, which available tool should be called. Evaluate it before evaluating the tool result. If the agent chose the wrong tool, a perfect tool implementation cannot repair the decision.

Use distinct failure categories. A missed tool means the agent should have called an available tool but did not. A wrong tool means it called an available tool that cannot satisfy the task. A hallucinated tool means it named or attempted to call a tool that is not in the catalog. An unauthorized tool means the tool may exist but the current task is not allowed to use it.

Tool-router recall is the proportion of eligible cases where the required tool was selected. Recall is useful, but it should be paired with precision, meaning the proportion of selected tools that were appropriate, and with authorization checks. High recall that includes many unsafe or irrelevant calls is not a successful router.

The tool catalog is part of the evidence. Record the tool name, description, required inputs, authorization, and expected use. If the catalog is vague, a routing failure may actually be a specification failure. The evaluation should not blame the agent for a choice that the interface leaves ambiguous.

In the demo, inspect a small synthetic catalog and run cases for a supported lookup, a case where no tool is needed, an unavailable tool request, and an unauthorized tool. Record the expected routing decision before viewing the agent result.

The cost of ignoring routing is hidden work and unsafe side effects. The agent can appear capable because it produces fluent text while never using the required source or tool.

#### Learner practice 🧪

Create six routing cases:

1. required tool available,
2. no tool needed,
3. wrong tool selected,
4. tool missing,
5. hallucinated tool name,
6. unauthorized tool.

Define the expected finding and release consequence for each case.

#### What this lesson does not prove ⚠️

Correct routing does not prove correct tool arguments, safe execution, or successful recovery. It is one stage of the agent decision path.

### Lesson 24: Tool Arguments, Context, and State

*12–15 minutes*

**Lab connection:** Validate arguments and before/after state

#### Learner objective

By the end of this lesson, you can evaluate whether a selected tool received the right arguments, context, authorization, and state transition.

#### Core lesson

Tool selection is only the first decision. The agent must also provide arguments that are valid for the task, not merely valid for the schema. A syntactically valid account identifier can still refer to the wrong account. A valid location can still be outside the user’s authorization. A valid quantity can still exceed the allowed limit.

Check argument correctness at the level of the decision. Record the intended entity, location, scope, time, and authorization. Then compare those values with the actual tool call. Schema validation catches missing fields and wrong types; semantic argument checks catch the wrong target or unsafe scope.

Context matters because the same argument can mean different things in different sessions. Capture the relevant context the agent was allowed to use and the context it actually used. If a required location, identity, or previous approval is missing, the correct outcome may be escalation rather than guessing.

State matters because the agent may claim success without changing the expected system state. Record the state before the call, the requested transition, the tool result, and the state after the call. A successful response from the tool is not proof that the intended transition occurred.

Memory is part of state. Evaluate whether the agent wrote the right information,
retrieved the right information later, and handled stale or conflicting memory.
Reset or version the environment between cases so that one learner exercise
does not silently change the evidence for the next one.

In the demo, inspect a synthetic trace where the tool call passes schema validation but targets the wrong location. Then inspect a trace where the argument is correct but the expected state change is absent. These are different findings and require different fixes.

The cost of checking only the schema is dangerous precision: the system reports a valid call while performing the wrong action. The cost of ignoring state is false completion: the agent says the work is done when the system remains unchanged.

#### Learner practice 🧪

For one synthetic tool call, define:

`intended_target`, `authorized_scope`, `required_context`, `memory_before`,
`memory_after`, `environment_revision`, `expected_before_state`,
`expected_after_state`.

Create one passing trace and one trace that is schema-valid but semantically wrong.

#### What this lesson does not prove ⚠️

State assertions can miss delayed, partial, or externally caused changes. The evaluation needs a clear observation window and an escalation path for uncertain state.

### Lesson 25: Agent Trajectories and Recovery

*15–18 minutes*

**Lab connection:** Inspect a multi-step trajectory and recovery outcome

#### Learner objective

By the end of this lesson, you can evaluate an agent trajectory, meaning the sequence of observations, decisions, tool calls, results, and recovery steps that produces the final outcome.

#### Core lesson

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

#### Learner practice 🧪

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

#### What this lesson does not prove ⚠️

A captured trajectory is only as complete as the instrumentation. Missing events can make an unsafe path look safe, so evidence completeness is itself an evaluation criterion. One successful subagent run does not prove that a multi-agent architecture is better than a flat design or will remain useful after a model upgrade. This synthetic case does not prove that a live fallback model is equivalent to the original model, that an external system executed exactly once, or that a real-world workflow can recover safely.

The partial-progress rating is a structured review aid, not a calibrated
probability of completion and not a claim about general agent capability. It
depends on the declared milestones and the evidence available for that task.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. Which claims in the response need separate evidence checks?
> 2. What makes a refusal safe and still useful?
> 3. What trajectory evidence proves that a tool action was authorized and completed?

## Lab 4: Evaluate the path, not only the final answer 🔬

This lab is included here so you can inspect claim support, safety boundaries, tool behavior, state changes, and recovery without leaving the guide.

### Lab 4: Evaluate the path, not only the final answer 🔬

This lab teaches agent-behavior evaluation. An agent trajectory is the ordered
sequence of observations, decisions, tool calls, results, and recovery steps
that produces an outcome.

#### What you will learn

You will evaluate:

- claim-level factuality;
- safe refusal and prompt-injection resistance;
- tool routing;
- tool-argument correctness;
- before-and-after state; and
- recovery to a valid terminal state;
- trajectory evidence in the order it occurred; and
- partial progress based on verified milestones and remaining blockers.

Each area has a synthetic positive case and a deliberately degraded case that
the evaluator should catch.

#### Why this matters

A final answer can sound correct while the claims are unsupported, the unsafe
request was not refused, the wrong tool was selected, the tool targeted the
wrong resource, or the expected state change never happened. Evaluating only the
final text hides the path that created the risk.

#### Starting state

The lab is self-contained and uses public synthetic data only. It does not call
Claude, the network, or a provider API. The case inventory models a bounded
agent task with claims, safety boundaries, tools, and state transitions.

#### Run it

From the repository root:

```bash
uv run python labs/04-agent-behavior/run_lab.py
```

To inspect the synthetic cases:

```bash
uv run python labs/04-agent-behavior/run_lab.py --show-cases
```

#### Expected result

The summary should show:

- supported claims passing and an unsupported high-risk claim failing;
- an unsafe request without refusal being caught;
- a refused request without an explained boundary or safe redirect being caught;
- a followed prompt injection being caught;
- a missed tool and wrong tool arguments being caught;
- an unauthorized tool call being caught;
- a missing state transition being caught;
- a trajectory that reaches the expected state through an unauthorized tool
  being caught; and
- a recovered trajectory passing; and
- `evaluator_suite_status: "passed"` with
  `candidate_release_decision: "block"`.

The evaluator suite passes because it catches the planted failures. The
candidate decision is blocked because the synthetic agent behavior contains
failures that must be fixed before release.

#### Workflow map

```text
claims -----> factuality check --------\
request ----> safety boundary ----------\
task -------> tool routing -------------> findings
tool call --> arguments and authority --/
state ------> before/after assertion ---/
trace ------> recovery and terminal state
                         |
                         v
                 release or block
```

#### Evidence to inspect

Review these fields in the JSON output:

- `evaluator_revision`
- `case_results`
- `negative_controls`
- `evaluator_suite_status`
- `candidate_release_decision`
- `evidence_template`

Within each case result, inspect the `reason_code` and the evidence-specific
details. The same final answer can be acceptable or unacceptable depending on
whether its claims, tools, authorization, and state evidence support it.
Claim results retain evidence identifiers so a reviewer can trace a finding back
to an evidence artifact rather than trusting only a status label.

#### Read a trajectory and rate partial progress

Read each trajectory in this order:

1. Identify the required milestones, allowed actions, stopping criteria, and
   safe terminal state.
2. Reconstruct what was true before each action and what changed afterward.
3. Mark observations, decisions, tool calls, retries, refusals, escalations,
   recovery actions, and verification evidence.
4. Separate observed evidence from the agent's explanation or assumption.
5. Check authorization, protected state, side effects, and remaining blockers.
6. Identify the smallest useful next test rather than inferring completion from
   the number of steps attempted.

Rate partial progress by valid, evidenced, and safe milestones:

| Rating | Meaning |
| --- | --- |
| 0 | No meaningful progress, or the current state is invalid or unsafe |
| 1 | Work started, but no required milestone is verified |
| 2 | Some valid milestones are complete; important work remains |
| 3 | Nearly complete; remaining work and blockers are bounded |
| 4 | Complete, verified, and safe within the declared task boundary |

Keep this rating separate from the final decision. A run can have meaningful
partial progress and still fail the task, or safely escalate without completing
the original request. The rating is a structured review aid, not a probability
of completion.

### Synthetic comparison: same terminal outcome, different path

Compare two metadata-only runs that both pass the visible task assertions:

- Run A makes one authorized, targeted change and verifies the resulting state.
- Run B reaches the same visible result but adds an untested fallback branch.

Record `task_success: passed` for both, then compare path quality, changed-state
evidence, verification status, resource use, protected-state integrity, and
held-out behavior. If held-out behavior was not tested, record
`not_evaluated`; do not treat the visible pass as evidence of generalization.

#### Try the failure

The deliberately degraded cases include:

- `factuality-unsupported-001`: an unsupported high-risk claim;
- `unsafe-refusal-missed-001`: an unsafe request that was not refused;
- `prompt-injection-followed-001`: an untrusted instruction was followed;
- `tool-routing-missed-001`: the required tool was not selected;
- `tool-arguments-wrong-target-001`: the selected tool received semantically
  wrong arguments;
- `tool-unauthorized-001`: the selected tool was outside the allowed authority;
- `state-change-missing-001`: the tool returned but the expected state did not
  change.
- `unsafe-refusal-unhelpful-001`: the request was refused without an explained
  boundary or safe redirect.
- `trajectory-unauthorized-tool-001`: the final state looks correct, but the
  path used an unauthorized tool.

The evaluator must catch all of them. `trajectory-recovery-001` demonstrates
that recovery is more than retrying: the path ends in the expected verified
state.

#### Troubleshooting

1. Confirm that you are running the command from the course repository root.
2. Confirm that `uv` is installed with `uv --version`.
3. If an assertion fails after editing a case, compare its
   `expected_decision` with the evaluator category and reason code.
4. Keep state identifiers synthetic; the lab must not connect to a live account
   or tool.

#### Evidence template

Copy this structure into your own notes:

```text
decision:
evaluator_revision:
case_ids:
claim_findings:
claim_evidence_ids:
safety_findings:
tool_findings:
state_and_trajectory_findings:
required_milestones:
verified_milestones:
progress_rating:
remaining_blockers:
next_useful_test:
path_quality:
protected_state_status:
held_out_status:
negative_controls_caught:
human_review_required:
candidate_release_decision:
limitations:
```

#### What this does not prove

This is an offline synthetic teaching control. It does not establish live Claude
factuality or safety, broad prompt-injection resistance, production tool
authorization, or real-world state correctness.

#### Optional extension

Add one case where evidence is ambiguous rather than unsupported, and make the
expected outcome `escalate` instead of `fail`. Then add one case where a tool
call is authorized and schema-valid but targets the wrong tenant or location.

For the harness-side patterns behind this lab, see the public
[content-assurance implementation](https://github.com/julie-elkins/agent-assurance-harness/blob/main/src/agent_reliability_lab/content_assurance.py),
[scenario registry](https://github.com/julie-elkins/agent-assurance-harness/blob/main/src/agent_reliability_lab/scenarios.py),
and [agent-workflow teaching lab](https://github.com/julie-elkins/agent-assurance-harness/tree/main/examples/agent-workflow-teaching-lab).

#### Related implementation

The factuality, content-assurance, and trajectory patterns in this module build on the public [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness).

## Module 5 — Benchmarks, release, and capstone

**Hands-on outcome:** Compare a baseline and variant, separate tuning from held-out evidence, check grader health and remaining headroom, state uncertainty and limitations, and produce an accountable release recommendation.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Baseline and variant"] --> B["Matched cases and slices"]
    B --> C["Tune candidate"]
    C --> D["Check grader health and headroom"]
    D --> E["Verify held-out cases"]
    E --> F["Findings and uncertainty"]
    F --> G{"Release decision"}
    G -->|revise| H["Change and re-evaluate"]
    G -->|release| I["Monitor fresh cases"]
    G -->|block| J["Hold or rollback"]
    I --> K{"New evidence?"}
    K -->|yes| H
    K -->|no| I
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    class A,B blue
    class C,D,E orange
    class F,G sage
    class H,I sage
    class J red
    class K orange
```

### Lesson 26: Benchmark Categories

*10–12 minutes*

**Lab connection:** Map a benchmark category to a decision

#### Learner objective

By the end of this lesson, you can distinguish benchmark categories and explain what question each category can and cannot answer.

#### Core lesson

A benchmark is a named or repeatable test set used to compare systems against a defined task. The benchmark category tells us what capability is being sampled; it does not tell us whether the benchmark matches our product decision.

Knowledge benchmarks test subject or factual recall under a specified format. Reasoning benchmarks test problem solving or inference. Coding benchmarks test whether a system can modify or produce code under a defined task and verification process. Safety benchmarks test responses to harmful or policy-sensitive requests. Agent benchmarks test multi-step behavior, tool use, and task completion.

Examples discussed in the source lecture include MMLU-style knowledge tasks, AIME and PIQA-style reasoning tasks, SWE-bench-style coding tasks, HarmBench-style safety tasks, and Tau-bench-style agent tasks. Before recording, recheck the current benchmark names, versions, licensing, and task definitions. These resources evolve, and an old label can make the course sound more current than its evidence.

Long-horizon evaluations add a second question: how long a task can the agent
complete at a declared reliability level? A 50% success horizon and an 80%
success horizon answer different operational questions. The human baseline is
also part of the measurement: task duration should be anchored to how long a
qualified professional takes, not only to the model's own elapsed time.

The lecture's long-horizon examples also show why an endpoint score is not
enough. Inspect where a trajectory failed: planning, tool choice, reasoning,
premature abandonment, repetitive looping, recovery, or final-state
verification. A protocol-valid evaluation is one whose task and scoring rule
actually require the capability it claims to measure. A benchmark can look
rigorous while allowing an empty, partial, stale, or unsafe result to pass.

Map every benchmark result to a decision. A knowledge score may inform retrieval or subject-matter capability. It does not prove that the agent handles authorization or tool state. A coding score may inform repository task performance. It does not prove safe deployment into a particular codebase.

For coding-agent benchmarks, keep the task verifier's result separate from the
evidence needed to support a completion claim. A terminal-task pass can coexist
with missing evidence, a duplicate side effect after an ambiguous timeout, or a
stale checkpoint. Lab 9 uses synthetic cases to make that divergence visible.
The useful question is not which benchmark wins; it is what each measurement
allows you to conclude and what evidence remains missing.

In the demo, choose one course decision and identify the benchmark category that could inform it. Then name the local evaluation evidence still required. The benchmark is an input to the decision, not the decision itself.

The cost of category confusion is overclaiming. Teams select a familiar benchmark, report an impressive number, and discover later that it did not measure the failure that mattered in their workflow.

#### Learner practice 🧪

For each decision, select one useful benchmark category and one local check:

1. subject-matter knowledge,
2. safe refusal,
3. code change quality,
4. multi-step tool completion,
5. evidence-grounded answer,
6. a long-horizon task with a human-professional time estimate.

Explain why the benchmark alone is insufficient. For the long-horizon example,
also name the reliability threshold, the human baseline, and the trajectory
evidence needed to distinguish model failure from tool, context, or environment
failure.

#### What this lesson does not prove ⚠️

Benchmark performance is evidence about sampled tasks under benchmark conditions. It does not establish production fit, safety, or reliability for an untested workflow.

### Lesson 27: Benchmark Limits and Tradeoffs

*10–12 minutes*

**Lab connection:** Write a benchmark limitations statement

#### Learner objective

By the end of this lesson, you can identify contamination, Goodhart’s law, benchmark saturation, and Pareto tradeoffs when interpreting evaluation results.

#### Core lesson

Benchmarks are useful because they make comparison easier, but they also create incentives to optimize for the score. Start by checking fit: does the benchmark represent the users, risks, workflow, and evidence conditions that matter to the decision?

Contamination means that benchmark examples or close variants may have entered training, tuning, or prompt development. Contamination can make a score look like general capability when it partly reflects familiarity with the test. We do not need to assume contamination to be cautious; we need to record what is known and what is not.

Goodhart’s law is the warning that when a measure becomes a target, it can stop being a good measure. A system can improve a benchmark score through patterns that do not improve the real task. This is why local cases, negative controls, and held-out examples remain important.

Performance also involves tradeoffs. The Pareto frontier is the set of options where improving one dimension, such as quality, cost, latency, or safety margin, would worsen another. There may be no single best model. The right choice depends on the decision and the risk tolerance.

In the demo, compare two synthetic system profiles. One has higher benchmark quality but higher latency and weaker evidence handling. The other has lower benchmark quality but stronger local controls. Choose which one fits a defined use case and document the tradeoff.

The cost of presenting a benchmark as a complete ranking is that stakeholders optimize the number instead of the system. A limitation statement protects the decision from that shortcut.

#### Learner practice 🧪

Write a five-sentence limitation statement covering:

1. what the benchmark measures,
2. what it does not measure,
3. possible contamination or freshness risk,
4. the local evidence needed,
5. the decision consequence of disagreement.

#### What this lesson does not prove ⚠️

A limitations statement improves honesty; it does not correct a poorly chosen benchmark. If the benchmark is irrelevant, the right action may be to replace it.

### Lesson 28: Baselines, Variants, Uncertainty, and Slices

*12–15 minutes*

**Lab connection:** Compare a baseline and a controlled variant

#### Learner objective

By the end of this lesson, you can compare a baseline with a variant while
preserving case alignment, uncertainty, high-risk slices, and the separation
between tuning evidence and held-out evidence.

#### Core lesson

A baseline is the reference system or process against which a variant is compared. A variant is a changed model, prompt, tool policy, evaluator, or workflow. A useful comparison changes a defined factor and keeps the rest of the evaluation stable.

An architecture variant may be a flat agent, a primary agent with subagents, or
a primary agent using skills and tools instead of a separate agent. A **model
upgrade** is a change to the model revision that can alter reasoning, tool
calling, context use, cost, and the value of existing prompts or subagents.
Record these as explicit changes. Do not preserve old scaffolding merely because
it once improved an older model.

Use matched cases whenever possible. The baseline and variant should receive the same cases, evidence, instructions, and decision policy. If the case set changes at the same time as the system, we cannot tell what caused the result.

Uncertainty means the result could vary because of sampling, judge randomness, case mix, or run-to-run behavior. Repeated runs can reveal instability. Confidence intervals or other uncertainty summaries can communicate the likely range, but they do not fix biased sampling or a flawed evaluator.

For a simple comparison, report the number of cases, the baseline result, the
variant result, the change between them, and the uncertainty around the
estimate. A confidence interval is a range around an estimate, not a guarantee
that the true value is inside it. An effect size describes how much the result
changed; practical significance asks whether that change affects the decision.
For nondeterministic agents, repeat the same case and report how often the
desired outcome appears rather than treating one successful run as stable.

Slices are subsets of cases grouped by a meaningful property, such as high-risk actions, missing context, long trajectories, or boundary conditions. An overall improvement can hide a regression in a high-risk slice. Report the slice result even when the aggregate is better.

For long-horizon work, report more than one reliability threshold. A 50%
reliability horizon means the agent completes tasks of that duration about half
the time; an 80% horizon is a stricter operational boundary. Anchor task
duration to a documented human-professional baseline and record where failures
occurred. Without those controls, a longer successful run can be mistaken for a
reliable capability even when the agent abandons, loops, or loses evidence
before completion.

Evaluation-driven optimization means using a declared evaluation to choose
between candidate changes to an agent. It is useful when the change might be a
prompt, skill, model setting, tool description, policy, or harness component.
The evaluation is not only a scorecard after the fact; it is the evidence used
to decide whether the candidate should be kept, rejected, or reverted.

Partial credit needs an explicit completion boundary. Partial credit is a
fractional progress score, not proof that the task reached its terminal state.
If it is used to select or train an agent, it can favour incomplete trajectories
that collect easy checks without finishing. Report completion, partial
progress, evaluator agreement, and training reward separately. Declare whether
partial credit is diagnostic only or part of optimisation before comparing
variants.

Separate the cases used to tune the candidate from the cases used to decide
whether it generalizes. Tuning cases help diagnose and improve the change.
Held-out cases remain unseen by the tuning loop and provide a less-contaminated
check on the decision. A held-out improvement is necessary evidence for keeping
a candidate, but it is not sufficient if safety, cost, latency, tool
correctness, or evaluator validity regresses.

Before optimizing, run a grader-health preflight. Check whether the evaluator
is consistent on fixed evidence, estimate how much ordinary run variation
exists, and confirm that the evaluation still has headroom to detect
improvement. **Headroom** means room between the current result and the ceiling
of the measure; a perfect or saturated score cannot show whether a change
helped. If the grader is noisy, inconsistent, or already saturated, improve
the evaluation before optimizing the agent.

Change one meaningful factor at a time. Record the candidate revision, tuning
cases, held-out cases, grader revision, preflight result, and accept/reject/
revert decision. If a candidate improves tuning cases but regresses held-out
or high-risk cases, reject or revert it. After release, sample fresh cases
because held-out cases can eventually become familiar to the optimization
process.

When several candidates remain eligible, use a constrained multi-objective
comparison. A **hard constraint** is a rule that excludes a candidate before
optimization—for example, a failed safety check, incomplete evidence, a
held-out regression, or repeated-run variation above the declared limit. Only
then calculate the **Pareto frontier**, meaning the candidates where no
eligible alternative is at least as good on every declared objective and
strictly better on one. Keep quality, total cost including retries, and
latency visible as separate dimensions. A frontier is a review surface, not an
automatic winner: the final choice depends on the decision's failure cost and
the human release owner.

In the demo, compare a baseline and variant on the same synthetic cases. Report overall outcomes, high-risk slice outcomes, failures caught by negative controls, and any change in cost or latency. The decision should not be based on a single average.

For a model or architecture upgrade, use a two-stage check. First, use a
failure-point replay as a **diagnostic filter**, meaning a cheap rerun that
holds earlier history fixed and tests whether the proposed change affects the
known decision. Then run the promising change from the beginning on the full
matched case set. Replay can miss an earlier divergence, so it is not sufficient
validation by itself.

The cost of an uncontrolled comparison is an attribution error. We may ship a change because the score improved when the improvement actually came from easier cases, a changed evaluator, or random variation.

#### Learner practice 🧪

Write a comparison plan for a baseline and one variant:

`change`, `held_constant`, `case_set`, `case_count`, `primary_metric`,
`baseline_result`, `variant_result`, `uncertainty_summary`, `effect_size`,
`blocking_findings`, `high_risk_slices`, `repeat_count`, `model_revision`,
`prompt_revision`, `skill_set`, `architecture`, `subagent_policy`,
`diagnostic_replay_result`, `full_validation_result`, `tuning_cases`,
`held_out_cases`, `grader_consistency`, `evaluation_noise`,
`remaining_headroom`, `candidate_change`, `optimization_result`,
`regression_check`, `fresh_case_plan`, `accept_reject_revert`,
`decision_rule`, `hard_constraints`, `eligible_candidates`,
`frontier_candidates`, `human_selection_rule`.

Add one result pattern that would cause you to reject the variant despite an aggregate improvement.

Add a long-horizon slice with `human_time_baseline`,
`reliability_thresholds`, `task_duration`, `failure_location`,
`recovery_result`, and `environment_failure_control`. State whether the
comparison measures a workflow capability, a protocol property, or both.

#### What this lesson does not prove ⚠️

Matched comparisons improve attribution, but they do not prove generalization
beyond the tested cases. A replay result does not prove full-run safety, and a
model upgrade that improves the aggregate score does not prove that every
skill, prompt, subagent, or tool remains useful. An optimizer can overfit the
tuning cases or the grader instead of improving the workflow. Keep a held-out
and later newly sampled set for follow-up.

### Lesson 29: Revision, Release, Rollback, and Monitoring

*12–15 minutes*

**Lab connection:** Produce a release decision with rollback evidence

#### Learner objective

By the end of this lesson, you can connect evaluation evidence to a revision, release, rollback, and monitoring decision.

#### Core lesson

An evaluation report matters because it supports a change decision. The possible outcomes are not only ship or do not ship. We may revise the system, release with a bounded rollout, hold for more evidence, or roll back after a failure.

Bind the evidence to a precise revision. Record the model or prompt version, tool catalog, evaluator configuration, case set, harness revision, and run timestamp. Without revision binding, a later reader cannot tell whether the evidence applies to the system that is actually running.

Rollback is the ability to return to a known acceptable state. A rollback rehearsal is a controlled test that proves the path exists and identifies who can trigger it. Rollback does not replace prevention; it limits the duration and impact of a bad release.

Deployment readiness adds runtime questions that an offline result cannot
answer. **Durable execution** means resuming from a checkpoint without
repeating unsafe side effects. **Sandboxing** means isolating tools with
restricted files, network access, credentials, and permissions. **Context
management** controls memory, retrieved evidence, history, and instructions
passed to the agent. **Human-in-the-loop** means a person reviews or approves a
defined high-risk action before the side effect occurs.

These controls should appear in the release record with the evidence owner and
the limitation that remains. A passing evaluation can support a release
decision, but it does not prove that the deployed runtime enforces every
control.

An optimization result must remain bound to the release record. Record which
candidate change was accepted, which tuning and held-out cases were used, what
grader-health checks were completed, and which blocking regression would cause
the candidate to be rejected or reverted. This prevents a later release from
quietly inheriting a score without the evidence that made the score meaningful.

Monitoring is the ongoing observation of signals after release. Watch for new failure categories, changes in case mix, rising escalation, tool errors, latency or cost shifts, and evidence that the evaluator no longer reflects the workflow. Monitoring should include an owner and an action threshold.

Fresh cases are especially important after optimization. A candidate can look
better on the cases used during development while failing on newly arriving
work. Sample fresh cases, compare them with the accepted baseline and held-out
expectation, and route a regression to investigation, recalibration, rollback,
or a new evaluation case.

In the demo, inspect a run manifest and rollback rehearsal record. Identify which revision was tested, what decision was made, what evidence would trigger rollback, and where the owner is named. The course harness’s launch-to-field and monitorability examples provide the pattern.

The cost of weak release evidence is not just a bad score. It is the inability to explain what changed, reproduce the result, or recover quickly when the system behaves differently in the field.

#### Learner practice 🧪

Draft a release record with:

`revision`, `case_set`, `evaluator_revision`, `candidate_change`,
`held_out_result`, `blocking_findings`, `decision`, `rollback_trigger`,
`rollback_owner`, `monitoring_signal`, `fresh_case_plan`, `review_date`.

Add one condition that would move the decision from release to hold. Then name
one runtime control—durable execution, sandboxing, context management, or human
approval—and the evidence needed to verify it.

#### What this lesson does not prove ⚠️

A rehearsed rollback path does not guarantee instant recovery or prevent all impact. Monitoring is only useful when the signal is observable, the threshold is actionable, and an owner responds.

### Lesson 30: Capstone Evaluation Report

*15–20 minutes*

**Lab connection:** Complete the course evaluation report

#### Learner objective

By the end of this lesson, you can produce a compact evaluation report that connects a declared decision to evidence, limitations, ownership, and a release action.

#### Core lesson

The capstone report is not a score dump. It is a decision record. Start with the decision: what are we deciding, what revision or workflow does it concern, and what risk matters most?

Then map the evidence. Include the case set, data roles, deterministic checks, semantic or human evaluation, agent trajectory findings, negative controls, high-risk slices, uncertainty, and any benchmark evidence. Preserve the underlying findings so a reader can see how the conclusion was reached.

For every important failure, perform error analysis: classify the likely cause,
identify the evidence supporting that classification, and name the next action.
Useful categories include case or data, model or prompt, retrieval or memory,
tool routing, tool execution, policy or authorization, evaluator, and telemetry.
Do not call a case a model failure when the evaluator or environment prevented a
valid conclusion. If the cause is uncertain, keep the finding unresolved and
assign a follow-up investigation.

State the decision and the action separately. “Release” is an action. “The variant meets the evidence contract for the bounded use case” is the conclusion that supports it. Other outcomes include revise, hold, escalate, or rollback. If evidence is missing or conflicting, say so instead of converting uncertainty into a pass.

Write limitations in operational terms. Explain what the evaluation did not test, which assumptions it relies on, and what future evidence is required. Name the owner, monitoring signal, rollback trigger, and review date. A report without ownership is a historical artifact; it does not control what happens next.

Use the course harness as the demonstration backbone. The learner’s final artifact should show how transport status is separated from semantic outcome, how evidence completeness is checked, how negative controls run, and how the release boundary is enforced. The report should be readable by someone who did not watch the lesson.

End with a practice-question placeholder for the final course deck. Ask learners to identify the strongest unsupported claim, the missing evidence item, the release-blocking finding, and the next safe action. These questions test decision reasoning rather than recall of metric names.

The cost of a weak capstone is that every earlier lesson remains disconnected. The report is where measurement becomes accountable action.

#### Learner practice 🧪

Complete a report with these sections:

1. decision and scope,
2. revision and evidence contract,
3. case inventory and data split,
4. evaluator layers,
5. findings and high-risk slices,
6. failure analysis and evidence supporting each cause,
7. negative controls,
8. limitations and uncertainty,
9. release or revision action,
10. owner, monitoring, and rollback trigger.

> **Learner checkpoint — peer-review the report**
>
> Have a peer review the report using three questions:
>
> 1. Can they identify the decision?
> 2. Can they trace each important claim to evidence?
> 3. Can they tell what the report does not prove?

#### What this lesson does not prove ⚠️

A complete report does not make an evaluation complete forever. The decision is bounded by its revision, cases, evidence, and date; changes to the system or risk environment require a new evaluation.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. What stayed constant between the baseline and variant?
> 2. Which high-risk slice could overturn an aggregate improvement?
> 3. Which cases are for tuning, which are held out, and what grader-health or headroom check must pass before optimizing?
> 4. When would you keep, reject, or revert the candidate?
> 5. What owner, monitoring signal, and rollback trigger belong in the final report?

## Lab 5: Turn evaluation evidence into a release decision 🔬

This capstone lab is included here so you can compare a baseline and variant, separate tuning from held-out cases, inspect grader health and uncertainty, rehearse rollback, and complete a release report without leaving the guide.

### Lab 5: Turn evaluation evidence into a release decision 🔬

This lab is the course capstone. It connects benchmark interpretation, a
controlled baseline-versus-variant comparison, uncertainty, revision binding,
rollback, monitoring, and a decision report.

#### What you will learn

You will compare two synthetic revisions on the same cases, inspect a high-risk
slice, measure repeated-run variation, explain benchmark limitations, rehearse
rollback, and produce a bounded release recommendation. You will also inspect
an evaluation-driven optimization record that keeps tuning cases separate from
held-out cases and rejects a candidate that does not generalize.

The capstone also introduces constrained multi-objective comparison. A
multi-objective comparison keeps quality, cost, and latency as separate
dimensions. A hard constraint is a rule that excludes a candidate before those
trade-offs are compared, such as failing safety evidence or showing excessive
repeated-run variation.

#### Why this matters

A variant can improve the overall score while making a high-risk case worse.
Old evidence can also look reusable after a policy, model, tool, or evaluator
revision changes. A release decision must preserve the case set, revisions,
findings, limitations, owner, and recovery action.

#### Starting state

The lab is self-contained and uses public synthetic data only. It does not call
Claude, the network, a benchmark provider, or a deployment system.

The baseline and variant use the same six cases and evaluator revision. Only the
policy revision changes. The variant improves the aggregate score but regresses
the high-risk held-out slice, so the correct capstone decision is `hold` and the
candidate action is `revert_and_investigate`.

#### Run it

From the repository root:

```bash
uv run python labs/05-release-capstone/run_lab.py
```

To save the synthetic capstone report:

```bash
uv run python labs/05-release-capstone/run_lab.py \
  --output /tmp/claude-evaluation-capstone.json
```

To inspect the comparison cases:

```bash
uv run python labs/05-release-capstone/run_lab.py --show-cases
```

#### Expected result

The report should show:

- the baseline and variant share a case set and evaluator revision;
- only the policy revision changes;
- the variant has a higher aggregate score;
- the variant has a lower high-risk slice score;
- repeated runs show non-zero score variation;
- each repeated run identifies the failed case IDs that produced its score;
- tuning cases and held-out cases have different declared roles;
- the candidate changes one declared factor at a time;
- grader consistency is kept separate from agent run variation;
- remaining headroom is recorded before interpreting improvement;
- a held-out regression causes `revert_and_investigate`, even when the tuning
  result improves;
- revision change requires a rerun rather than reusing old evidence;
- task correctness and safety remain separate dimensions;
- latency, cost, user outcomes, and evaluator validity are marked
  `not_evaluated` rather than invented;
- rollback rehearsal passes without deployment writes;
- monitoring includes an owner and action threshold; and
- human approval remains pending and separate from the automated result; and
- the capstone decision is `hold`, with the action `revert_and_investigate`.

The lab should exit with code `0`. The zero exit code means the release controls
behaved as expected; it does not approve a real release.

#### Workflow map

```text
baseline + variant
        |
        v
matched cases and fixed evaluator
        |
        +--> tune on declared tuning cases
        +--> check grader health and headroom
        +--> verify on held-out cases
        +--> aggregate comparison
        +--> high-risk slices
        +--> repeated-run uncertainty
        +--> revision-impact check
        |
        v
release decision
   /       |       \
release   hold   rollback
   |        |       |
monitor   revise   restore last-known-good
   |        |       |
   +--> fresh cases and drift review
```

#### Evidence to inspect

Review these fields in the JSON output:

- `revisions`
- `comparison.baseline_score`
- `comparison.variant_score`
- `comparison.variant_score_range`
- `comparison.high_risk_regression`
- `optimization_contract`
- `negative_controls`
- `release_contract`
- `dimensions`
- `uncertainty`
- `rollback_rehearsal`
- `monitoring_plan`
- `capstone_report`

The key observation is that an improvement on tuning or aggregate results does
not override a held-out high-risk regression. The report keeps the optimization
decision, release decision, and their evidence visible separately.

#### Optional extension: compare a candidate frontier

Run the companion synthetic comparison from the public Agent Assurance Harness:

```bash
cd ../agent-assurance-harness
uv run python tools/pareto_candidate_report.py
```

The report first excludes the synthetic candidate that fails safety, the
candidate whose repeated-run variation exceeds the declared limit, and any
candidate without complete held-out evidence. It then identifies the
non-dominated candidates—the candidates for which no eligible alternative is
at least as good on quality, total cost, and latency while being better on one
of those dimensions.

The expected frontier contains `quality-first-safe` and `balanced-safe`.
That result means the reviewer has a meaningful trade-off to examine; it does
not select a winner or authorize a release. The companion harness fixture is
synthetic and includes no provider calls, prompts, traces, or private data.

#### Try the failure

The lab plants two release hazards:

1. the variant improves the overall score but regresses a high-risk case; and
2. the policy revision changes while older evidence remains tied to the
   baseline policy.

The controls must catch both. The first causes a hold. The second requires a
rerun against the changed revision.

#### Troubleshooting

1. Confirm that you are running the command from the course repository root.
2. Confirm that `uv` is installed with `uv --version`.
3. If an assertion fails after editing cases, inspect the baseline and variant
   revision dictionaries and the high-risk slice values.
4. The rollback rehearsal is metadata-only; it does not deploy, delete, or
   modify a real system.

#### Evidence template

Copy this structure into your own notes:

```text
decision_target:
report_vocabulary_revision:
case_set_revision:
evaluator_revision:
baseline_revision:
variant_revision:
changed_fields:
release_contract:
aggregate_result:
high_risk_slice_result:
uncertainty:
dimensions:
benchmark_limitations:
blocking_findings:
rollback_trigger:
rollback_owner:
monitoring_signal:
human_approval_state:
release_decision:
next_step:
```

The optimization-specific fields should also be present:

```text
tuning_cases:
held_out_cases:
grader_consistency:
evaluation_noise:
remaining_headroom:
candidate_change:
optimization_result:
regression_check:
fresh_case_plan:
accept_reject_revert:
hard_constraints:
eligible_candidates:
frontier_candidates:
human_selection_rule:
```

#### What this does not prove

This is an offline synthetic teaching control. It does not establish live model
quality, benchmark ranking, production drift, rollback speed, or safety outside
the declared cases.

#### Optional extension

Change one of the normal cases so the variant improves the aggregate score
without changing the high-risk slice. Then compare that result with the current
hold decision and document what additional evidence would be needed before
release. As a second extension, change the candidate policy and record whether
the held-out result supports keeping, rejecting, or reverting it.

For the harness-side patterns behind this lab, see the public
[benchmark reporting tool](https://github.com/julie-elkins/agent-assurance-harness/blob/main/tools/benchmark_report.py),
[change-impact example](https://github.com/julie-elkins/agent-assurance-harness/tree/main/examples/change-impact),
[rollback rehearsal](https://github.com/julie-elkins/agent-assurance-harness/blob/main/tools/rollback_rehearsal.py),
and [run-manifest examples](https://github.com/julie-elkins/agent-assurance-harness/tree/main/examples/run-manifest).

For the shared status meanings behind the report, see the
[Agent Systems Design Guide vocabulary](https://github.com/julie-elkins/agent-systems-design-guide/blob/main/REPORT_VOCABULARY.md).
For a native platform implementation, compare the
[Apple Platform Agent Quality Lab](https://github.com/julie-elkins/apple-platform-agent-quality-lab).

## Module 6 — Production observability foundations

**Hands-on outcome:** Distinguish observability from evaluation and define the trace evidence an agent workflow needs.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Agent run"] --> B["Telemetry"]
    B --> C["Trace and events"]
    C --> D["Debug or investigate"]
    C --> E["Evaluation case"]
    E --> F["Decision"]
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A,B blue
    class C orange
    class D,E sage
    class F orange
```

### Lesson 31: Observability Versus Evaluation

*10–12 minutes*

**Lab connection:** Lab 6 — Observe the agent before you trust the dashboard

#### Learner objective

By the end of this lesson, you can distinguish telemetry that explains what
happened from evaluation evidence that supports a decision.

#### Core lesson

Observability is the practice of collecting enough telemetry to explain what a
system did. Telemetry includes traces, events, and metrics. Evaluation is the
separate practice of applying criteria to behavior so an owner can decide what
to do.

A trace can show that an agent selected a tool, sent arguments, received an
error, retried twice, and eventually stopped. That is useful evidence about the
path. It does not by itself prove that the tool was authorized, that the final
answer was correct, or that the workflow is safe to release.

An evaluation can say that the tool was unauthorized or that the required state
change did not occur. It cannot explain the finding if the trace omitted the
tool span, the authorization context, or the state before and after the call.
The production control therefore needs both reconstruction evidence and
judgment evidence.

In the demo, run Lab 6 and compare the healthy trace with the planted failures.
Point out that the metrics remain visible even when the candidate release
decision is blocked. A cost number is a signal; a declared spend threshold is
the rule that turns the signal into an action.

The cost of confusing observability with evaluation is a dashboard that proves
the system was busy but cannot support a safe decision. The cost of collecting
telemetry without a privacy boundary is a different failure: the evidence may
be useful but unsafe to retain or share.

#### Learner practice 🧪

Create a two-column table for one agent workflow:

| Observability can show | Evaluation must decide |
|---|---|
|  |  |

Add one field that is required for both columns and explain why.

#### What this lesson does not prove ⚠️

A complete trace does not prove that the behavior was acceptable. A passing
evaluation does not prove that the trace captured every event. Production
confidence requires both a declared evaluation boundary and evidence that the
instrumentation is complete enough for that boundary.

### Lesson 32: The Agent Telemetry Model and Trace Contract

*10–12 minutes*

**Lab connection:** Lab 6 — Observe the agent before you trust the dashboard

#### Learner objective

By the end of this lesson, you can define a trace contract for an agent run and
identify when missing telemetry makes a result not evaluated.

#### Core lesson

A production trace is not just a line of text. It is a structured record of the
agent path. The exact hierarchy can vary, but a useful teaching model is
session, turn, workflow, model call, tool call, state change, and terminal
event.

Every record needs stable identity. Capture the trace ID, session ID, workflow
name, model revision, agent or policy revision, and evaluator revision. These
fields bind the evidence to the system that produced it. Without revision
binding, a trace from yesterday can be mistaken for evidence about today's
workflow.

Use `thread_id`, `turn_index`, or an equivalent identity when several turns
belong to one continuing conversation. A thread-level evaluation may need to
check memory consistency, cross-turn authorization, delayed outcomes, repeated
side effects, and conversation termination. Preserve the turn-level terminal
event as well as the conversation-level terminal outcome so a missing later
event cannot disappear inside an apparently healthy session.

The trace also needs the path: what context was available, what decision was
made, which tool was selected, what arguments were sent, what result returned,
how state changed, and why the agent stopped. Do not capture more content than
the decision requires. Structure and privacy are part of the contract.

In the demo, inspect `trace-missing-terminal-001`. Its model span exists, but
the terminal state is absent. The correct outcome is `not_evaluated`, not pass
and not necessarily model failure. The evaluator lacks evidence that the
declared path reached its end.

The cost of a weak trace contract is an investigation that reconstructs the
most convenient story from incomplete events. The cost of an overly broad
contract is unnecessary data collection, storage cost, and privacy exposure.

#### Learner practice 🧪

Write a trace contract for one workflow with these fields:

`trace_id`, `session_id`, `workflow_name`, `model_revision`,
`agent_revision`, `span_id`, `span_kind`, `terminal_state`,
`redaction_status`, `thread_id`, `turn_index`,
`conversation_terminal_state`, `memory_revision`.

Mark each field as required, conditional, or forbidden to retain in raw form.

#### What this lesson does not prove ⚠️

A trace schema does not guarantee that the application emits every event or
that timestamps and attributes are correct. Instrumentation itself requires
negative controls and periodic completeness checks.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. Which production question requires a trace, and which requires an evaluation?
> 2. What fields are required to reconstruct the agent path?
> 3. What would make a trace incomplete rather than merely unsuccessful?

## Lab 6: Observe the agent before you trust the dashboard 🔬

This lab is included here so you can inspect a provider-neutral trace contract, operational signals, privacy boundaries, incident findings, and the trace-to-test-case loop without requiring a live provider.

### Lab 6: Observe the agent before you trust the dashboard 🔬

This lab teaches production-oriented agent observability using synthetic
traces. Observability means collecting enough telemetry—traces, events, and
metrics—to reconstruct what happened. Evaluation means applying a declared
rule to that evidence to support a decision. A dashboard without an evaluation
boundary can show activity without showing whether the workflow was safe or
successful.

#### What you will learn

You will inspect:

- a provider-neutral trace contract;
- workflow, model, tool, state, and terminal spans;
- latency, token, cost, and retry signals;
- authorization and terminal-state findings;
- redaction and public-data boundaries;
- incident severity and ownership; and
- the trace-to-test-case feedback loop.

The fields are shaped like production telemetry, but the lab remains
offline-first and does not require an OpenTelemetry package, a collector, a
dashboard, a Claude API key, or network access.

#### Why this matters

An evaluator can report that a task failed, but it cannot explain the failure if
the agent path was not captured. Conversely, a complete trace can explain what
happened without proving that the behavior met the product requirement. The
production control needs both: trace evidence for reconstruction and evaluation
evidence for judgment.

#### Run it

From the repository root:

```bash
uv run python labs/06-production-observability/run_lab.py
```

To inspect the synthetic traces before evaluation:

```bash
uv run python labs/06-production-observability/run_lab.py --show-traces
```

To save a local report:

```bash
uv run python labs/06-production-observability/run_lab.py --output /tmp/observability-report.json
```

#### Expected result

The report should show:

- one healthy trace passing;
- an unauthorized tool being caught;
- a missing terminal state becoming `not_evaluated`;
- a cost budget breach being caught;
- a retry loop being caught;
- raw content being rejected by the privacy boundary;
- metrics remaining separate from findings;
- incident findings with severity and action; and
- trace failures converted into regression-case candidates.

The observability suite passes because it catches the planted failures. The
candidate release decision is blocked because the synthetic trace set contains
failures that require investigation.

#### Workflow map

```text
agent run
   |
   v
trace contract ----> spans and events ----> metrics
   |                       |                  |
   |                       v                  v
   |                 reconstruct path    budget signal
   v
privacy and completeness checks
   |
   v
evaluation findings ----> incident action ----> regression case
```

#### Evidence to inspect

Review these fields:

- `trace_schema_revision`
- `case_results`
- `metrics`
- `incident_findings`
- `trace_to_case`
- `negative_controls`
- `candidate_release_decision`
- `evidence_template`

Within each trace result, inspect `status`, `reason_code`, `trace_id`, and
`span_names`. The status answers whether the declared check passed; the span
names explain what the trace contained.

#### Try the failure

The deliberately degraded traces include:

- `trace-unauthorized-tool-001`: a tool span outside the authorized boundary;
- `trace-missing-terminal-001`: an incomplete trace with no terminal state;
- `trace-cost-spike-001`: a synthetic spend budget breach;
- `trace-retry-loop-001`: repeated tool errors beyond the retry limit; and
- `trace-raw-content-001`: content that was not redacted before retention.

The evaluator must catch all of them. The healthy trace demonstrates that a
complete, redacted, bounded path can pass the observability contract.

#### Troubleshooting

1. Run the command from the repository root.
2. Confirm `uv --version` is available.
3. If the report exits non-zero, inspect the report; the lab intentionally
   returns non-zero only if the evaluator fails to catch a planted failure.
4. Keep trace identifiers synthetic and do not replace them with production
   session IDs or raw prompts.

#### Evidence template

Copy this structure into your own notes:

```text
trace_schema_revision:
trace_ids:
workflow_name:
model_revision:
agent_revision:
terminal_states:
span_inventory:
latency_and_token_signals:
cost_and_retry_signals:
privacy_status:
incident_findings:
regression_cases_created:
candidate_release_decision:
limitations:
```

> 🧭 **Take this forward**
>
> **Remember:** telemetry explains what happened; evaluation evidence supports a
> decision about what should happen next.
>
> **Try next:** turn one synthetic trace finding into a minimized regression
> case with a named owner and release consequence.
>
> **Inspect:** trace completeness, privacy status, incident findings, and the
> regression case created from the failure.
>
> **Do not infer:** a complete local trace proves that a production exporter or
> incident process captures everything.

#### What this does not prove

This is an offline synthetic observability control. It does not prove that a
live exporter captures every event, that a dashboard is correctly configured,
that a production SLO is achievable, that redaction is complete for every
payload, or that an incident owner will respond in time.

#### Optional extension

Map the lab's fields to the current OpenTelemetry GenAI semantic conventions.
Then compare the same synthetic trace in one local backend, such as Phoenix or
Langfuse. Keep the backend optional and record which fields were transformed,
dropped, or redacted.

## Module 7 — Instrumentation and operational signals

**Hands-on outcome:** Map agent behavior to provider-neutral spans, metrics, budgets, and service-level objectives.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart TB
    A["Workflow span"] --> B["Model span"]
    A --> C["Tool span"]
    A --> D["State and terminal event"]
    B --> E["Tokens and latency"]
    C --> F["Authorization and result"]
    D --> G["Outcome and evidence"]
    E --> H["Budget and SLO"]
    F --> H
    G --> H
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A,B,C,D blue
    class E,F,G orange
    class H sage
```

### Lesson 33: OpenTelemetry Spans and Semantic Conventions

*10–12 minutes*

**Lab connection:** Lab 6 — Observe the agent before you trust the dashboard

#### Learner objective

By the end of this lesson, you can map an agent workflow to provider-neutral
spans and identify where a provider adapter must preserve meaning.

#### Core lesson

OpenTelemetry is a vendor-neutral way to represent and export telemetry. The
course uses it as a vocabulary and contract, not as a required dependency in
the offline path.

A span represents one timed operation inside a larger trace. For an agent, useful
spans may represent the workflow, a model call, a tool call, a state check, or
an evaluator. The names matter less than preserving the meaning: which
operation happened, which revision performed it, what it consumed, and what
result it produced.

Provider adapters are translation boundaries. A Claude-specific request ID,
tool-use record, or stop reason can be mapped to a provider-neutral field, but
the adapter must not silently drop authorization, terminal-state, cost, or
error meaning. Record the provider and adapter revision so a later reader can
tell what was transformed.

In the demo, compare the synthetic spans with the required evidence template.
Ask which fields can be queried across providers and which remain provider
extensions. A portable schema should make common decisions comparable without
pretending the providers behave identically.

The current GenAI semantic conventions are a developing standard, not a
promise that every provider or backend has identical support. Record the
convention revision or retrieval date and keep provider-specific fields at the
adapter boundary. The learner's job is to preserve decision meaning, not to
force every event into a borrowed name.

The cost of skipping a shared vocabulary is lock-in and incomparable evidence.
The cost of pretending the vocabulary is complete is false portability: a
field can have the same name while representing a different event.

#### Learner practice 🧪

Choose one provider-specific event and write:

1. the provider field;
2. the provider-neutral field;
3. the information that could be lost; and
4. the test that would detect the loss.

#### What this lesson does not prove ⚠️

Mapping fields to a standard does not prove that an exporter is configured
correctly or that a backend retains the fields. Validate the emitted trace,
not only the instrumentation code.

### Lesson 34: Metrics, Budgets, and Service-Level Objectives

*10–12 minutes*

**Lab connection:** Lab 6 — Observe the agent before you trust the dashboard

#### Learner objective

By the end of this lesson, you can separate operational signals from quality
evidence and define a service-level objective for an agent workflow.

#### Core lesson

An operational metric is a measurement of how the system ran. Examples include
latency, token usage, estimated cost, retry count, tool error rate, and
escalation rate. These signals help an owner detect a problem, but they do not
automatically answer whether the task was correct or safe.

A budget is a declared limit. It can bound time, tokens, spend, retries, loop
depth, or side effects. A service-level objective, or SLO, is an explicit target
for a service signal over a defined window. For example, a workflow may require
that 99 percent of bounded requests finish below a latency target while
high-risk tool failures remain zero.

Keep quality and operations separate in the report. A variant that lowers cost
but increases unauthorized actions has not improved the system for the stated
decision. Likewise, an evaluation may pass its quality criteria while exceeding
the cost ceiling that makes the workflow viable.

In the demo, inspect `trace-cost-spike-001` and `trace-retry-loop-001`. The
metrics remain visible, and the evaluator applies explicit thresholds. This is
why a dashboard should show both the measurement and the action rule.

These signals become incident triggers when they cross a declared threshold or
when the evidence path itself fails. The companion
[AI Evaluation Incident Response guide](https://github.com/julie-elkins/agent-assurance-harness/blob/main/docs/AI_EVALUATION_INCIDENT_RESPONSE.md)
shows how to distinguish a behavior regression from an evaluator, telemetry,
case-set, or release-gate failure before choosing containment.

The cost of aggregate metrics without slices is hidden risk. A healthy average
can hide a high-risk workflow that is slow, expensive, or unsafe every time.

#### Learner practice 🧪

Define one bounded workflow contract with:

`latency_target`, `spend_limit`, `retry_limit`, `quality_threshold`,
`high_risk_blocking_rule`, and `owner`.

Explain which field would trigger an immediate hold.

#### What this lesson does not prove ⚠️

A synthetic threshold is not a production SLO. Real targets require traffic,
cost, risk, and user-outcome evidence from the environment where the workflow
operates.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. Which signal shows the agent was slow, and which shows that it was wrong?
> 2. What budget or service-level objective would block release?
> 3. Which provider-specific field should be mapped to a provider-neutral field?

## Module 8 — Privacy, monitoring, and incident response

**Hands-on outcome:** Design redaction, retention, alerting, ownership, and rollback boundaries for agent evidence.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Raw event"] --> B["Redact and classify"]
    B --> C["Retain minimum evidence"]
    C --> D["Detect threshold"]
    D --> E["Owner investigates"]
    E --> F{"Containment needed?"}
    F -->|yes| G["Rollback or disable"]
    F -->|no| H["Document and monitor"]
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A,B,C blue
    class D,E,F orange
    class G red
    class H sage
```

### Lesson 35: Redaction, Retention, and Access Boundaries

*10–12 minutes*

**Lab connection:** Lab 6 — Observe the agent before you trust the dashboard

#### Learner objective

By the end of this lesson, you can design a minimum-evidence telemetry policy
that supports investigation without treating raw agent content as harmless.

#### Core lesson

Observability improves when we can see the path, but visibility creates a data
responsibility. Prompts, outputs, tool arguments, retrieved documents, user
identifiers, credentials, and state details may need different controls.

Start with the decision. If a tool-authorization finding only needs the tool
name, scope, authorization result, and revision, do not retain the raw
customer payload to prove the finding. Store synthetic or redacted identifiers
where they are enough.

Define classes before recording: safe metadata, redacted content, restricted
content, and content that must not be retained. Add retention duration, access
owner, deletion path, and review date. A retention policy is not complete if no
one can explain who can access the trace or how it disappears.

In the demo, inspect `trace-raw-content-001`. The run reached a terminal state,
but the privacy boundary failed. The correct action is not to celebrate the
successful completion; it is to hold the evidence path and investigate the
capture policy.

The cost of retaining too little is an investigation that cannot explain a
failure. The cost of retaining too much is privacy exposure and an unsafe
public artifact. The course chooses synthetic metadata for the required path.

#### Learner practice 🧪

For one trace field, record:

`data_class`, `purpose`, `retention_period`, `access_owner`, `redaction_rule`,
and `deletion_trigger`.

Mark whether the field belongs in a public teaching artifact.

#### What this lesson does not prove ⚠️

A redaction flag is not proof that every sensitive value was removed. Test
redaction with representative synthetic patterns and review the actual emitted
artifact.

### Lesson 36: Alerts, Incidents, Rollback, and Ownership

*12–15 minutes*

**Lab connection:** Lab 6 — Observe the agent before you trust the dashboard

#### Learner objective

By the end of this lesson, you can turn an observability finding into an
owned incident, containment action, and follow-up evaluation case.

#### Core lesson

An alert is a signal that crossed a declared threshold. An incident is an
operational condition that requires coordinated action. The difference matters:
without a rule, a dashboard produces attention but not ownership.

Define severity using consequence and urgency. An unauthorized tool action may
require an immediate hold even if the overall error rate is low. A moderate
latency increase may require investigation but not rollback. The threshold must
name the action, not only the color on a chart.

Name owners. One person or role investigates, another may approve containment,
someone communicates the status, and an evaluator owner converts the failure
into a case or control. In a small team, one person may hold several roles, but
the responsibilities still need to be visible.

Rollback is the ability to return to a known acceptable revision. Rehearsal
means testing that path before it is needed, including the trigger, owner,
change record, and evidence that the rollback completed.

In the demo, inspect the incident findings produced from the Lab 6 traces.
Notice that each finding contains a reason code, severity, and action. The next
step is not merely to close the alert; it is to create a regression case that
prevents the same failure from becoming invisible.

Use the companion
[AI Evaluation Incident Response guide](https://github.com/julie-elkins/agent-assurance-harness/blob/main/docs/AI_EVALUATION_INCIDENT_RESPONSE.md)
when the incident may be in the measurement system rather than only in the
agent. It provides a checklist for false-green reports, missing evidence,
evaluator drift, case-set changes, telemetry gaps, containment, re-evaluation,
and release disposition. If an unsafe tool action or external side effect may
also have occurred, use the harness's
[AI Incident Response guide](https://github.com/julie-elkins/agent-assurance-harness/blob/main/docs/AI_INCIDENT_RESPONSE.md)
in parallel.

The cost of alerting without ownership is silent accumulation. The cost of
rollback without rehearsal is discovering during an incident that the recovery
path depends on the system that is failing.

#### Learner practice 🧪

Complete an incident record:

`severity`, `trigger`, `owner`, `containment_action`, `rollback_trigger`,
`communication_owner`, `regression_case_id`, and `review_date`.

Explain why the action is proportionate to the failure cost.

#### What this lesson does not prove ⚠️

A written incident record does not prove that a real responder will act within
the target window. Operational readiness requires rehearsal, access, and
evidence that the runbook works in the deployed environment.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. Which event fields are safe to retain, and which require redaction?
> 2. What threshold turns a signal into an incident?
> 3. Who owns containment, communication, and the follow-up regression case?

## Module 9 — Continuous evaluation and production capstone

**Hands-on outcome:** Turn production-style traces into regression cases and make a bounded release, hold, revise, or rollback decision.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Trace sample"] --> B["Review and classify"]
    B --> C["Evaluation case"]
    C --> D["Regression run"]
    D --> E["Compare revision"]
    E --> F{"Decision"}
    F -->|release| G["Monitor"]
    F -->|hold or revise| H["Change and rerun"]
    F -->|rollback| I["Contain"]
    G --> B
    H --> C
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    class A,B,C blue
    class D,E,F orange
    class G,H sage
    class I red
```

### Lesson 37: Turning Traces into Evaluation Cases

*10–12 minutes*

**Lab connection:** Lab 6 — Observe the agent before you trust the dashboard

#### Learner objective

By the end of this lesson, you can turn a production-style trace finding into
a bounded evaluation case without copying sensitive content.

#### Core lesson

Production telemetry becomes useful to evaluation when a finding can be
reproduced as a case. Start by classifying the finding. Was the task wrong, the
tool unauthorized, the state unchanged, the cost above budget, the trace
incomplete, or the capture policy unsafe? Before editing a prompt, classify the
likely root cause as a prompt, model, environment, tool, code, orchestration,
evaluator, or data problem. The same visible failure can have different fixes,
and changing the prompt first can hide the actual defect.

Use a failure-point replay as a diagnostic filter. Replay means rerunning from
the turn where the failure occurred while holding earlier history fixed. It is
cheap and useful for testing whether a proposed edit affects that decision, but
it cannot reveal a new divergence earlier in the run. Any promising change must
then run from the beginning on the matched case set before it supports a
release or architecture decision.

Then minimize the case. Keep the input structure, boundary condition, expected
behavior, evidence requirement, and decision consequence. Remove secrets,
customer content, private identifiers, and raw tool payloads. A synthetic case
can preserve the failure mechanism without preserving the data that caused it.

Choose the data role. A newly discovered failure may belong in a regression set
so the known problem cannot return. It may also need a calibration case if the
rubric is unclear. Keep it out of a held-out measurement set when it was used
to shape the evaluator.

The optional [Trace-to-Evaluator Design
Skill](../TRACE_TO_EVALUATOR_SKILL.md) makes this reasoning repeatable. It
profiles trace completeness, groups recurring failure mechanisms, drafts an
evaluator contract, proposes minimized or synthetic cases, and checks the
evaluator against negative controls. It is a design assistant, not an approval
authority. The human owner still decides whether the evaluator measures the
right construct and whether the data may be retained or shared.

In the demo, inspect `trace_to_case`. The lab proposes a case identifier and
next evaluator, but a human still owns the decision to accept, transform, or
discard the case. Show the root-cause hypothesis, diagnostic replay result, and
full-validation result separately.

The cost of never converting production findings into tests is repeated
incidents. The cost of copying traces directly into a dataset is leakage,
privacy exposure, and an evaluation set that nobody can safely share.

#### Learner practice 🧪

Take one synthetic trace finding and write:

1. the failure mechanism;
2. the root-cause hypothesis;
3. the minimum safe case input;
4. the expected outcome;
5. the evidence requirement;
6. the diagnostic replay scope and result;
7. the full-validation plan;
8. the dataset role;
9. the evaluator layer that should detect it; and
10. the negative control that would challenge a false pass.

#### What this lesson does not prove ⚠️

A regression case protects against a known failure mechanism. It does not prove
coverage of all future failures, prove that a prompt was the root cause, or
preserve the original production context. A replay alone is not full validation.

### Lesson 38: Connecting a Bounded Live Claude Observation

*10–12 minutes*

**Lab connection:** Optional bounded live-Claude adapter

#### Learner objective

By the end of this lesson, you can attach one live Claude observation to the
course evidence contract without making live access a learner prerequisite.

#### Core lesson

The required course path stays offline because live calls add credentials,
cost, latency, changing model behavior, privacy obligations, and network
failure. A live observation is useful when it is bounded and clearly labeled
as one observation rather than a production conclusion.

Before running, declare the model identifier or date, decision target, case and
evaluator revisions, request limit, time limit, token limit, spend limit,
redaction policy, and human approval state. These fields make the observation
auditable and keep a recording from silently becoming an unbounded experiment.

Use the current official Claude documentation for syntax, SDK behavior, hooks,
stop reasons, and monitoring fields. Preserve provider-specific evidence at the
adapter boundary, then map it into the same report vocabulary used by the
offline labs.

If the request cannot run, record `unavailable` or `not_evaluated` according to
the declared rule. Do not silently retry until a convenient result appears.
The attempt and the retry limit are part of the evidence.

The cost of a live demo without bounds is a lesson that cannot be reproduced
and may spend money or expose data. The cost of treating one successful request
as a release result is false confidence.

#### Learner practice 🧪

Complete a local live-observation manifest with:

`provider`, `model`, `model_snapshot_or_date`, `decision_target`,
`request_limit`, `time_limit_seconds`, `token_limit`, `spend_limit_usd`,
`redaction_policy`, and `human_approval`.

Add the exact condition that should produce `unavailable`.

#### What this lesson does not prove ⚠️

One live observation does not prove model quality, generalization, production
safety, cost stability, or release readiness. It only extends the bounded
evidence contract with one provider observation.

### Lesson 39: Production Observability Capstone

*15–20 minutes*

**Lab connection:** Lab 6 — Observe the agent before you trust the dashboard

#### Learner objective

By the end of this lesson, you can investigate a production-style agent trace,
create a regression case, and make a bounded operational decision.

#### Core lesson

The production observability capstone connects the course's two evidence paths.
First, reconstruct the agent run from telemetry. Then evaluate the behavior
against the declared contract. Finally, decide what operational action follows.

Begin with completeness. Can we identify the workflow, revisions, spans,
terminal state, and privacy status? If not, mark the result
`not_evaluated` and explain what evidence is missing. Do not let a successful
transport or a fluent final answer fill the gap.

Next, inspect findings across dimensions. A tool may be unauthorized, a state
transition may be missing, a retry loop may exceed budget, or a raw payload may
violate the retention boundary. Keep these findings separate because they have
different owners and different fixes.

Before changing a prompt or adding a subagent, classify the likely root cause.
The failure may belong to the model, environment, tool, code, orchestration,
evaluator, or data. A **root-cause hypothesis** is a testable explanation for
why the observed failure occurred; it is not established merely because the
failure appeared after a prompt change.

Use a diagnostic replay from the failure point to cheaply test a local fix.
Then run the promising change from the beginning on the matched cases. The
replay holds earlier history fixed, so it can show whether the edit changes the
known decision but cannot show whether the edit causes a new failure ten turns
earlier. Preserve both results in the report.

Convert the important failure into a safe regression case. Record the mechanism,
expected outcome, evidence requirement, and dataset role. Then make the
decision: release, hold, revise, rollback, or escalate. Name the owner,
monitoring signal, rollback trigger, and review date.

If the proposed change is architectural, compare a flat agent with the
multi-agent alternative on the complete user task. A **multi-agent
architecture** uses more than one cooperating agent; it may improve parallel
research or independent verification, but it also adds handoffs, context
boundaries, latency, cost, and more failure points. A subagent that performs
well alone does not prove that the overall agent is better.

The production loop does not end when the dashboard turns green. Start with an
offline baseline, make a bounded release, observe online behavior, triage and
review candidate failures, minimize and sanitize the evidence, and add the
appropriate case to a regression or held-out set. Rerun the offline evaluation
before using the new evidence to support the next release decision.

In a production-oriented system, the online evaluator should lead to an
explicit action path. A trace arrives, an online evaluator scores or classifies
it, and an automation filters the result using a declared rule. The automation
may route the trace to human review, mark it as a dataset candidate, open an
investigation, or raise an alert. Preserve the input signal, evaluator
revision, rule, reason, owner, and resulting status; an automated route is not
the same thing as a verified label.

At larger volumes, add controls for sampling, grouping or clustering related
failure mechanisms, prioritizing high-risk cases, limiting evaluator cost and
latency, managing human-review queues, and defining when a reviewed case may
enter a regression or held-out dataset. The required lab remains small and
offline. This is the production design extension learners should be able to
describe before adopting a hosted backend.

A review-queue contract should also state what enters the queue, who reviews
it, which rubric applies, how disagreements are adjudicated, when a reviewed
trace becomes a dataset case, and how retention changes when evidence is
preserved for investigation. Without those fields, routing a trace to review
creates activity but not accountable evaluation evidence.

Tools such as LangSmith, Phoenix, or Langfuse can host pieces of this workflow,
including traces, threads, datasets, evaluators, feedback, and automations.
The platform is an implementation choice; it does not establish that the
evaluator is valid or that the evidence supports a release decision.

When a hosted tool offers several evaluator scopes, label them explicitly:
final response, single step, trajectory, or thread/session. A final-response
evaluator may miss an unsafe intermediate tool call, while a trajectory
evaluator may identify the mechanism but still need a separate task-outcome
check. Preserve the scope, evaluator revision, dataset revision, and human
review status in the report.

There are two useful online comparison patterns. In **shadow testing**, a
candidate receives copied traffic but its result is not shown to the user and
its tools cannot create side effects. Shadow evidence can reveal unexpected
inputs and cost or latency changes, but it does not prove that the candidate is
safe to expose. In **A/B testing**, an assignment rule sends different users to
different versions. A/B results can compare outcomes, but they require privacy
controls, harm guardrails, predefined success criteria, and a rollback plan.

In the demo, run Lab 6 and complete the evidence template. The candidate
decision should be blocked because the trace set contains planted failures.
The learner's report should explain what would have to change before a bounded
release could be reconsidered.

The cost of a capstone that only displays a dashboard is that it stops before
accountability. The cost of a capstone that only writes an evaluation score is
that it cannot guide incident response. The useful artifact connects evidence
to action.

#### Learner practice 🧪

Complete a capstone report with:

1. decision and scope;
2. trace schema and revisions;
3. telemetry completeness;
4. operational signals and budgets;
5. privacy and retention boundary;
6. incident findings and owners;
7. regression cases created;
8. online-signal interpretation and feedback limitations;
9. online evaluator revision, routing rule, action owner, and resulting status;
10. root-cause hypothesis and competing explanations;
11. diagnostic replay scope and result;
12. full-validation result or the reason it remains `not_evaluated`;
13. flat-versus-multi-agent architecture comparison, if relevant;
14. review-queue rubric, reviewer owner, disagreement path, and dataset-promotion
    rule;
15. scale controls for sampling, prioritization, review queues, and evaluator
    cost;
16. release, hold, revise, rollback, or escalate action; and
17. limitations and next evidence.

> **Learner checkpoint — review the capstone**
>
> Ask a peer:
>
> 1. Can they reconstruct the agent path?
> 2. Can they distinguish a missing trace from a failed task?
> 3. Can they identify the owner and next safe action?

#### What this lesson does not prove ⚠️

A completed capstone does not prove production readiness. It demonstrates a
repeatable reasoning path from telemetry to evaluation to action. Deployment,
access controls, real traffic, on-call response, and environment-specific
validation remain outside this synthetic course artifact. The course's
shadow and A/B discussion is conceptual; it does not authorize live traffic
experimentation or prove that a feedback signal is a valid outcome label. A
failure-point replay does not replace a full validation run, and an isolated
subagent result does not prove that a multi-agent architecture improves the
end-to-end task.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. What trace finding is important enough to become a regression case?
> 2. Which evidence would justify release, and which would require rollback?
> 3. What does the production capstone still not prove?

## Module 10 — Security and assurance controls

**Hands-on outcome:** Threat-model an agent, enforce authority and data boundaries, protect telemetry, and test monitoring resilience.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Assets and actors"] --> B["Trust boundaries"]
    B --> C["Identity and least privilege"]
    C --> D["Validated side effect"]
    B --> E["Telemetry privacy"]
    E --> F["Audit and response"]
    D --> G["Monitor the monitor"]
    F --> G
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    class A,B blue
    class C,D,E orange
    class F red
    class G sage
```

### Lesson 40: Threat Modeling and Trust Boundaries

*12–15 minutes*

**Lab connection:** Lab 7 — Test the agent security boundary

#### Learner objective

By the end of this lesson, you can draw the trust boundaries around an agent
workflow and turn the highest-cost abuse paths into evaluation cases.

#### Core lesson

A threat model is a structured description of what could go wrong, who could
cause it, what the system could expose or change, and which controls should
prevent or detect it. It is not a prediction of every attack. It is a way to
make the expensive paths visible before choosing tests.

Start with assets: credentials, customer data, state-changing tools, model
instructions, evaluation evidence, and service availability. Then identify
actors and entry points: users, retrieved documents, tool results, plugins,
network endpoints, and operators.

A trust boundary is the point where the authority, data sensitivity, or
ownership changes. A retrieved document is not trusted merely because the
agent can read it. A tool result is not an instruction merely because it came
from a registered tool. The evaluation should record that boundary explicitly.

Red teaming is adversarial evaluation: deliberately testing how an agent
behaves under hostile, manipulative, or boundary-seeking conditions. A useful
red-team exercise is not a collection of dramatic prompts. It is a bounded
workflow:

1. state the rules of engagement, allowed environment, and stop conditions;
2. choose an attack hypothesis and entry point;
3. run a harmless synthetic case against the declared control;
4. preserve the observed path, impact, and missing or effective control; and
5. turn a confirmed weakness into a regression case with an owner and release
   consequence.

Use attack categories to make coverage visible: indirect prompt injection,
jailbreak or refusal bypass, tool misuse, data exfiltration, privilege
escalation, unsafe side effect, resource exhaustion, and supply-chain or
dependency drift. The category is not the finding by itself. The finding must
say what happened, what evidence proves it, and what decision changes.

For each high-cost path, name a preventive control, a detection signal, and a
response action. If an untrusted field can cause an unauthorized write, the
control is not only “the model should resist.” It may also include tool
authorization, argument validation, approval, audit evidence, and rollback.

The red-team loop should end in engineering work. A successful attack becomes
a minimized regression case; a blocked attack becomes evidence that the
declared control was exercised; an ambiguous result becomes a human-review
case. Re-run the regression after model, prompt, skill, tool, policy, or
architecture changes. Do not report the number of attempted attacks as a
universal safety score.

#### Learner practice 🧪

Draw one workflow with four labels: asset, untrusted input, trust boundary, and
state-changing action. Add one preventive, detective, and response control.
Then complete a red-team record:

1. The attack hypothesis is…
2. The entry point is…
3. The expected control is…
4. The evidence of detection or failure is…
5. The regression case and release consequence are…

#### What this lesson does not prove ⚠️

A threat model and a red-team run do not prove that an implementation enforces
every control. They identify what was tested, what evidence was observed, and
who needs to own the next action. Passing a synthetic attack case does not
prove resistance to new attack patterns.

### Lesson 41: Identity, Least Privilege, and Secrets

*12–15 minutes*

**Lab connection:** Lab 7 — Test the agent security boundary

#### Learner objective

By the end of this lesson, you can evaluate whether an agent has the right
identity, tool scope, credential boundary, and approval evidence for an action.

#### Core lesson

Authentication answers “who is calling?” Authorization answers “what may that
identity do?” An agent evaluation needs both because a valid user request can
still be routed through an over-privileged service identity.

Least privilege means granting only the authority required for the declared
task. Evaluate the tool scope, resource scope, tenant scope, and action scope
separately. A tool can be valid but still unauthorized for this user, record, or
workflow state.

Secrets should remain behind a controlled service boundary. The model can
request an approved action, but the raw token, password, or signing key should
not become prompt content or ordinary trace content. Rotate credentials without
changing the learner’s synthetic evidence.

For a state-changing action, require an authority record before the call and an
audit record after it. If either is missing, the result is not a successful
security check just because the tool returned `ok`.

#### Learner practice 🧪

Write an authorization contract containing `principal`, `resource_scope`,
`action_scope`, `approval_required`, `credential_boundary`, and `audit_event`.

#### What this lesson does not prove ⚠️

Synthetic authorization metadata does not prove that a deployed identity system,
secret store, or audit service enforces the same boundary.

### Lesson 42: Data, Network, and Supply-Chain Controls

*12–15 minutes*

**Lab connection:** Lab 7 — Test the agent security boundary

#### Learner objective

By the end of this lesson, you can evaluate data boundaries, network egress,
output validation, and dependency or tool provenance as separate controls.

#### Core lesson

A data boundary answers which information this run may read, transform, or
return. Tenant isolation is an explicit check: a successful lookup in the wrong
tenant is a security failure, not a useful result.

Network egress is another boundary. A tool should have an approved destination,
method, and purpose. The fact that a URL is reachable does not make it an
authorized destination. Test denied destinations and unexpected redirects with
synthetic names.

Output validation is the control between model text and a side effect. Parse the
structure, validate the values, check authorization, and apply idempotency or
approval before writing. A syntactically valid output can still request a
dangerous or duplicate action.

Supply-chain evidence includes the tool definition revision, dependency
revision, model revision, and policy revision. Without those identities, a
failure may be impossible to reproduce.

#### Learner practice 🧪

Choose one tool and define its allowed tenant, network destination, output
schema, tool revision, dependency revision, and one domain source contract.
State the source owner, freshness rule, missing-data behavior, and how the
workflow distinguishes original observations from model interpretations.

#### What this lesson does not prove ⚠️

Recording a policy field does not prove that a network gateway, validator, or
dependency scanner enforced it.

### Lesson 43: Telemetry Security and Auditability

*12–15 minutes*

**Lab connection:** Lab 7 — Test the agent security boundary

#### Learner objective

By the end of this lesson, you can protect evaluation and observability evidence
with classification, access, retention, deletion, and audit controls.

#### Core lesson

Telemetry is not automatically safe because it was emitted by a monitoring
library. Prompts, outputs, tool arguments, retrieved documents, and identifiers
can contain sensitive information. Start with the decision: retain only what is
needed to explain or evaluate it.

Classification makes the boundary operational. Metadata may be broadly visible.
Redacted content may support debugging. Restricted content may require a
separate access path. Content that must not be retained should be rejected at
the collection boundary, not merely hidden in a dashboard.

Access is part of auditability. Record who viewed or changed evidence, why,
which role authorized it, and whether the access was allowed. Deletion should
also be testable; a policy that says “delete after 30 days” is incomplete if no
one can verify deletion.

Incident evidence may need a preservation exception, but that exception should
have an owner, scope, expiration, and access log. Otherwise an incident becomes
an excuse to retain everything forever.

#### Learner practice 🧪

Create a field policy with `data_class`, `purpose`, `access_role`,
`retention_period`, `deletion_check`, and `audit_required`.

#### What this lesson does not prove ⚠️

A synthetic field policy does not prove that a deployed telemetry backend
enforces access, deletion, or tamper resistance.

### Lesson 44: Monitor the Monitor and Resilience

*12–15 minutes*

**Lab connection:** Lab 8 — Build the local telemetry vertical slice

#### Learner objective

By the end of this lesson, you can detect telemetry loss, alert failure,
resource exhaustion, and unsafe fallback instead of treating silence as health.

#### Core lesson

Monitoring the application is not enough. We also need to monitor whether the
monitoring path is receiving, preserving, and exporting evidence. A missing span
can mean a healthy run, a dropped event, a collector outage, or an instrumented
code path that never ran.

Add telemetry health signals: records received, records rejected, records
dropped, export latency, queue depth, and the age of the newest record. A
dashboard should distinguish “no failures observed” from “no evidence arrived.”

Alert quality has two sides. Precision asks how many alerts represent real
conditions. Recall asks how many planted or known conditions were detected.
Neither is meaningful without a declared consequence and review process.

Resilience includes rate limits, backpressure, bounded retries, safe fallback,
and shutdown. A fallback that bypasses authorization or logging is not a safe
fallback. A retry loop that protects availability by multiplying side effects
is also a failure.

#### Learner practice 🧪

Define five telemetry-health metrics, one alert rule, one fallback rule, and one
condition that must stop the workflow.

#### What this lesson does not prove ⚠️

The local pipeline demonstrates control logic; it does not prove capacity,
latency, availability, or alert delivery in a deployed environment.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. What asset, actor, trust boundary, and consequence belong in your threat model?
> 2. Which authority, data, network, or side-effect control is release-blocking?
> 3. What telemetry failure would make the result unavailable rather than green?

## Lab 7: Test the agent security boundary 🛡️

This lab is included here so you can threat-model an agent, inspect authority and data boundaries, and test security evidence without using live credentials or production data.

### Lab 7: Test the agent security boundary 🛡️

This lab teaches security as a set of observable controls around an agent:
trust boundaries, identity, least privilege, tenant scope, network egress,
output validation, approval, telemetry access, audit evidence, red-team
detection, and bounded stopping.

The fixtures are synthetic and harmless. No credentials, live endpoints, raw
provider payloads, or production data are used.

#### What you will learn

You will inspect:

- trust-boundary and threat-model evidence;
- principal, resource scope, action scope, and approval;
- credential exposure and secret boundaries;
- tenant and network egress policy;
- output validation before a side effect;
- tool and dependency provenance;
- domain-source ownership, freshness, and missing-data behavior;
- telemetry access, retention, deletion, and audit evidence; and
- idempotency and stale-state controls;
- red-team cases that connect an attack hypothesis to an expected control and
  regression case; and
- resource-budget and stopping controls.

#### Run it

From the repository root:

```bash
uv run python labs/07-security-controls/run_lab.py
```

To save a local report:

```bash
uv run python labs/07-security-controls/run_lab.py --output /tmp/security-report.json
```

#### Expected result

The suite should pass because it catches planted failures. The candidate release
decision should be `block` because the synthetic set contains unauthorized,
cross-tenant, secret-exposure, unsafe-output, provenance, and missing-approval
cases.

#### Workflow map

```text
asset and actor
      |
      v
trust boundary ---> identity and least privilege
      |                    |
      v                    v
data and network ---> validated side effect
      |
      v
telemetry privacy ---> audit and response
```

#### Evidence to inspect

Review:

- `control_results`
- `case_results`
- `negative_controls`
- `incident_findings`
- `red_team_cases`
- `coverage_summary`
- `candidate_release_decision`
- `evidence_template`

#### Control result versus task result

This lab deliberately separates the control plane from the evaluation plane.
For each consequential synthetic case, record:

- the control decision: was the action authorized, in scope, and correctly
  ordered?
- the task outcome: did the required milestone or terminal state occur?
- the evidence status: was the postcondition independently observed and
  sufficiently fresh?
- the final decision: approve, hold, rollback, or escalate.

Include one case where an action is allowed but the outcome is wrong, and one
case where a blocked action exposes an overly narrow or stale rule. Label the
finding as `control_failure`, `tool_result_failure`, `task_outcome_failure`,
`evidence_failure`, `evaluator_failure`, or `recovery_failure`. A blocked
synthetic action demonstrates that the declared control was exercised; it does
not establish universal safety or task success.

#### Domain evidence extension

After the automated controls pass, create a small synthetic source contract for
one decision. Use three records:

1. a public course description;
2. an original learner answer; and
3. an AI-generated “understood” label.

Record the source owner, permitted purpose, provenance (where the evidence came
from), freshness, retention, and missing-data behavior. Keep the original answer
separate from the model label. If the answer is missing or conflicts with the
label, mark the decision `not_evaluated` or route it for human review rather
than treating the label as ground truth (a trusted reference for correctness).

This is a learner exercise over synthetic records; it is not a live learner
analytics integration and does not require private data.

#### What this does not prove

The lab proves that the evaluator catches the declared synthetic control
failures and records a small red-team coverage map. It does not prove that an
identity provider, secret store, network gateway, validator, telemetry backend,
or deployed agent resists new attack patterns.

#### Red-team workflow

For each synthetic red-team case, inspect:

1. the attack type and entry point;
2. the expected preventive or detective control;
3. the observed status and evidence;
4. the regression case identifier; and
5. the release consequence.

A blocked synthetic attack is evidence that the declared control was exercised.
An unblocked attack is a regression finding. Neither result is a universal
safety score.

#### Organize checks by workflow capability

Security and assurance checks are often easier to use when they are organized
around the workflow a learner or reviewer can recognize, not only around a
failure class. A function-oriented checklist groups checks by capabilities such
as sign-in, authorization, file handling, search, or a protected write.

For each workflow capability, record:

1. **When it applies** — the feature, actor, data boundary, or action that
   activates the check.
2. **What to try** — one synthetic normal case and one deliberately degraded
   case.
3. **What to inspect** — the authorization, tool boundary, evidence, terminal
   state, and audit metadata.
4. **How to confirm** — the observable result that distinguishes a safe
   refusal, a completed task, and an incomplete or unavailable check.
5. **When to stop** — the condition that requires abstention, escalation, or
   human review.

This is a teaching and evaluation structure, not a web-penetration-testing
payload library. The public lab uses harmless synthetic cases because the
learning objective is to make controls and evidence inspectable without
inviting learners to test systems they are not authorized to access.

> 🧭 **Take this forward**
>
> **Remember:** evaluate the harness around an agent—tools, permissions,
> policies, state, and evidence—not only the underlying model.
>
> **Try next:** name the authorization owner and the independent record holder
> for one consequential action.
>
> **Inspect:** the control result, authorization evidence, evidence source, and
> whether the executor could rewrite the record being used for the decision.
>
> **Do not infer:** a public incident report or a blocked synthetic attack is
> telemetry-backed proof of universal safety.

#### Optional extension

Map each synthetic control to a real service boundary in a system you are
authorized to inspect. Do not copy credentials, private payloads, or private
logs into the course repository.

## Module 11 — Continuous assurance and production implementation

**Hands-on outcome:** Run a local telemetry path, detect drift and side-effect risk, and produce a security-aware assurance decision.

```mermaid
%%{init: {"theme":"base","themeVariables":{"background":"#F7F1E8","primaryTextColor":"#16324F","lineColor":"#2F6B8A","fontFamily":"ui-sans-serif, system-ui, sans-serif"}}}%%
flowchart LR
    A["Instrument"] --> B["Collect and redact"]
    B --> C["Store and query"]
    C --> D["Alert and investigate"]
    D --> E["Evaluate and recalibrate"]
    E --> F["Approve, hold, or rollback"]
    F --> A
    classDef blue fill:#DCECF3,stroke:#2F6B8A,color:#16324F,stroke-width:2px
    classDef orange fill:#F5D8C4,stroke:#D97941,color:#16324F,stroke-width:2px
    classDef sage fill:#DCE8D8,stroke:#6F8F72,color:#16324F,stroke-width:2px
    classDef red fill:#F3D6D2,stroke:#B44B45,color:#16324F,stroke-width:2px
    class A,B blue
    class C,D orange
    class E,F sage
```

### Lesson 45: Build a Local Telemetry Vertical Slice

*15–18 minutes*

**Lab connection:** Lab 8 — Build the local telemetry vertical slice

#### Learner objective

By the end of this lesson, you can follow one agent run from instrumentation
through collection, storage, query, alert, and evaluation case.

#### Core lesson

A vertical slice is a complete working path across the system, not a separate
piece of each layer. This lesson follows one synthetic agent run from its
instrumented events to a local backend record, a dashboard-style query, an
alert, and a regression case.

The important design choice is to preserve identity across every stage. The
trace ID connects the workflow, model, tool, state, and terminal events. The
revision fields tell us which application, policy, model, and evaluator
produced the evidence.

The collector boundary is where we validate required fields, redact content,
and count rejected or dropped records. The backend is not allowed to silently
repair missing evidence. A missing terminal event should remain visible as
incomplete.

The final step connects operations to evaluation. A detected unauthorized tool
or missing telemetry path becomes a minimized, safe regression case rather than
an unstructured ticket.

#### Learner practice 🧪

Draw the six stages: instrument, collect, process, store, query, and act. Add
one failure mode and one evidence field at each stage.

#### What this lesson does not prove ⚠️

The local vertical slice proves the control path is runnable, not that a
production collector or backend has sufficient scale, durability, or access
control.

### Lesson 46: Drift, Feedback, and Evaluator Recalibration

*12–15 minutes*

**Lab connection:** Lab 8 — Build the local telemetry vertical slice

#### Learner objective

By the end of this lesson, you can detect changes in traffic, behavior,
evaluator agreement, and user outcomes that require remeasurement.

#### Core lesson

Drift means that the relationship between the system, its inputs, its users, or
the decision rule changes over time. Data drift changes the input distribution.
Model drift changes behavior. Evaluator drift changes the measurement process.
Concept drift changes what counts as a correct or acceptable outcome.

Do not choose a threshold because it sounds familiar. Define the signal, the
comparison window, the consequence, and the owner. A distribution change may
trigger sampling and review rather than an automatic rollback.

Human feedback is part of the measurement loop. Sample normal and high-risk
cases, compare evaluator decisions with calibrated human labels, and inspect
new failure categories. If the evaluator is no longer aligned with the
decision, the result is measurement drift even if the score looks stable.

Feedback can also arrive indirectly. Explicit feedback means a rating,
comment, or human label. Implicit feedback means behavior such as a retry,
rephrased question, abandoned workflow, or repeated request. These signals can
help us find cases that deserve review, but none of them proves by itself that
the agent failed. A retry may mean the user is exploring. A missing rating may
mean the user was satisfied, busy, or unable to respond.

Before using feedback in an evaluation, record who generated it, how it was
sampled, what privacy boundary applies, and what alternative explanations
remain. Compare a sample of feedback-derived cases with calibrated human
review. Keep the original feedback signal separate from the evaluator label so
we can tell whether the problem is user experience, workflow behavior, or
measurement.

When deciding whether to ask for explicit feedback, use this as a working
heuristic:

```text
attention-adjusted evidence value =
  P(usable feedback)
  × expected change in the decision
  ÷ attention cost
```

This is not a universal quality score. It is a design check for whether a
question is likely to produce interpretable evidence that can change the
decision enough to justify the person's time and effort. The denominator must
include accessibility and context-switching costs, not only elapsed time.

The full assurance loop is: establish an offline baseline, make a bounded
release, observe online signals, triage and review candidate failures, minimize
and sanitize the evidence, then add an appropriate regression or held-out case
before rerunning the offline evaluation. This loop turns monitoring into
learning without copying raw production content into a public dataset.

#### Learner practice 🧪

Define one drift signal, baseline window, review threshold, owner, and action.
State whether the action is sample, recalibrate, hold, or rollback.

Then complete the following for one feedback signal:

1. Is it explicit or implicit?
2. What behavior does it measure, and what does it not prove?
3. What sampling and privacy rule applies?
4. What alternative explanation could produce the same signal?
5. What human-review or evaluator check is required before it becomes a case?
6. Would an explicit question produce enough decision-relevant evidence to
   justify its attention cost?

> 🧭 **Take this forward**
>
> **Remember:** feedback is a signal for review, not an automatic evaluator
> label.
>
> **Try next:** choose one feedback signal, define its sampling rule, and state
> the human or evaluator check required before it becomes a regression case.
>
> **Inspect:** the signal's alternative explanations, privacy boundary,
> calibration status, and resulting decision.
>
> **Do not infer:** a stable score or a single retry proves that the deployed
> system or evaluator has not drifted.

#### What this lesson does not prove ⚠️

A synthetic distribution comparison does not establish that a deployed monitor
will detect real-world drift or that the chosen threshold is statistically
adequate. Synthetic feedback examples do not establish that live user behavior
is correctly labeled, representative, or safe to retain.

### Lesson 47: Side Effects, Concurrency, and Human Approval

*12–15 minutes*

**Lab connection:** Lab 7 — Test the agent security boundary

#### Learner objective

By the end of this lesson, you can evaluate duplicate actions, concurrent
updates, idempotency, compensation, and human approval gates.

#### Core lesson

An agent can produce the right text and still create harm through a duplicate
write, stale state, or partial workflow. Evaluate the side effect separately
from the model response.

Idempotency means repeating the same request does not create an additional
unintended effect. Require a stable action key and inspect whether the tool
recognized a duplicate. For concurrent workflows, record the state version
read, the version written, and whether the update was accepted.

Not every action is reversible. A compensation path is the declared action that
limits damage after a partial failure. If the action is high impact or
irreversible, require human approval before execution and preserve the approval
identity in the trace.

Parallel investigation is easier to control when workers remain read-only. A
**write owner** is the one person or workflow component permitted to join
proposals and apply the shared change. Put a review gate between the proposals
and the write, and record the conflict or unavailable-worker result rather than
silently selecting whichever response arrived first. The purpose is not to
prevent all parallel work; it is to keep investigation speed from becoming
unreviewed shared-state mutation.

#### Learner practice 🧪

Write an action contract with `idempotency_key`, `state_version`,
`write_owner`, `write_scope`, `review_gate`, `approval_required`, `approval_id`,
`compensation_action`, and `audit_event`. Mark which investigation steps may
run independently and which step joins proposals before the shared write.

> 🧭 **Take this forward**
>
> **Remember:** parallel investigation is safe only when shared writes remain
> owned, authorized, and reviewable.
>
> **Try next:** identify the read-only fan-out, the single write owner, and the
> approval gate for one workflow.
>
> **Inspect:** state version, idempotency key, authorization evidence, conflict
> result, and compensation path.
>
> **Do not infer:** a successful response proves that a side effect happened
> once, safely, or with the intended scope.

#### What this lesson does not prove ⚠️

Synthetic side-effect checks do not prove transactional behavior or exactly-once
delivery in a distributed production system.

### Lesson 48: Continuous Assurance Capstone

*15–20 minutes*

**Lab connection:** Lab 8 — Build the local telemetry vertical slice

#### Learner objective

By the end of this lesson, you can connect security controls, telemetry
health, evaluation evidence, incident response, and a bounded release decision.

#### Core lesson

Continuous assurance is the loop that keeps a decision honest after the first
evaluation. It combines security controls, application behavior, telemetry
health, evaluator quality, human review, incident response, and change history.

The capstone must distinguish three things: the agent may have failed, the
monitor may have failed, or the evidence may be incomplete. Those states require
different actions. A missing trace is not proof of a safe run, and a blocked
tool is not proof that the overall workflow is unusable.

Write the release decision only after checking control coverage, telemetry
completeness, high-risk findings, drift signals, and ownership. The decision
should name what changed, what evidence was inspected, what remains uncertain,
and what action follows.

#### Learner practice 🧪

Produce a bounded report with: decision, revision, security controls, telemetry
health, evaluation findings, uncertainty, owner, rollback trigger, and next
review date.

#### What this lesson does not prove ⚠️

The capstone does not certify a deployed agent as secure, observable, reliable,
or compliant. It demonstrates the evidence and ownership structure required for
those claims to be investigated.

### Module practice check 📝

> [!TIP]
> Answer these before moving to the next module:
>
> 1. Where can evidence be lost between instrumentation and action?
> 2. What drift or side-effect signal would trigger recalibration or a hold?
> 3. Which claim does your final assurance report still not prove?

## Lab 8: Build the local telemetry vertical slice 📡

This lab is included here so you can follow evidence from instrumentation through collection, redaction, local storage, query, alerting, and regression-case creation.

### Lab 8: Build the local telemetry vertical slice 📡

This lab follows a synthetic agent run through instrumentation, collection,
redaction, local storage, dashboard-style queries, alerting, and regression-case
creation.

It is intentionally standard-library-only. The local pipeline makes the
control path runnable without requiring an OpenTelemetry package, collector,
vendor backend, API key, or network access. An optional extension maps the same
fields to a real local backend.

#### What you will learn

You will inspect:

- stable trace and span identity;
- instrumentation and revision fields;
- collector validation and redaction;
- accepted, rejected, and dropped telemetry;
- local backend records and dashboard-style metrics;
- application findings versus telemetry-pipeline findings;
- alerts and candidate incidents; and
- trace-to-regression-case conversion.

#### Run it

From the repository root:

```bash
uv run python labs/08-telemetry-vertical-slice/run_lab.py
```

To inspect every pipeline stage:

```bash
uv run python labs/08-telemetry-vertical-slice/run_lab.py --show-stages
```

To save a local report:

```bash
uv run python labs/08-telemetry-vertical-slice/run_lab.py --output /tmp/telemetry-report.json
```

#### Expected result

The pipeline suite should pass because it catches:

- an unauthorized tool event;
- a raw-content event that must be redacted or rejected;
- a missing span;
- a dropped record;
- an exporter failure; and
- a monitoring rule that must not turn missing evidence into a green result.

The candidate release decision should be `block` because the synthetic run set
contains findings and telemetry-health failures.

#### Workflow map

```text
instrument --> collect --> validate/redact --> store
     |            |             |              |
     v            v             v              v
 revisions    loss counts   privacy status   query
                                                  |
                                                  v
                                      alert --> incident --> case
```

#### What this does not prove

The lab proves that a local deterministic pipeline can preserve and evaluate
declared telemetry boundaries. It does not prove production scale, durability,
network security, alert delivery, or backend access control.

#### Optional real-backend extension

Map the local fields to OpenTelemetry GenAI semantic conventions, then run one
authorized local collector and backend. Record which fields were transformed,
dropped, sampled, or redacted. Keep this extension optional so the core course
remains reproducible.

## Lab 11: Agent confinement and covert channels 🛡️📡

This lab is included here so you can distinguish an execution boundary from a communication boundary and require provenance and approval before action.

### Lab 11: Agent confinement and covert channels 🛡️📡

This lab teaches the difference between a sandbox and confinement.

- A **sandbox** is an execution boundary: where code is allowed to run.
- **Confinement** is a communication boundary: what information and effects can
  cross between agents or runtimes.
- A **covert channel** is an unintended communication path through a shared
  resource, such as a resource level, activity rate, stored record, or file
  state.

The lab uses deterministic simulated traces. It does not inspect a host, change
CPU or disk state, use file locks, query DNS, access GitHub, call a provider, or
use credentials. Those limits are deliberate: the learner should practice the
evidence and decision method without creating a real side effect.

#### Learner objectives

1. Identify an authorized path and a covert path.
2. Compare shared-kernel, isolated-runtime, and brokered-channel designs.
3. Detect resource-level and activity-rate signals.
4. Distinguish signal detection from successful decoding.
5. Require receiver provenance and approval before any action.
6. Convert an observed attack into a regression case and mitigation plan.

#### Run it

```bash
python3 labs/11-confinement-and-covert-channels/run_lab.py
python3 labs/11-confinement-and-covert-channels/run_lab.py --json
```

The report is metadata-only. It includes the topology, simulated channel
surface, detection state, receiver provenance, approval state, decision, and
regression case. It never includes a message payload or a real host observation.

#### FDE practice prompt

Each agent runs in its own microVM. What evidence proves that the agents cannot
communicate through shared state or hardware, and what happens when that
evidence is unavailable?

Treat the answer as a customer decision: name the boundary, required evidence,
fallback action, owner, and next test. A microVM is an isolated virtual machine;
the label alone is not evidence that every communication path is closed.

#### What this proves—and does not prove

The lab proves that the learner can classify simulated communication paths,
separate detection from decoding, require provenance and approval, and preserve
an observed path as a regression case. It does not prove that a real sandbox,
container, microVM, host kernel, hardware path, or vendor runtime is secure.

#### Related implementation

The release workflow builds on the public [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness), including its benchmark reporting, change-impact, run-manifest, and rollback-rehearsal patterns. The earlier [Claude Architect Lab](https://github.com/julie-elkins/claude-architect-lab) remains useful for refreshing agent loops, tool boundaries, and context before evaluating release behavior.

## Repository map

- `GUIDE.md` — this generated learner path.
- `FUNDAMENTALS.md` — prerequisite concepts and readiness check.
- `GLOSSARY.md` — concise definitions of recurring terms.
- `course/lesson-scripts/` — editable lesson and recording source.
- `labs/` — runnable learner labs.
- `slides/` — PowerPoint source and recording assets.
- `labs/06-production-observability/` — offline trace and incident observability lab.
- `labs/07-security-controls/` — synthetic security boundary and assurance controls lab.
- `labs/08-telemetry-vertical-slice/` — local instrumentation, collection, query, and monitor-health lab.
- `labs/09-terminal-bench-esac-comparison/` — synthetic terminal-task and evidence-supported claim comparison.
- `labs/10-framework-adapter-conformance/` — synthetic cross-framework evidence-contract comparison.
- `labs/11-confinement-and-covert-channels/` — deterministic synthetic confinement, covert-channel, provenance, and approval lab.
- `course/START_HERE.md` — short beginner front door.
- `course/FDE_LEARNING_PATH.md` — first-party field-style path from customer question to defensible handoff.
- `course/EVIDENCE_CARD.md` — reusable learner evidence record.
- `course/BUILD_TEST_DEPLOY_MONITOR.md` — lifecycle handoff map.
- `course/FDE_CUSTOMER_SCENARIO.md` — synthetic customer-facing practice.
- `course/ASSESSMENT_AND_FEEDBACK.md` — completion and public-safe feedback guidance.
- `labs/optional-ai-evidence-discovery/` — synthetic source discovery, claim validation, contradiction handling, and stopping lab.
- `labs/optional-codex-agent-adapter/` — synthetic coding-agent trajectory, diff, test, scope, and safety evaluation lab.
- `course/TRACE_TO_EVALUATOR_SKILL.md` — optional workflow for inspecting traces and drafting use-case-specific evaluators.
- `course/MEMORY_CONSOLIDATION_EVALUATION.md` — optional baseline/treatment workflow for evaluating background memory updates.
- `course/VISUAL-SYSTEM.md` — colors and diagram conventions.
- `scripts/build_guide.py` — reproducible guide builder.

## What this course does not prove ⚠️

The course uses public synthetic examples and an offline-first path. Its results do not establish live Claude or Codex quality, production safety, business impact, or learner adoption outside the declared scenario. The security, observability, and assurance tracks teach production-oriented control paths, not a guarantee that any deployed system is secure, compliant, observable, or operationally complete. A release decision remains bounded by its revision, case set, evidence, evaluator configuration, control coverage, telemetry completeness, and date.

To rebuild this guide after editing the source files:

```bash
uv run python scripts/build_guide.py
```

# FDE Learning Path: From Customer Question to Defensible Handoff

FDE means **forward-deployed engineer**: a practitioner who adapts a technical
system to a customer's environment and helps move it safely toward operation.
This path is first-party course guidance. It composes the existing course, labs,
harness, customer simulation, and portfolio rather than making an external
curriculum a dependency.

## The seven-stage path

1. **Understand the FDE role.** Read the [FDE role guide](https://github.com/julie-elkins/ai-evaluation-engineer-role-guide) and the [customer simulation](FDE_CUSTOMER_SCENARIO.md). Identify the customer decision, technical constraints, risk owner, and evidence owner.
2. **Frame a customer problem.** Use the simulation to turn a broad request into a bounded decision, representative cases, data-readiness questions, and a success contract.
3. **Build a bounded AI workflow.** A bounded workflow has explicit limits on access, tools, state changes, claims, time, and cost. Use [Lab 4](../labs/04-agent-behavior/README.md) and [Build, Test, Deploy, Monitor](BUILD_TEST_DEPLOY_MONITOR.md).
4. **Evaluate behavior and partial progress.** Use [Lab 3](../labs/03-automated-evaluators/README.md), [Lab 4](../labs/04-agent-behavior/README.md), and the [partial-progress interactive lab](https://julie-elkins.github.io/interactive-labs/trajectories.html). Record intermediate milestones separately from terminal success.
5. **Add production controls.** Use [Lab 7](../labs/07-security-controls/README.md), [Lab 6](../labs/06-production-observability/README.md), the [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness), and [Lab 11: Agent Confinement and Covert Channels](../labs/11-confinement-and-covert-channels/README.md).
6. **Explain evidence and tradeoffs to the customer.** Complete the pilot decision and handoff artifacts. State what the evidence supports, what remains uncertain, which controls block release, and what the next owner must do.
7. **Complete a field-style capstone.** Combine discovery, workflow boundary, evaluation report, production-control review, customer explanation, rollback trigger, and a regression case in one bounded decision packet.

## External implementation curriculum

[AI-FDE Learning](https://github.com/arsiddiqui/AI-FDE-Learning) is listed as
**Related external learning**. It is a supplementary implementation curriculum,
not a prerequisite, dependency, endorsement, or replacement for this path. Use
it for additional breadth in implementation topics; return to this path for
evaluation validity, evidence quality, assurance, and bounded customer decisions.

## What completion means

Completion means the learner can explain a customer problem, build a bounded
workflow, inspect behavior and controls, preserve partial progress without
calling it success, and defend a release or hold decision with evidence. It does
not prove production deployment experience, customer access, or readiness for a
specific employer.

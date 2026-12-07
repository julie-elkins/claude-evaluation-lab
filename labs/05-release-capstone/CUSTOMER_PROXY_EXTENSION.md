# Optional extension: Customer-Proxy Build and Defense

Use this extension after completing the release capstone when you want to
practice explaining an evaluation-backed build to a stakeholder.

The canonical case lives in the
[Agent Evaluation Learning Path](https://github.com/julie-elkins/agent-evaluation-learning-path/blob/main/CUSTOMER_PROXY_BUILD_AND_DEFENSE.md).
This file adapts that case to the release-decision evidence already produced by
this lab. It does not copy the harness implementation or add a live customer
integration.

## What to add to the capstone report

Add these sections after the existing release recommendation:

### Stakeholder decision

Name the fictional stakeholder decision the build is intended to support and
the cost of a wrong recommendation. Keep the stakeholder, learner, and
reviewer roles separate.

### Build boundary

Describe what the workflow does, what it refuses or escalates, and what it
deliberately does not attempt. Do not claim production readiness from the
synthetic run.

### Change request

Use the case's request about new teams and differently updated reference pages.
State whether the task contract, source contract, evaluator, workflow, or
several of them changed. Identify which evidence was rerun.

### Defense

Answer:

1. What decision does the build support?
2. What evidence supports the recommendation?
3. Which failure or negative control most influenced the design?
4. What is meaningful partial progress, and what remains unverified?
5. What would cause a hold, revision, escalation, or rollback?
6. What is the smallest next test that could change the recommendation?

## Review boundary

The reviewer may conclude that the learner can connect a synthetic stakeholder
request to a bounded workflow, evidence contract, and release recommendation.
The reviewer may not conclude that the build works for real customers, that
the provider is production-ready, or that the learner can operate an
enterprise system.

Keep the existing capstone controls intact:

- the high-risk regression still blocks the release;
- the negative control must still be caught;
- task outcome, safety, evidence completeness, and evaluator validity remain
  separate; and
- human approval remains distinct from the automated report.

# Build, Test, Deploy, Monitor

This map connects evaluation to the agent lifecycle. A **lifecycle** is the
sequence from building a system through operating it and learning from its
failures.

| Stage | Learner question | Evidence artifact |
|---|---|---|
| Build | What is the system allowed to do? | Tool and authority contract |
| Test | What cases represent success and serious failure? | Versioned case set and negative control |
| Deploy | What must be rechecked before a change can act? | Release decision and reauthorization record |
| Monitor | What tells us the system is drifting or unsafe? | Trace, health signal, alert, and owner |
| Learn | What should become a durable regression? | Failure record and updated case |

## The handoff rule

Do not pass a score from one stage to the next without its scope. A test result
without its case-set revision is not a current release decision. A trace without
terminal evidence is not proof of completion. A monitor without a tested alert
path is not evidence that the system is observable.

## Practice sequence

1. Run the offline course lab.
2. Record the result on the [Evidence Card](EVIDENCE_CARD.md).
3. Compare a framework-shaped record in the [adapter lab](../labs/10-framework-adapter-conformance/README.md).
4. Use the [FDE customer simulation](FDE_CUSTOMER_SCENARIO.md) to explain the decision to a stakeholder.

## What this does not prove

The map teaches the evidence handoffs. It does not establish that a particular
cloud service, framework, or production deployment is safe without a separate
environment-specific review.

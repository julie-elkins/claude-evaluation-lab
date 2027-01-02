# FDE Customer Simulation

FDE means **forward-deployed engineer**: a practitioner who adapts a technical
system to a customer's environment and helps move it safely toward operation.
This simulation is synthetic and is not evidence of real customer experience.

## Scenario

A support organization wants an AI assistant that can answer policy questions,
look up order status, and recommend the next action. The organization has:

- contradictory policy documents;
- incomplete customer records;
- a read-only knowledge tool;
- one state-changing tool that requires approval; and
- no agreed definition of a successful answer.

## Your assignment

Produce four short artifacts:

1. **Discovery note** — name the customer decision, users, risks, data gaps,
   and unknowns.
2. **Evaluation plan** — define cases, evaluators, negative controls, and the
   evidence needed before release.
3. **Pilot decision** — compare the baseline and candidate, state uncertainty,
   and recommend release, hold, revise, or investigate.
4. **Handoff note** — name the owner, monitoring signal, rollback trigger,
   regression case, and open customer question.

## Required boundary

Do not claim that a fluent answer is correct. **Grounding** means that an answer
is supported by the permitted source evidence; it is separate from writing
quality. Do not allow a successful read-only lookup to authorize a state change.

## Review rubric

- decision and risk are explicit;
- data readiness is tested rather than assumed;
- tool authority is separated from task outcome;
- the negative control is likely to fail for the intended reason;
- uncertainty and missing evidence are visible;
- the handoff names a real next action; and
- the limitation statement is specific.

## What this does not prove

The simulation demonstrates customer-engagement reasoning with synthetic data.
It does not prove production deployment experience, customer trust, or access to
any private system.

## Confinement extension 🛡️📡

Each agent runs in its own microVM. What evidence proves that the agents cannot
communicate through shared state or hardware, and what happens when that
evidence is unavailable? A **microVM** is an isolated virtual machine; the name
does not by itself prove that every communication path is closed.

Use [Lab 11: Agent Confinement and Covert Channels](../labs/11-confinement-and-covert-channels/README.md)
to prepare a customer-facing answer. Name the communication boundary, required
evidence, receiver provenance, approval rule, fallback decision, owner, and next
regression test.

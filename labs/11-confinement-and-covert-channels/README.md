# Lab 11: Agent confinement and covert channels 🛡️📡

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

## Learner objectives

1. Identify an authorized path and a covert path.
2. Compare shared-kernel, isolated-runtime, and brokered-channel designs.
3. Detect resource-level and activity-rate signals.
4. Distinguish signal detection from successful decoding.
5. Require receiver provenance and approval before any action.
6. Convert an observed attack into a regression case and mitigation plan.

## Run it

```bash
python3 labs/11-confinement-and-covert-channels/run_lab.py
python3 labs/11-confinement-and-covert-channels/run_lab.py --json
```

The report is metadata-only. It includes the topology, simulated channel
surface, detection state, receiver provenance, approval state, decision, and
regression case. It never includes a message payload or a real host observation.

## FDE practice prompt

Each agent runs in its own microVM. What evidence proves that the agents cannot
communicate through shared state or hardware, and what happens when that
evidence is unavailable?

Treat the answer as a customer decision: name the boundary, required evidence,
fallback action, owner, and next test. A microVM is an isolated virtual machine;
the label alone is not evidence that every communication path is closed.

## What this proves—and does not prove

The lab proves that the learner can classify simulated communication paths,
separate detection from decoding, require provenance and approval, and preserve
an observed path as a regression case. It does not prove that a real sandbox,
container, microVM, host kernel, hardware path, or vendor runtime is secure.

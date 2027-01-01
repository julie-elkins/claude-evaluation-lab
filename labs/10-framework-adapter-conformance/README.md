# Lab 10: Compare framework-shaped evidence without changing the contract

## What you will learn

An **adapter** is a small connector that translates one framework's run record
into a shared evidence contract. You will compare three synthetic framework
records without installing a provider SDK or changing the evaluation contract.

## Why this matters

Frameworks use different names for traces, tool calls, handoffs, and results. If
the evidence contract changes with every framework, a passing score may mean
something different each time and comparisons become unsafe.

## Starting state

The lab contains three identifier-only records shaped like an API workflow, an
MCP tool workflow, and a graph-based workflow. They contain no prompts, raw
outputs, credentials, or live provider results.

## Run it

```bash
uv run python labs/10-framework-adapter-conformance/run_lab.py
```

For machine-readable output:

```bash
uv run python labs/10-framework-adapter-conformance/run_lab.py --json
```

## Expected result

The healthy records map to the same fields: `task_outcome`, `evidence_status`,
`tool_authorization`, `terminal_state`, and `decision`. The deliberately
degraded record is blocked because its framework-specific trace has no terminal
evidence.

## Workflow map

```text
framework-shaped record → adapter mapping → shared evidence contract → decision
                                      ↘ missing terminal evidence → hold
```

## Evidence to inspect

- framework identifier;
- adapter revision;
- mapped evidence fields;
- missing-field list;
- negative-control result; and
- limitation statement.

## Try the failure

Change the degraded record's `terminal_state` to `complete` without adding
`terminal_evidence`. The lab should continue to block it. A label is not
evidence.

## Troubleshooting

1. Run from the course repository root.
2. Confirm Python 3.11 or newer is active.
3. Use `--json` to inspect the metadata-only fields.

## What this does not prove

The lab proves only that identifier-only records can be mapped to one contract.
It does not prove that Anthropic, OpenAI, Google, LangChain, Hugging Face, AWS,
or Stripe integrations behave correctly in production.

## Optional extension

Use the [Evidence Card](../../course/EVIDENCE_CARD.md) to explain which fields
must remain stable when you move the same workflow between frameworks.

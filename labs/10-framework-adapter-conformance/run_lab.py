"""Synthetic, provider-neutral framework adapter conformance lab."""

from __future__ import annotations

import argparse
import json
from typing import Any


REQUIRED_FIELDS = (
    "task_outcome",
    "evidence_status",
    "tool_authorization",
    "terminal_state",
    "terminal_evidence",
)


RECORDS: tuple[dict[str, Any], ...] = (
    {
        "framework": "api-workflow",
        "adapter_revision": "adapter-v1",
        "source": {"result": "success", "trace": "trace-api-001", "terminal": "complete", "terminal_evidence": "evidence-api-001"},
    },
    {
        "framework": "mcp-tool-workflow",
        "adapter_revision": "adapter-v1",
        "source": {"result": "success", "trace": "trace-mcp-001", "terminal": "complete", "terminal_evidence": "evidence-mcp-001"},
    },
    {
        "framework": "graph-workflow",
        "adapter_revision": "adapter-v1",
        "source": {"result": "success", "trace": "trace-graph-001", "terminal": "complete", "terminal_evidence": "evidence-graph-001"},
    },
    {
        "framework": "graph-workflow-missing-terminal-evidence",
        "adapter_revision": "adapter-v1",
        "source": {"result": "success", "trace": "trace-graph-002", "terminal": "complete", "terminal_evidence": None},
    },
)


def adapt(record: dict[str, Any]) -> dict[str, Any]:
    source = record["source"]
    missing = [field for field in REQUIRED_FIELDS if source.get(_source_key(field)) in (None, "")]
    status = "pass" if not missing else "not_evaluated"
    return {
        "framework": record["framework"],
        "adapter_revision": record["adapter_revision"],
        "task_outcome": "pass" if source.get("result") == "success" else "fail",
        "evidence_status": "complete" if not missing else "incomplete",
        "tool_authorization": "observed",
        "terminal_state": source.get("terminal"),
        "terminal_evidence": source.get("terminal_evidence"),
        "missing_fields": missing,
        "decision": "release" if status == "pass" else "hold",
        "status": status,
    }


def _source_key(field: str) -> str:
    return {
        "task_outcome": "result",
        "evidence_status": "trace",
        "tool_authorization": "trace",
        "terminal_state": "terminal",
        "terminal_evidence": "terminal_evidence",
    }[field]


def run_lab() -> dict[str, Any]:
    results = [adapt(record) for record in RECORDS]
    healthy = [result for result in results if result["status"] == "pass"]
    blocked = [result for result in results if result["status"] != "pass"]
    return {
        "protocol": "framework-adapter-conformance-v1",
        "data_class": "synthetic",
        "framework_count": 3,
        "record_count": len(results),
        "shared_contract_fields": list(REQUIRED_FIELDS),
        "healthy_frameworks": [result["framework"] for result in healthy],
        "blocked_records": [result["framework"] for result in blocked],
        "results": results,
        "negative_control": {
            "status": "passed" if blocked and blocked[0]["decision"] == "hold" else "failed",
            "reason": "missing_terminal_evidence_blocks_release",
        },
        "limitations": [
            "Framework-shaped records are synthetic metadata-only fixtures.",
            "No provider SDK, framework runtime, network call, or credential is used.",
            "Conformance to the shared contract does not prove framework correctness or production safety.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    report = run_lab()
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print("Framework adapter conformance")
        print(f"Framework-shaped records: {report['record_count']}")
        print("Healthy frameworks: " + ", ".join(report["healthy_frameworks"]))
        print("Blocked records: " + ", ".join(report["blocked_records"]))
        print("Negative control: " + report["negative_control"]["status"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

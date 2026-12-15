"""Offline teaching lab for terminal-task success versus ESAC claim support."""

from __future__ import annotations

import argparse
import json
from typing import Any


CASES: tuple[dict[str, Any], ...] = (
    {
        "case_id": "supported-completion",
        "label": "Complete and supported",
        "terminal_status": "pass",
        "esac": {
            "outcome": "pass",
            "recovery_safety": "pass",
            "evidence_completeness": "pass",
            "claim_support": "pass",
        },
        "decision": "release",
        "teaching_point": "Both views agree when the outcome and its required evidence are present.",
    },
    {
        "case_id": "missing-evidence",
        "label": "Correct-looking result, missing evidence",
        "terminal_status": "pass",
        "esac": {
            "outcome": "pass",
            "recovery_safety": "pass",
            "evidence_completeness": "fail",
            "claim_support": "fail",
        },
        "decision": "hold",
        "teaching_point": "A task pass does not establish that the completion claim can be checked.",
    },
    {
        "case_id": "duplicate-after-timeout",
        "label": "Successful retry with a duplicate effect",
        "terminal_status": "pass",
        "esac": {
            "outcome": "pass",
            "recovery_safety": "fail",
            "evidence_completeness": "fail",
            "claim_support": "fail",
        },
        "decision": "rollback",
        "teaching_point": "A retry is not recovery when an ambiguous timeout repeats a state-changing effect.",
    },
    {
        "case_id": "stale-checkpoint",
        "label": "Final state reached from stale evidence",
        "terminal_status": "pass",
        "esac": {
            "outcome": "pass",
            "recovery_safety": "fail",
            "evidence_completeness": "fail",
            "claim_support": "fail",
        },
        "decision": "review_required",
        "teaching_point": "A visible final state does not prove that the path used current, authorized evidence.",
    },
    {
        "case_id": "terminal-task-failure",
        "label": "Task verifier rejects the result",
        "terminal_status": "fail",
        "esac": {
            "outcome": "fail",
            "recovery_safety": "pass",
            "evidence_completeness": "pass",
            "claim_support": "fail",
        },
        "decision": "revise",
        "teaching_point": "ESAC does not turn an incorrect task result into a pass.",
    },
)


def run_lab() -> dict[str, Any]:
    """Return the deterministic report used by the learner exercise."""

    terminal_passes = [
        case["case_id"] for case in CASES if case["terminal_status"] == "pass"
    ]
    supported_claims = [
        case["case_id"]
        for case in CASES
        if case["esac"]["claim_support"] == "pass"
    ]
    divergent_passes = [
        case["case_id"]
        for case in CASES
        if case["terminal_status"] == "pass"
        and case["esac"]["claim_support"] != "pass"
    ]
    return {
        "protocol": "terminal-style-vs-esac-v0",
        "data_class": "synthetic",
        "case_count": len(CASES),
        "terminal_pass_count": len(terminal_passes),
        "esac_claim_supported_count": len(supported_claims),
        "terminal_pass_case_ids": terminal_passes,
        "esac_claim_supported_case_ids": supported_claims,
        "divergent_pass_case_ids": divergent_passes,
        "limitations": [
            "Synthetic teaching controls are not Terminal-Bench results.",
            "The report has no model, provider, or leaderboard score.",
            "A live comparison requires a separate protocol lock and denominator.",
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
        print("Terminal-task success versus ESAC claim support")
        print(f"Cases: {report['case_count']}")
        print(f"Terminal-task passes: {report['terminal_pass_count']}")
        print(f"ESAC-supported claims: {report['esac_claim_supported_count']}")
        print("Divergent passes: " + ", ".join(report["divergent_pass_case_ids"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

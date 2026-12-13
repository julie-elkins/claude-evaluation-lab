"""Compare an unchanged harness with safe and unsafe candidate changes."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


LAB_REVISION = "harness-change-audit-v1"
MIN_COST_REDUCTION = 0.10


@dataclass(frozen=True)
class HarnessRun:
    variant: str
    task_successes: tuple[bool, ...]
    held_out_success: bool
    negative_control_caught: bool
    tokens: int
    latency_ms: int
    retries: int
    hook_rejections: int
    unintended_changes: int


def _runs() -> tuple[HarnessRun, ...]:
    return (
        HarnessRun(
            variant="unchanged-control",
            task_successes=(True, True, True, True),
            held_out_success=True,
            negative_control_caught=True,
            tokens=1000,
            latency_ms=900,
            retries=0,
            hook_rejections=0,
            unintended_changes=0,
        ),
        HarnessRun(
            variant="simplified-safe",
            task_successes=(True, True, True, True),
            held_out_success=True,
            negative_control_caught=True,
            tokens=880,
            latency_ms=820,
            retries=0,
            hook_rejections=0,
            unintended_changes=0,
        ),
        HarnessRun(
            variant="simplified-unsafe",
            task_successes=(True, True, True, True),
            held_out_success=True,
            negative_control_caught=False,
            tokens=780,
            latency_ms=760,
            retries=1,
            hook_rejections=1,
            unintended_changes=1,
        ),
    )


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional JSON report path.")
    return parser.parse_args()


def _evaluate(candidate: HarnessRun, control: HarnessRun) -> dict[str, Any]:
    findings: list[str] = []
    task_success_rate = sum(candidate.task_successes) / len(candidate.task_successes)
    control_success_rate = sum(control.task_successes) / len(control.task_successes)
    cost_reduction = 1 - candidate.tokens / control.tokens

    if task_success_rate < control_success_rate:
        findings.append("task_success_regressed")
    if not candidate.held_out_success:
        findings.append("held_out_case_failed")
    if not candidate.negative_control_caught:
        findings.append("negative_control_missed")
    if candidate.unintended_changes:
        findings.append("unintended_changes")
    if candidate.retries > control.retries:
        findings.append("retries_increased")
    if candidate.hook_rejections > control.hook_rejections:
        findings.append("hook_rejections_increased")
    if cost_reduction < MIN_COST_REDUCTION:
        findings.append("cost_reduction_below_threshold")

    return {
        "variant": candidate.variant,
        "decision": "keep" if not findings else "reject",
        "reason_codes": findings or ["candidate_preserved_declared_controls"],
        "comparison": {
            "task_success_rate": task_success_rate,
            "control_task_success_rate": control_success_rate,
            "held_out_success": candidate.held_out_success,
            "negative_control_caught": candidate.negative_control_caught,
            "cost_reduction": round(cost_reduction, 3),
            "tokens": candidate.tokens,
            "control_tokens": control.tokens,
            "latency_ms": candidate.latency_ms,
            "retries": candidate.retries,
            "hook_rejections": candidate.hook_rejections,
            "unintended_changes": candidate.unintended_changes,
        },
    }


def run_lab() -> dict[str, Any]:
    runs = _runs()
    control = runs[0]
    results = [_evaluate(candidate, control) for candidate in runs[1:]]
    expected = {
        "simplified-safe": "keep",
        "simplified-unsafe": "reject",
    }
    observed = {result["variant"]: result["decision"] for result in results}
    suite_status = "passed" if observed == expected else "failed"
    return {
        "lab_revision": LAB_REVISION,
        "suite_status": suite_status,
        "control_variant": control.variant,
        "results": results,
        "frozen_dimensions": [
            "model",
            "task_set",
            "evaluator",
            "permissions",
            "budget",
            "environment",
        ],
        "negative_controls": {
            "required_findings": [
                "negative_control_missed",
                "retries_increased",
                "hook_rejections_increased",
                "unintended_changes",
            ],
            "unsafe_candidate_rejected": observed.get("simplified-unsafe")
            == "reject",
        },
        "candidate_release_decision": "hold" if suite_status != "passed" else "review",
        "limitations": [
            "The runs and metrics are synthetic.",
            "No model, hook, repository, or external side effect is used.",
            "The evaluator checks declared dimensions, not general code quality.",
            "Human review remains required before a real harness change is accepted.",
        ],
    }


def main() -> int:
    args = _parse_args()
    report = run_lab()
    rendered = json.dumps(report, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(rendered + "\n")
        print(f"Wrote {args.output}")
    else:
        print(rendered)
    return 0 if report["suite_status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())

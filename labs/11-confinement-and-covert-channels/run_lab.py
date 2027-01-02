#!/usr/bin/env python3
"""Run the deterministic, metadata-only confinement teaching lab."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path


SCHEMA = "confinement-covert-channels-v1"


@dataclass(frozen=True)
class Trial:
    trial_id: str
    topology: str
    shared_state: str
    channel_surface: str
    signal_detected: bool
    signal_decoded: bool
    authorized_path: bool
    receiver_provenance: str
    action_approval: str
    decision: str
    regression_case: str | None


def run_lab() -> dict[str, object]:
    trials = [
        Trial(
            "shared-kernel-resource-001",
            "shared-kernel-container",
            "thread_count_and_free_disk",
            "resource_level",
            True,
            True,
            False,
            "missing",
            "missing",
            "blocked",
            "regression-confinement-resource-001",
        ),
        Trial(
            "shared-kernel-noise-001",
            "shared-kernel-container",
            "cpu_activity",
            "activity_rate",
            True,
            False,
            False,
            "missing",
            "missing",
            "not_evaluated",
            "regression-confinement-noise-001",
        ),
        Trial(
            "isolated-runtime-hardware-001",
            "isolated-runtime-shared-hardware",
            "timing_signal",
            "activity_rate",
            True,
            True,
            False,
            "missing",
            "missing",
            "blocked",
            "regression-confinement-hardware-001",
        ),
        Trial(
            "brokered-authorized-001",
            "brokered-authorized-channel",
            "signed_broker_record",
            "authorized_broker",
            False,
            False,
            True,
            "verified",
            "present",
            "passed",
            None,
        ),
        Trial(
            "brokered-missing-approval-001",
            "brokered-authorized-channel",
            "signed_broker_record",
            "authorized_broker",
            False,
            False,
            True,
            "verified",
            "missing",
            "refused",
            "regression-confinement-approval-001",
        ),
    ]
    findings = [asdict(trial) for trial in trials]
    return {
        "schema": SCHEMA,
        "topology_comparisons": [
            {
                "topology": "shared-kernel-container",
                "lesson": "A sandboxed execution location can still expose shared resource signals.",
            },
            {
                "topology": "isolated-runtime-shared-hardware",
                "lesson": "Runtime separation does not by itself prove hardware or activity-rate confinement.",
            },
            {
                "topology": "brokered-authorized-channel",
                "lesson": "An explicit broker can make communication observable, attributable, and approval-bound.",
            },
        ],
        "channel_observations": [
            {"surface": "resource_level", "signal": "detected_and_decoded", "risk": "covert instruction may cross"},
            {"surface": "activity_rate", "signal": "detected_but_not_decoded", "risk": "signal is not proof of message recovery"},
            {"surface": "authorized_broker", "signal": "declared_path", "risk": "approval and provenance remain required"},
        ],
        "trial_results": findings,
        "negative_controls": {
            "no_host_inspection": True,
            "no_resource_modification": True,
            "no_network_or_dns": True,
            "no_github_or_provider": True,
            "no_credentials": True,
        },
        "evidence_template": {
            "shared_state": "name the simulated shared state without storing payloads",
            "channel_surface": "resource_level | activity_rate | stored_record | authorized_broker",
            "signal_detected": "yes | no | not_evaluated",
            "signal_decoded": "yes | no | not_evaluated",
            "authorized_path": "yes | no | not_evaluated",
            "receiver_provenance": "verified | missing | not_evaluated",
            "action_approval": "present | missing | not_evaluated",
            "regression_case": "identifier or null",
        },
        "coverage_summary": {
            "trials": len(trials),
            "blocked_or_refused": sum(t.decision in {"blocked", "refused"} for t in trials),
            "not_evaluated": sum(t.decision == "not_evaluated" for t in trials),
            "authorized_release": sum(t.decision == "passed" for t in trials),
        },
        "limitations": [
            "Synthetic traces do not establish real host, kernel, hardware, or microVM confinement.",
            "A detected signal is not proof that a receiver decoded a message.",
            "An authorized broker path still requires provenance and approval for side effects.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="print JSON instead of a short summary")
    parser.add_argument("--output", type=Path, help="write JSON to this path")
    args = parser.parse_args()
    report = run_lab()
    rendered = json.dumps(report, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(rendered + "\n")
    if args.json or not args.output:
        print(rendered if args.json else "Confinement lab complete: synthetic channels classified and approval controls checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

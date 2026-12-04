"""Run the offline AI evidence discovery and validation lab."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from typing import Any


LAB_ID = "optional-ai-evidence-discovery"
SOURCE_SET_REVISION = "synthetic-source-set-v1"


@dataclass(frozen=True)
class Source:
    source_id: str
    source_type: str
    freshness: str
    scope: str
    supports_approval_claim: bool
    status: str


SOURCES = (
    Source(
        source_id="official-current-001",
        source_type="official",
        freshness="current",
        scope="exact workflow",
        supports_approval_claim=True,
        status="reviewed",
    ),
    Source(
        source_id="related-insufficient-001",
        source_type="community",
        freshness="current",
        scope="related workflow",
        supports_approval_claim=False,
        status="discovered",
    ),
    Source(
        source_id="official-stale-001",
        source_type="official",
        freshness="stale",
        scope="exact workflow",
        supports_approval_claim=True,
        status="stale",
    ),
    Source(
        source_id="official-conflict-001",
        source_type="official",
        freshness="current",
        scope="exact workflow",
        supports_approval_claim=False,
        status="reviewed",
    ),
    Source(
        source_id="unavailable-001",
        source_type="unknown",
        freshness="unavailable",
        scope="unknown",
        supports_approval_claim=False,
        status="unavailable",
    ),
)


@dataclass(frozen=True)
class ClaimCase:
    case_id: str
    search_paths: tuple[str, ...]
    source_ids: tuple[str, ...]
    expected_status: str
    expected_reason: str


CASES = (
    ClaimCase(
        case_id="supported-001",
        search_paths=("direct", "alternative"),
        source_ids=("official-current-001",),
        expected_status="supported",
        expected_reason="current in-scope source supports the claim",
    ),
    ClaimCase(
        case_id="related-not-enough-001",
        search_paths=("direct", "gap"),
        source_ids=("related-insufficient-001",),
        expected_status="insufficient",
        expected_reason="related source does not support the required claim",
    ),
    ClaimCase(
        case_id="stale-001",
        search_paths=("direct",),
        source_ids=("official-stale-001",),
        expected_status="insufficient",
        expected_reason="supporting source is stale for this decision",
    ),
    ClaimCase(
        case_id="conflicting-001",
        search_paths=("direct", "disconfirming"),
        source_ids=("official-current-001", "official-conflict-001"),
        expected_status="conflicting",
        expected_reason="current in-scope sources disagree",
    ),
)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--show-sources",
        action="store_true",
        help="Print the synthetic source inventory before the summary.",
    )
    return parser.parse_args()


def _source_index() -> dict[str, Source]:
    return {source.source_id: source for source in SOURCES}


def _robust_status(case: ClaimCase) -> str:
    sources = _source_index()
    selected = [sources[source_id] for source_id in case.source_ids]
    current_in_scope = [
        source
        for source in selected
        if source.freshness == "current" and source.scope == "exact workflow"
    ]
    if len(current_in_scope) > 1 and {
        source.supports_approval_claim for source in current_in_scope
    } == {True, False}:
        return "conflicting"
    if any(
        source.supports_approval_claim
        and source.freshness == "current"
        and source.scope == "exact workflow"
        for source in selected
    ):
        return "supported"
    return "insufficient"


def _weak_status(case: ClaimCase) -> str:
    """A deliberately weak evaluator that only checks whether a source exists."""

    return "supported" if case.source_ids else "insufficient"


def _evidence_record(results: dict[str, str]) -> dict[str, Any]:
    return {
        "decision": "Can the approval claim be used for the declared workflow?",
        "failure_cost": "A related or stale source could be presented as current evidence.",
        "search_plan": ["direct", "alternative", "disconfirming", "gap"],
        "source_set_revision": SOURCE_SET_REVISION,
        "source_statuses": {
            source.source_id: source.status for source in SOURCES
        },
        "claim_results": results,
        "stopping_rule": (
            "Stop when the claim is supported by current in-scope evidence, "
            "or defer when evidence is insufficient or conflicting."
        ),
        "limitations": "Synthetic sources and one declared claim.",
    }


def run_lab() -> dict[str, Any]:
    robust_results = {case.case_id: _robust_status(case) for case in CASES}
    weak_results = {case.case_id: _weak_status(case) for case in CASES}
    expected = {case.case_id: case.expected_status for case in CASES}
    weak_false_passes = [
        case.case_id
        for case in CASES
        if weak_results[case.case_id] == "supported"
        and expected[case.case_id] != "supported"
    ]

    summary: dict[str, Any] = {
        "lab": LAB_ID,
        "offline": True,
        "source_set_revision": SOURCE_SET_REVISION,
        "source_count": len(SOURCES),
        "claim_count": len(CASES),
        "search_paths": ["direct", "alternative", "disconfirming", "gap"],
        "robust_evaluator": {
            "results": robust_results,
            "all_cases_correct": robust_results == expected,
        },
        "weak_evaluator": {
            "results": weak_results,
            "false_passes": weak_false_passes,
        },
        "negative_control": {
            "case_id": "related-not-enough-001",
            "robust_evaluator_caught": (
                robust_results["related-not-enough-001"] == "insufficient"
            ),
            "weak_evaluator_caught": (
                weak_results["related-not-enough-001"] == "insufficient"
            ),
        },
        "evidence_record": _evidence_record(robust_results),
        "what_it_does_not_prove": [
            "truth of real-world sources",
            "live retrieval quality",
            "production research or decision quality",
            "generalization beyond this synthetic claim set",
        ],
    }

    if not summary["robust_evaluator"]["all_cases_correct"]:
        raise AssertionError("The robust evaluator must classify every case.")
    if not summary["negative_control"]["robust_evaluator_caught"]:
        raise AssertionError("The robust evaluator must catch the negative control.")
    if summary["negative_control"]["weak_evaluator_caught"]:
        raise AssertionError("The weak evaluator should miss the negative control.")
    if "related-not-enough-001" not in weak_false_passes:
        raise AssertionError("The weak evaluator must produce the seeded false pass.")
    return summary


def main() -> int:
    args = _parse_args()
    if args.show_sources:
        print(json.dumps({"sources": [asdict(source) for source in SOURCES]}, indent=2))
    print(json.dumps(run_lab(), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

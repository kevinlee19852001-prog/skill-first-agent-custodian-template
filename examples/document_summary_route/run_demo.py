"""Public deterministic demo for provider-neutral skill-first route selection."""

from __future__ import annotations

import json
import os
from pathlib import Path

from skill_first_custodian.loader import CapabilityRegistry
from skill_first_custodian.resolver import CapabilityRequest, SkillFirstResolver

EXAMPLES_DIR = Path(__file__).resolve().parent


def load_registry() -> CapabilityRegistry:
    return CapabilityRegistry.from_yaml(EXAMPLES_DIR / "registry.yaml")


def load_request() -> CapabilityRequest:
    import yaml

    payload = yaml.safe_load((EXAMPLES_DIR / "request.yaml").read_text(encoding="utf-8"))
    return CapabilityRequest(
        request_id=payload["request_id"],
        request_type=payload["request_type"],
        required_capabilities=list(payload["required_capabilities"]),
        preferred_output=payload["preferred_output"],
        data_sensitivity=payload["data_sensitivity"],
        external_side_effects_requested=bool(payload["external_side_effects_requested"]),
        human_approval_required=bool(payload["human_approval_required"]),
    )


def run_demo() -> dict:
    registry = load_registry()
    resolver = SkillFirstResolver(registry)
    result = resolver.resolve(load_request())
    payload = {
        "resolution_status": result.resolution_status,
        "selected_route_id": result.selected_route_id,
        "selection_reason": result.selection_reason,
        "adapter_required": result.adapter_required,
        "review_only": result.review_only,
        "execution_allowed": result.execution_allowed,
        "human_approval_state": result.human_approval_state,
    }
    print(json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2))
    expected = json.loads((EXAMPLES_DIR / "expected_resolution.json").read_text(encoding="utf-8"))
    assert payload == expected, (payload, expected)
    assert result.execution_allowed is False
    assert result.review_only is True
    return payload


if __name__ == "__main__":
    run_demo()

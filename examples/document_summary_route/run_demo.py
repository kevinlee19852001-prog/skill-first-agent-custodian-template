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
        request_id=str(payload["request_id"]),
        request_type=str(payload["request_type"]),
        required_capabilities=list(payload["required_capabilities"]),
        preferred_output=str(payload["preferred_output"]),
        data_sensitivity=str(payload["data_sensitivity"]),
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
    print(payload)
    expected = expected = {
        "resolution_status": "RESOLVED",
        "selected_route_id": "installed_summary_skill",
        "selection_reason": "selected first eligible route in order: installed_skill",
        "adapter_required": False,
        "review_only": True,
        "execution_allowed": False,
        "human_approval_state": None,
    }
    assert payload == expected, (payload, expected)
    assert result.execution_allowed is False
    assert result.review_only is True
    return payload


if __name__ == "__main__":
    run_demo()

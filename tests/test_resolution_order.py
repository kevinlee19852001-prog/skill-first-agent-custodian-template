from pathlib import Path
from skill_first_custodian.loader import CapabilityRegistry
from skill_first_custodian.resolver import CapabilityRequest, SkillFirstResolver


def _registry() -> CapabilityRegistry:
    return CapabilityRegistry.from_yaml(Path(__file__).resolve().parent.parent / "examples/document_summary_route/registry.yaml")


def test_platform_capability_wins_when_eligible():
    registry = _registry()
    mutated = {
        route_id: {
            "route_id": route_id,
            "capability": entry.capability,
            "route_type": entry.route_type,
            "provider_label": entry.provider_label,
            "entrypoint": entry.entrypoint,
            "authority_level": entry.authority_level,
            "review_only": True,
            "enabled": True if route_id == "platform_document_summary" else entry.enabled,
            "constraints": list(entry.constraints),
        }
        for route_id, entry in registry.routes.items()
    }
    resolver = SkillFirstResolver(CapabilityRegistry.from_mapping(mutated))
    request = CapabilityRequest("req_platform", "summary", ["document_summary"], "json", "public", False, False)
    result = resolver.resolve(request)
    assert result.selected_route_id == "platform_document_summary"
    assert result.execution_allowed is False


def test_installed_skill_wins_when_platform_unavailable():
    registry = _registry()
    resolver = SkillFirstResolver(registry)
    request = CapabilityRequest("req_installed", "summary", ["document_summary"], "json", "public", False, False)
    result = resolver.resolve(request)
    assert result.selected_route_id == "installed_summary_skill"


def test_side_effect_request_produces_manual_decision():
    registry = _registry()
    resolver = SkillFirstResolver(registry)
    request = CapabilityRequest("req_side", "summary", ["document_summary"], "json", "public", True, False)
    result = resolver.resolve(request)
    assert result.resolution_status == "MANUAL_DECISION_REQUIRED"
    assert result.execution_allowed is False


def test_native_tool_selected_only_after_earlier_routes_fail():
    registry = _registry()
    mutated = {
        route_id: {
            "route_id": route_id,
            "capability": entry.capability,
            "route_type": entry.route_type,
            "provider_label": entry.provider_label,
            "entrypoint": entry.entrypoint,
            "authority_level": entry.authority_level,
            "review_only": True,
            "enabled": False,
            "constraints": list(entry.constraints),
        }
        for route_id, entry in registry.routes.items()
    }
    mutated["native_text_tool"]["enabled"] = True
    resolver = SkillFirstResolver(CapabilityRegistry.from_mapping(mutated))
    request = CapabilityRequest("req_native", "summary", ["document_summary"], "json", "public", False, False)
    result = resolver.resolve(request)
    assert result.selected_route_id == "native_text_tool"


def test_minimal_adapter_produces_decision_record_only():
    resolver = SkillFirstResolver(CapabilityRegistry.from_mapping({}))
    request = CapabilityRequest("req_adapter", "summary", ["unknown_capability"], "json", "public", False, False)
    result = resolver.resolve(request)
    assert result.resolution_status == "NO_APPROVED_ROUTE"
    assert result.adapter_required is True

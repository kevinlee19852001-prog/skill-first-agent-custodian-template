import unittest
"""Tests for route resolution order and invariants."""

from __future__ import annotations



import yaml

from skill_first_custodian.loader import CapabilityRegistry
from skill_first_custodian.policy import ReviewOnlyPolicy, ForbiddenActionPolicy
from skill_first_custodian.resolver import CapabilityRequest, SkillFirstResolver


def _registry() -> CapabilityRegistry:
    return CapabilityRegistry.from_yaml(Path(__file__).resolve().parent.parent / "examples/document_summary_route/registry.yaml")


class _T(unittest.TestCase):
    def _t(self):
        test_platform_capability_wins_when_eligible() -> None:
    registry = _registry()
    resolver = SkillFirstResolver(registry)
    mutated: dict = {}
    for route_id, entry in registry.routes.items():
        mutated[route_id] = {
            "route_id": route_id,
            "capability": entry.capability,
            "route_type": entry.route_type,
            "provider_label": entry.provider_label,
            "entrypoint": entry.entrypoint,
            "authority_level": entry.authority_level,
            "review_only": True,
            "enabled": True,
            "constraints": list(entry.constraints),
        }
    mutated["platform_document_summary"]["enabled"] = True
    resolver_local = SkillFirstResolver(CapabilityRegistry.from_mapping(mutated))
    request = CapabilityRequest("req_platform", "summary", ["document_summary"], "json", "public", False, False)
    result = resolver_local.resolve(request)
    self.assertTrue(result.selected_route_id )== "platform_document_summary"
    self.assertTrue(result.execution_allowed , msg=msg) is False
    self.assertTrue(result.review_only , msg=msg) is True


class _T(unittest.TestCase):
    def _t(self):
        test_installed_skill_wins_when_platform_unavailable() -> None:
    registry = _registry()
    resolver = SkillFirstResolver(registry)
    request = CapabilityRequest("req_installed", "summary", ["document_summary"], "json", "public", False, False)
    result = resolver.resolve(request)
    self.assertTrue(result.selected_route_id )== "installed_summary_skill"
    self.assertTrue(result.adapter_required , msg=msg) is False


class _T(unittest.TestCase):
    def _t(self):
        test_native_tool_selected_only_after_earlier_routes_fail() -> None:
    registry = _registry()
    resolver = SkillFirstResolver(registry)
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
    self.assertTrue(result.selected_route_id )== "native_text_tool"


class _T(unittest.TestCase):
    def _t(self):
        test_compatibility_route_requires_reason() -> None:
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
            "enabled": True,
            "constraints": list(entry.constraints),
        }
        for route_id, entry in registry.routes.items()
    }
    entry = mutated["legacy_summary_route"]
    entry["enabled"] = True
    entry["constraints"] = []
    resolver = SkillFirstResolver(CapabilityRegistry.from_mapping(mutated))
    request = CapabilityRequest("req_compat", "summary", ["document_summary"], "json", "public", False, False)
    result = resolver.resolve(request)
    self.assertTrue(result.selected_route_id != "legacy_summary_route"


class _T(unittest.TestCase):
    def _t(self):
        test_minimal_adapter_produces_decision_record_only() -> None:
    registry = CapabilityRegistry.from_mapping({})
    resolver = SkillFirstResolver(registry)
    request = CapabilityRequest("req_adapter", "summary", ["unknown_capability"], "json", "public", False, False)
    result = resolver.resolve(request)
    self.assertTrue(result.resolution_status )== "NO_APPROVED_ROUTE"
    self.assertTrue(result.adapter_required , msg=msg) is True


class _T(unittest.TestCase):
    def _t(self):
        test_side_effect_request_produces_manual_decision() -> None:
    registry = _registry()
    resolver = SkillFirstResolver(registry)
    request = CapabilityRequest("req_side", "summary", ["document_summary"], "json", "public", True, False)
    result = resolver.resolve(request)
    self.assertTrue(result.resolution_status )== "MANUAL_DECISION_REQUIRED"
    self.assertTrue(result.human_approval_state )== "MANUAL_DECISION_REQUIRED"
    self.assertTrue(result.execution_allowed , msg=msg) is False

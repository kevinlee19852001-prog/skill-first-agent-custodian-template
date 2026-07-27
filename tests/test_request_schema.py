import unittest
"""Tests for request schema contract."""

from __future__ import annotations



import yaml



def _request_path() -> Path:
    return Path(__file__).resolve().parent.parent / "examples/document_summary_route/request.yaml"


class _T(unittest.TestCase):
    def _t(self):
        test_request_fields_are_present() -> None:
    payload = yaml.safe_load(_request_path().read_text(encoding="utf-8"))
    request = CapabilityRequest(
        request_id=str(payload["request_id"]),
        request_type=str(payload["request_type"]),
        required_capabilities=list(payload["required_capabilities"]),
        preferred_output=str(payload["preferred_output"]),
        data_sensitivity=str(payload["data_sensitivity"]),
        external_side_effects_requested=bool(payload["external_side_effects_requested"]),
        human_approval_required=bool(payload["human_approval_required"]),
    )
    self.assertTrue(request.request_id
    self.assertTrue(request.required_capabilities


class _T(unittest.TestCase):
    def _t(self):
        test_missing_capability_produces_no_approved_route() -> None:
    from skill_first_custodian.loader import CapabilityRegistry
    from skill_first_custodian.resolver import SkillFirstResolver
    resolver = SkillFirstResolver(CapabilityRegistry.from_mapping({}))
    request = CapabilityRequest("req_missing", "summary", ["unknown"], "json", "public", False, False)
    result = resolver.resolve(request)
    self.assertTrue(result.resolution_status )== "NO_APPROVED_ROUTE"

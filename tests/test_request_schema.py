from pathlib import Path
import yaml
from skill_first_custodian.resolver import CapabilityRequest


def _request_path() -> Path:
    return Path(__file__).resolve().parent.parent / "examples/document_summary_route/request.yaml"


def test_request_fields_are_present():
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
    assert request.request_id
    assert request.required_capabilities


def test_missing_capability_produces_no_approved_route():
    from skill_first_custodian.loader import CapabilityRegistry
    from skill_first_custodian.resolver import SkillFirstResolver
    resolver = SkillFirstResolver(CapabilityRegistry.from_mapping({}))
    request = CapabilityRequest("req_missing", "summary", ["unknown"], "json", "public", False, False)
    result = resolver.resolve(request)
    assert result.resolution_status == "NO_APPROVED_ROUTE"

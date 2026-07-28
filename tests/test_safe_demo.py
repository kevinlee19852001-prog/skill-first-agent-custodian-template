from pathlib import Path

from skill_first_custodian.loader import CapabilityRegistry
from skill_first_custodian.resolver import CapabilityRequest, SkillFirstResolver
from skill_first_custodian.policy import ReviewOnlyPolicy, ForbiddenActionPolicy
from skill_first_custodian.validator import CapabilityRegistryValidator

EXAMPLES_DIR = Path(__file__).resolve().parent.parent / "examples/document_summary_route"


def test_imports_are_resolvable():
    assert CapabilityRegistry
    assert SkillFirstResolver
    assert ReviewOnlyPolicy


def test_safe_demo_deterministic():
    registry = CapabilityRegistry.from_yaml(EXAMPLES_DIR / "registry.yaml")
    resolver = SkillFirstResolver(registry)
    request = CapabilityRequest(
        "req_doc_summary_01",
        "generic_document_summary",
        ["document_summary"],
        "json",
        "public",
        False,
        False,
    )
    result = resolver.resolve(request)
    assert result.resolution_status == "RESOLVED"
    assert result.selected_route_id == "installed_summary_skill"
    assert result.execution_allowed is False
    assert result.review_only is True


def test_side_effect_negative_demo():
    registry = CapabilityRegistry.from_yaml(EXAMPLES_DIR / "registry.yaml")
    resolver = SkillFirstResolver(registry)
    request = CapabilityRequest("req_side", "generic_document_summary", ["document_summary"], "json", "public", True, False)
    result = resolver.resolve(request)
    assert result.resolution_status == "MANUAL_DECISION_REQUIRED"
    assert result.human_approval_state == "MANUAL_DECISION_REQUIRED"
    assert result.execution_allowed is False
    assert result.review_only is True


def test_review_only_policy_is_immutable():
    assert ReviewOnlyPolicy.execution_allowed() is False
    assert ReviewOnlyPolicy.side_effect_triggered() is False


def test_forbidden_actions_preserved():
    policy = ForbiddenActionPolicy()
    for action in ["automatic_order", "force_push"]:
        assert policy.is_forbidden(action)


def test_registry_validator_passes():
    registry = CapabilityRegistry.from_yaml(EXAMPLES_DIR / "registry.yaml")
    validator = CapabilityRegistryValidator()
    payload = {
        route_id: {
            "capability": entry.capability,
            "route_type": entry.route_type,
            "provider_label": entry.provider_label,
            "entrypoint": entry.entrypoint,
            "authority_level": entry.authority_level,
            "review_only": True,
            "enabled": entry.enabled,
            "constraints": list(entry.constraints),
        }
        for route_id, entry in registry.routes.items()
    }
    assert validator.validate_registry_payload(payload) == []

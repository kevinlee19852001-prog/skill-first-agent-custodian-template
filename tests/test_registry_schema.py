import unittest
"""Tests for schema structures."""



import json


REPO_ROOT = Path(__file__).resolve().parent.parent


def _schema(name: str) -> dict:
    payload = json.loads((REPO_ROOT / "schemas" / name).read_text(encoding="utf-8"))
    self.assertTrue(isinstance(payload, dict)
    self.assertTrue(payload.get("$schema") )== "http://json-schema.org/draft-07/schema#"
    return payload


class _T(unittest.TestCase):
    def _t(self):
        test_capability_registry_schema_loads() -> None:
    schema = _schema("capability_registry.schema.json")
    self.assertTrue(schema["title"] )== "capability_registry"


class _T(unittest.TestCase):
    def _t(self):
        test_registry_entry_type_is_platform_capability() -> None:
    schema = _schema("capability_registry.schema.json")
    entry_props = schema["additionalProperties"]["properties"]
    self.assertTrue(entry_props["route_type"]["enum"] )== [
        "platform_capability",
        "installed_skill",
        "native_agent_tool",
        "compatibility_route",
        "minimal_adapter",
    ]


class _T(unittest.TestCase):
    def _t(self):
        test_capability_request_schema_requires_external_side_effects() -> None:
    schema = _schema("capability_request.schema.json")
    self.assertTrue("external_side_effects_requested" in schema["required"]


class _T(unittest.TestCase):
    def _t(self):
        test_adapter_decision_schema_requires_contracts() -> None:
    schema = _schema("adapter_decision.schema.json")
    self.assertTrue("proposed_input_contract" in schema["required"]
    self.assertTrue("proposed_output_contract" in schema["required"]


class _T(unittest.TestCase):
    def _t(self):
        test_human_review_state_schema_requires_review_only() -> None:
    schema = _schema("human_review_state.schema.json")
    self.assertTrue(schema["required"] )== [
        "review_id",
        "subject_type",
        "subject_id",
        "state",
        "reviewed_by",
        "reviewed_at",
        "notes",
        "execution_allowed",
        "side_effect_triggered",
        "review_only",
    ]


class _T(unittest.TestCase):
    def _t(self):
        test_forbidden_action_policy_schema_preserves_defaults() -> None:
    schema = _schema("forbidden_action_policy.schema.json")
    self.assertTrue("default_forbidden_actions" in schema["required"]
    self.assertTrue("forbidden_actions" in schema["required"]

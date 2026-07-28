from pathlib import Path
import json

REPO_ROOT = Path(__file__).resolve().parent.parent


def _schema(name: str) -> dict:
    payload = json.loads((REPO_ROOT / "schemas" / name).read_text(encoding="utf-8"))
    assert isinstance(payload, dict)
    return payload


def test_capability_registry_schema_loads():
    schema = _schema("capability_registry.schema.json")
    assert schema["title"] == "capability_registry"


def test_capability_request_schema_requires_external_side_effects():
    schema = _schema("capability_request.schema.json")
    assert "external_side_effects_requested" in schema["required"]


def test_adapter_decision_schema_requires_contracts():
    schema = _schema("adapter_decision.schema.json")
    assert "proposed_input_contract" in schema["required"]
    assert "proposed_output_contract" in schema["required"]


def test_human_review_state_schema_requires_review_only():
    schema = _schema("human_review_state.schema.json")
    assert schema["required"] == [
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


def test_provider_claims_fail_publication():
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    assert "This project is a provider-neutral reference template" in readme
    prohibited = ["official Hermes", "Hermes component", "built for Hermes", "Hermes-only"]
    for token in prohibited:
        assert token not in readme, f"prohibited provider claim found: {token}"


def test_private_project_identifiers_absent():
    private_id_tokens = tuple(f"K{number}" for number in (29, 17, 20, 22, 28))
    for path in REPO_ROOT.rglob("*"):
        relative = path.relative_to(REPO_ROOT)
        if path.is_dir() or any(
            part in {".git", "__pycache__", ".publication_reports"}
            for part in relative.parts
        ):
            continue
        text = path.read_bytes()
        for token in private_id_tokens:
            if token.encode("ascii") in text:
                raise AssertionError(f"private project identifier found in public file {path}: {token}")

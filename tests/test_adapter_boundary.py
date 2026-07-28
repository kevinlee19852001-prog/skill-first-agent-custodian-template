from dataclasses import asdict
from skill_first_custodian.policy import MinimalAdapterDecision


def test_minimal_adapter_is_proposal_only():
    decision = MinimalAdapterDecision(
        adapter_request_id="adapter_001",
        missing_capability="web_search",
        why_existing_routes_failed=["platform_web_search", "installed_search_skill"],
        proposed_input_contract={"prompt": "string"},
        proposed_output_contract={"result": "string"},
        allowed_mutation=["review_only_schema_addition"],
        forbidden_actions=["automatic_publish"],
    )
    payload = asdict(decision)
    assert payload["review_only"] is True
    assert payload["human_approval_state"] == "PENDING_REVIEW"
    assert payload["allowed_mutation"] == ["review_only_schema_addition"]
    assert payload["forbidden_actions"] == ["automatic_publish"]
    assert "execution_allowed" not in payload

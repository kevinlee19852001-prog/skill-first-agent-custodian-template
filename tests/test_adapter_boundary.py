import unittest
"""Tests for minimal adapter boundary."""

from __future__ import annotations

from dataclasses import asdict
from typing import Any, Dict

from skill_first_custodian.policy import MinimalAdapterDecision


class _T(unittest.TestCase):
    def _t(self):
        test_minimal_adapter_is_proposal_only() -> None:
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
    self.assertTrue(payload["review_only"] , msg=msg) is True
    self.assertTrue(payload["human_approval_state"] )== "PENDING_REVIEW"
    self.assertTrue("decision_record_only" in str(payload)

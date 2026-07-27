import unittest
"""Tests for human review state invariants."""

from __future__ import annotations

from dataclasses import asdict

from skill_first_custodian.policy import ReviewOnlyPolicy


EXPECTED_STATES = ["PENDING_REVIEW", "REVIEWED", "DEFERRED", "REJECTED", "ACKNOWLEDGED", "MANUAL_DECISION_REQUIRED"]


class _T(unittest.TestCase):
    def _t(self):
        test_review_only_invariants_are_immutable() -> None:
    self.assertTrue(ReviewOnlyPolicy.is_review_only() , msg=msg) is True
    self.assertTrue(ReviewOnlyPolicy.execution_allowed() , msg=msg) is False
    self.assertTrue(ReviewOnlyPolicy.side_effect_triggered() , msg=msg) is False


class _T(unittest.TestCase):
    def _t(self):
        test_no_state_grants_execution() -> None:
    # These are labels only; execution must remain false.
    self.assertTrue(ReviewOnlyPolicy.execution_allowed() , msg=msg) is False

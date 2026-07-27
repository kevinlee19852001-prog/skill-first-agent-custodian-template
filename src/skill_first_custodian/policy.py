"""Review-only policy and minimal adapter decision model."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import List, Optional


DEFAULT_FORBIDDEN_ACTIONS: List[str] = [
    "automatic_account_action",
    "automatic_order",
    "automatic_rebalance",
    "automatic_publish",
    "credential_export",
    "credential_print",
    "scheduler_mutation",
    "runtime_core_mutation",
    "browser_session_export",
    "destructive_delete_without_approval",
    "direct_main_push",
    "force_push",
]


@dataclass(frozen=True)
class MinimalAdapterDecision:
    adapter_request_id: str
    missing_capability: str
    why_existing_routes_failed: List[str]
    proposed_input_contract: dict
    proposed_output_contract: dict
    allowed_mutation: List[str]
    forbidden_actions: List[str]
    review_only: bool = True
    human_approval_state: str = "PENDING_REVIEW"


class ReviewOnlyPolicy:
    """Encodes review-only invariants."""

    @staticmethod
    def is_review_only() -> bool:
        return True

    @staticmethod
    def execution_allowed() -> bool:
        return False

    @staticmethod
    def side_effect_triggered() -> bool:
        return False


class ForbiddenActionPolicy:
    """Default forbidden action model."""

    def __init__(self, project_specific_additions: Optional[List[str]] = None) -> None:
        self.forbidden_actions = list(DEFAULT_FORBIDDEN_ACTIONS)
        if project_specific_additions:
            for action in project_specific_additions:
                if action not in self.forbidden_actions:
                    self.forbidden_actions.append(action)

    def is_forbidden(self, action: str) -> bool:
        return action in self.forbidden_actions

    def to_dict(self) -> dict:
        return {
            "default_forbidden_actions": list(DEFAULT_FORBIDDEN_ACTIONS),
            "project_specific": [],
            "is_forbidden": lambda action: action in self.forbidden_actions,
        }


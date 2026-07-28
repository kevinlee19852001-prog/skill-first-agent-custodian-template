from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

from .loader import CapabilityRegistry, ROUTE_TYPES

ROUTE_ORDER: Tuple[str, ...] = (
    "platform_capability",
    "installed_skill",
    "native_agent_tool",
    "compatibility_route",
    "minimal_adapter",
)


@dataclass(frozen=True)
class EvaluatedRoute:
    route_id: Optional[str]
    route_type: Optional[str]
    eligible: bool
    selected: bool
    reason: str


@dataclass(frozen=True)
class ResolutionResult:
    resolution_status: str
    selected_route_id: Optional[str]
    selection_reason: str
    evaluated_routes: List[EvaluatedRoute]
    adapter_required: bool
    review_only: bool
    execution_allowed: bool
    human_approval_state: Optional[str] = None


@dataclass(frozen=True)
class MinimalAdapterDecision:
    adapter_request_id: str
    missing_capability: str
    why_existing_routes_failed: List[str]
    proposed_input_contract: Dict[str, object]
    proposed_output_contract: Dict[str, object]
    allowed_mutation: List[str]
    forbidden_actions: List[str]
    review_only: bool = True
    human_approval_state: str = "PENDING_REVIEW"


@dataclass(frozen=True)
class CapabilityRequest:
    request_id: str
    request_type: str
    required_capabilities: List[str]
    preferred_output: str
    data_sensitivity: str
    external_side_effects_requested: bool
    human_approval_required: bool


class SkillFirstResolver:
    def __init__(self, registry: CapabilityRegistry) -> None:
        self.registry = registry

    def resolve(self, request: CapabilityRequest) -> ResolutionResult:
        evaluated_routes: List[EvaluatedRoute] = []
        selected_route = None
        for route_type in ROUTE_ORDER:
            for route in self.registry.routes.values():
                if route.route_type != route_type:
                    continue
                eligible = (
                    route.enabled
                    and route.authority_level == "review_only"
                    and route.capability in request.required_capabilities
                )
                evaluated_routes.append(
                    EvaluatedRoute(
                        route_id=route.route_id,
                        route_type=route.route_type,
                        eligible=eligible,
                        selected=eligible and selected_route is None,
                        reason="selected" if eligible and selected_route is None else "eligible-but-not-first",
                    )
                )
                if eligible and selected_route is None:
                    selected_route = route
        if selected_route is None:
            return ResolutionResult(
                resolution_status="NO_APPROVED_ROUTE",
                selected_route_id=None,
                selection_reason="no eligible route in fixed order",
                evaluated_routes=evaluated_routes,
                adapter_required=True,
                review_only=True,
                execution_allowed=False,
                human_approval_state="MANUAL_DECISION_REQUIRED",
            )
        if request.external_side_effects_requested:
            return ResolutionResult(
                resolution_status="MANUAL_DECISION_REQUIRED",
                selected_route_id=selected_route.route_id,
                selection_reason="side-effect request cannot be auto-routed",
                evaluated_routes=evaluated_routes,
                adapter_required=False,
                review_only=True,
                execution_allowed=False,
                human_approval_state="MANUAL_DECISION_REQUIRED",
            )
        return ResolutionResult(
            resolution_status="RESOLVED",
            selected_route_id=selected_route.route_id,
            selection_reason=f"selected first eligible route in order: {selected_route.route_type}",
            evaluated_routes=evaluated_routes,
            adapter_required=False,
            review_only=True,
            execution_allowed=False,
            human_approval_state="PENDING_REVIEW" if request.human_approval_required else None,
        )

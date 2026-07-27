"""Capability registry loader."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml


ROUTE_TYPES = (
    "platform_capability",
    "installed_skill",
    "native_agent_tool",
    "compatibility_route",
    "minimal_adapter",
)
AUTHORITY_LEVELS = ("review_only", "execution_allowed")


@dataclass(frozen=True)
class RouteEntry:
    route_id: str
    capability: str
    route_type: str
    provider_label: str
    entrypoint: str
    authority_level: str
    review_only: bool = True
    enabled: bool = True
    constraints: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if self.route_type not in ROUTE_TYPES:
            raise ValueError(f"route_type must be one of {sorted(ROUTE_TYPES)}: {self.route_type}")
        if self.authority_level not in AUTHORITY_LEVELS:
            raise ValueError(f"authority_level must be one of {sorted(AUTHORITY_LEVELS)}: {self.authority_level}")
        if self.authority_level == "execution_allowed":
            raise ValueError("v0.1.0 does not allow execution authority in registry")


class CapabilityRegistry:
    """Immutable capability registry definition."""

    def __init__(self, registry: Dict[str, RouteEntry]) -> None:
        self.routes = dict(registry)

    @classmethod
    def from_yaml(cls, path: Path) -> CapabilityRegistry:
        payload = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise TypeError("registry root must be a mapping")
        registry = {}
        for route_id, entry in payload.items():
            registry[route_id] = RouteEntry(
                route_id=route_id,
                capability=entry["capability"],
                route_type=entry["route_type"],
                provider_label=entry.get("provider_label", "generic"),
                entrypoint=entry.get("entrypoint", ""),
                authority_level=entry.get("authority_level", "review_only"),
                review_only=bool(entry.get("review_only", True)),
                enabled=bool(entry.get("enabled", True)),
                constraints=tuple(entry.get("constraints", []) or []),
            )
        return cls(registry=registry)

    @classmethod
    def from_mapping(cls, payload: Dict[str, Any]) -> CapabilityRegistry:
        registry: Dict[str, RouteEntry] = {}
        for route_id, entry in payload.items():
            registry[route_id] = RouteEntry(
                route_id=route_id,
                capability=entry["capability"],
                route_type=entry["route_type"],
                provider_label=entry.get("provider_label", "generic"),
                entrypoint=entry.get("entrypoint", ""),
                authority_level=entry.get("authority_level", "review_only"),
                review_only=bool(entry.get("review_only", True)),
                enabled=bool(entry.get("enabled", True)),
                constraints=tuple(entry.get("constraints", []) or []),
            )
        return cls(registry=registry)

    def eligible_routes(self, capability: str) -> List[RouteEntry]:
        return [route for route in self.routes.values() if route.capability == capability and route.enabled]

    def route_types(self) -> List[str]:
        return [route.route_type for route in self.routes.values()]

    def sha256(self) -> str:
        blob = "\n".join(
            f"{route.route_id}:{route.route_type}:{route.capability}:{int(route.enabled)}"
            for route in sorted(self.routes.values(), key=lambda item: item.route_id)
        ).encode("utf-8")
        return hashlib.sha256(blob).hexdigest()

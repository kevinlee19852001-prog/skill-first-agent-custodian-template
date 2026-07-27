"""Validate capability registry structure and runtime properties."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from .loader import CapabilityRegistry, ROUTE_TYPES


class CapabilityRegistryValidator:
    allowed_route_types = set(ROUTE_TYPES)

    def validate_registry_payload(self, payload: Dict[str, Any]) -> List[str]:
        findings: List[str] = []
        if not isinstance(payload, dict):
            findings.append("registry root must be a mapping")
            return findings
        for route_id, entry in payload.items():
            if not isinstance(entry, dict):
                findings.append(f"{route_id}: entry must be a mapping")
                continue
            if entry.get("authority_level") == "execution_allowed":
                findings.append(f"{route_id}: execution authority is forbidden in v0.1.0")
        return findings

    def validate_registry_path(self, path: str) -> List[str]:
        import yaml
        payload = yaml.safe_load(path)
        return self.validate_registry_payload(payload)

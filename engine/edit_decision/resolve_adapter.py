"""Resolve integration boundary. No direct Resolve API calls are assumed here."""
from typing import Protocol, Any
class ResolveAdapter(Protocol):
    def inspect_active_timeline(self) -> dict[str, Any]: ...
    def apply_approved_operation(self, operation: dict[str, Any], expected_fingerprint: str) -> dict[str, Any]: ...
    def submit_native_render(self, settings: dict[str, Any], expected_fingerprint: str) -> dict[str, Any]: ...
class UnavailableResolveAdapter:
    def inspect_active_timeline(self) -> dict[str, Any]: return {"state_scope": "unavailable", "limitations": ["No Resolve connector is configured."]}
    def apply_approved_operation(self, operation: dict[str, Any], expected_fingerprint: str) -> dict[str, Any]: raise RuntimeError("Resolve integration unavailable; no timeline operation was applied.")
    def submit_native_render(self, settings: dict[str, Any], expected_fingerprint: str) -> dict[str, Any]: raise RuntimeError("Resolve integration unavailable; render manually in DaVinci Resolve.")

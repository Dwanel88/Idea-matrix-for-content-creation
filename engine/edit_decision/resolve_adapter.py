"""Resolve integration boundary. A concrete local adapter must implement live inspection."""
from typing import Protocol, Any
from .timeline_authority import TimelineAuthorityGuard
class ResolveAdapter(Protocol):
    def capabilities(self) -> dict[str, Any]: ...
    def inspect_active_timeline(self) -> dict[str, Any]: ...
    def apply_approved_operation(self, operation: dict[str, Any], expected_fingerprint: str) -> dict[str, Any]: ...
    def submit_native_render(self, settings: dict[str, Any], expected_fingerprint: str) -> dict[str, Any]: ...
    def inspect_render_job(self, job_id: str) -> dict[str, Any]: ...
class SafeResolveGateway:
    """Policy wrapper; delegates only after live-state freshness and approval checks."""
    def __init__(self, adapter: ResolveAdapter): self.adapter=adapter; self.guard=TimelineAuthorityGuard()
    def capabilities(self): return self.adapter.capabilities()
    def apply(self, operation: dict, expected_fingerprint: str, approved: bool):
        if not approved: raise PermissionError("Editor approval is required.")
        live=self.adapter.inspect_active_timeline(); check=self.guard.inspect_for_operation(expected_fingerprint=expected_fingerprint,current_state=live,operation_is_destructive=True)
        if not check.allowed: raise RuntimeError(check.reason)
        return self.adapter.apply_approved_operation(operation,expected_fingerprint)
    def render(self, settings: dict, expected_fingerprint: str, approved: bool):
        if not approved: raise PermissionError("Editor approval is required for an IDEA MATRIX-initiated render.")
        live=self.adapter.inspect_active_timeline(); check=self.guard.inspect_for_operation(expected_fingerprint=expected_fingerprint,current_state=live,operation_is_destructive=False)
        if not check.allowed: raise RuntimeError(check.reason)
        return self.adapter.submit_native_render(settings,expected_fingerprint)
class UnavailableResolveAdapter:
    def capabilities(self): return {"connected":False,"timeline_read":False,"timeline_write":False,"render_control":False,"reason":"No concrete Resolve connector is configured."}
    def inspect_active_timeline(self): return {"state_scope":"unavailable","limitations":["No Resolve connector is configured."]}
    def apply_approved_operation(self, operation, expected_fingerprint): raise RuntimeError("Resolve integration unavailable; no timeline operation was applied.")
    def submit_native_render(self, settings, expected_fingerprint): raise RuntimeError("Resolve integration unavailable; render manually in DaVinci Resolve.")
    def inspect_render_job(self, job_id): raise RuntimeError("Resolve integration unavailable; render job cannot be inspected.")

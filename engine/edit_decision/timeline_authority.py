"""Safety checks enforcing the Live Timeline Authority Principle."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any
@dataclass
class TimelineCheck:
    allowed: bool
    reason: str
    changed_since_snapshot: bool | None = None
class TimelineAuthorityGuard:
    """Fail closed when an operation cannot be reconciled with the current timeline."""
    def inspect_for_operation(self, *, expected_fingerprint: str | None, current_state: dict[str, Any] | None, operation_is_destructive: bool = False) -> TimelineCheck:
        if not current_state: return TimelineCheck(False, "Current Resolve timeline state is unavailable; no operation may be applied.")
        scope = current_state.get("state_scope", "unavailable")
        if scope != "live": return TimelineCheck(False, f"Live timeline verification unavailable (state_scope={scope}); use Resolve manually or reconnect.")
        actual = current_state.get("fingerprint")
        if not actual: return TimelineCheck(False, "Live timeline fingerprint is missing; operation cannot be safely reconciled.")
        changed = expected_fingerprint is not None and actual != expected_fingerprint
        if changed and operation_is_destructive: return TimelineCheck(False, "Timeline changed since the plan was prepared. Reinspect and obtain renewed approval.", True)
        if changed: return TimelineCheck(False, "Timeline changed since the plan was prepared. Reconcile targets and obtain renewed approval.", True)
        return TimelineCheck(True, "Live timeline matches the approved snapshot.", False)
    @staticmethod
    def manual_override(decision: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
        result = dict(decision); result["status"] = "overridden"; result["editor_override"] = dict(override); result["override_authority"] = "editor"
        return result

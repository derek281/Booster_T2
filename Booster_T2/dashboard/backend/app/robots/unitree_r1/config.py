"""Unitree R1 configuration fields (Stage 31): declared by the Unitree adapter, read-only.

The network interface, the "initialize DDS" request, the project root and the
audit switch come from the R1 runtime factory's configuration, which reads
the environment only: reading them never builds ``R1Robot`` or touches DDS.
They are environment-owned (set when the backend starts); whether DDS is
actually owned, and the R1 session's initialized / armed state, are runtime
facts in the protected section.
"""

from __future__ import annotations

from typing import Callable

from app.config.schema import ENV_OWNED, FieldSpec
from app.robots.unitree_r1.runtime import INITIALIZE_DDS_ENV, INTERFACE_ENV, WORKSPACE_ENV, UnitreeR1RuntimeConfig

UNITREE_R1_ID = "unitree_r1"


def unitree_config_fields(config: Callable[[], UnitreeR1RuntimeConfig]) -> list[FieldSpec]:
    def spec(key: str, label: str, type_: str, read, default, **kw) -> FieldSpec:  # type: ignore[no-untyped-def]
        return FieldSpec(f"{UNITREE_R1_ID}.{key}", UNITREE_R1_ID, label, type_, lambda s: read(), default, robot_id=UNITREE_R1_ID, **kw)

    return [
        spec("network_interface", "Network interface", "str", lambda: config().network_interface or "", "", env=INTERFACE_ENV,
             read_only_reason=ENV_OWNED, description="The NIC connected to the R1 (empty = not configured)"),
        spec("initialize_dds", "Initialize DDS (requested)", "bool", lambda: config().initialize_dds, False, env=INITIALIZE_DDS_ENV,
             read_only_reason=ENV_OWNED, description="Whether this process may initialize DDS for that interface"),
        spec("workspace", "Unitree R1 project", "path", lambda: str(config().workspace), "", env=WORKSPACE_ENV,
             read_only_reason=ENV_OWNED),
        spec("audit_enabled", "R1 command audit", "bool", lambda: config().audit_enabled, True,
             read_only_reason="The R1 project's own audit (read-only in the dashboard)"),
    ]

"""Bundle dataclasses that group cohesive subsystems of JarvisSystem."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from personaljarvis.agents._stubs import BaseAgent
    from personaljarvis.agents.executor import AgentExecutor
    from personaljarvis.agents.manager import AgentManager
    from personaljarvis.agents.scheduler import AgentScheduler
    from personaljarvis.scheduler.scheduler import TaskScheduler
    from personaljarvis.scheduler.store import SchedulerStore
    from personaljarvis.security.audit import AuditLogger
    from personaljarvis.security.boundary import BoundaryGuard
    from personaljarvis.security.capabilities import CapabilityPolicy
    from personaljarvis.telemetry.gpu_monitor import GpuMonitor
    from personaljarvis.telemetry.store import TelemetryStore
    from personaljarvis.traces.collector import TraceCollector
    from personaljarvis.traces.store import TraceStore


@dataclass
class SecurityContext:
    """Security policy, audit, and boundary enforcement."""

    capability_policy: Optional[CapabilityPolicy] = None
    audit_logger: Optional[AuditLogger] = None
    boundary_guard: Optional[BoundaryGuard] = None
    rate_limiter: Optional[Any] = None


@dataclass
class Observability:
    """Telemetry, traces, and hardware monitoring."""

    telemetry_store: Optional[TelemetryStore] = None
    trace_store: Optional[TraceStore] = None
    trace_collector: Optional[TraceCollector] = None
    gpu_monitor: Optional[GpuMonitor] = None


@dataclass
class AgentRuntime:
    """Active agent and agent lifecycle managers."""

    agent: Optional[BaseAgent] = None
    agent_name: str = ""
    manager: Optional[AgentManager] = None
    scheduler: Optional[AgentScheduler] = None
    executor: Optional[AgentExecutor] = None


@dataclass
class Scheduling:
    """Task scheduler and its persistent store."""

    store: Optional[SchedulerStore] = None
    runner: Optional[TaskScheduler] = None

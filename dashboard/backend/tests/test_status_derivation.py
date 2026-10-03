from app.models.status import BridgeStatus, ExecutionState, Freshness, TeleopState, TeleopStatus
from app.robots.booster_t2.status_service import derive_execution


def fresh(stale=False, received=True):
    return Freshness(received=received, stale=stale, age_ms=10, last_update=1.0, stale_after_ms=1000)


def bridge(enabled, **kw):
    return BridgeStatus(execution_enabled=enabled, freshness=kw.get("f", fresh()))


def teleop(dry_run=True, requested=False, f=None):
    return TeleopStatus(state=TeleopState.DRY_RUN, dry_run_only=dry_run,
                        execute_requested=requested, freshness=f or fresh())


def test_dry_run_default():
    assert derive_execution(bridge(False), teleop()) == ExecutionState.DRY_RUN


def test_requested_is_not_executing():
    assert derive_execution(bridge(False), teleop(requested=True)) == ExecutionState.EXEC_REQUESTED


def test_executing_requires_bridge_and_teleop():
    assert derive_execution(bridge(True), teleop(dry_run=True)) == ExecutionState.DRY_RUN
    assert derive_execution(bridge(False), teleop(dry_run=False)) == ExecutionState.DRY_RUN
    assert derive_execution(bridge(True), teleop(dry_run=False)) == ExecutionState.EXECUTING


def test_stale_teleop_never_executing():
    stale_teleop = teleop(dry_run=False, f=fresh(stale=True))
    assert derive_execution(bridge(True), stale_teleop) == ExecutionState.DRY_RUN


def test_stale_or_missing_bridge():
    assert derive_execution(bridge(True, f=fresh(stale=True)), teleop()) == ExecutionState.STALE
    assert derive_execution(bridge(None, f=fresh(received=False)), teleop()) == ExecutionState.UNAVAILABLE


def _alerts_for(deadman):
    import time

    from app.models.status import DataSource, Link, LinkState
    from app.robots.booster_t2.ros.topic_cache import TopicCache
    from app.config.settings import Settings
    from app.robots.booster_t2.robot_translator import translate_robot_state
    from app.robots.booster_t2.status_service import derive_alerts

    teleop_status = TeleopStatus(
        state=TeleopState.STOP_REQUIRED, reason="WATCHDOG_TIMEOUT", deadman=deadman,
        stop_required=True, freshness=fresh(),
    )
    robot = translate_robot_state(TopicCache(), Settings(), Link(state=LinkState.MOCK, detail=""), DataSource.MOCK, time.monotonic())
    ros = Link(state=LinkState.MOCK, detail="")
    return [a.message for a in derive_alerts(DataSource.MOCK, ros, bridge(False), teleop_status, robot)]


def test_watchdog_timeout_warns_only_while_deadman_held():
    assert "Stop required: WATCHDOG_TIMEOUT" in _alerts_for(deadman=True)
    assert "Stop required: WATCHDOG_TIMEOUT" not in _alerts_for(deadman=False)

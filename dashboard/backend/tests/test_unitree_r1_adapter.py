"""Section 36B Unitree R1 common-dashboard adapter tests."""

from app.robots.unitree_r1 import (
    UnitreeR1Adapter,
)


class FakeCommandManager:
    def __init__(self):
        self.calls = []

    def execute(
        self,
        command,
        **kwargs,
    ):
        self.calls.append(
            (
                command,
                kwargs,
            )
        )

        return {
            "accepted": True,
            "command": command,
            "kwargs": kwargs,
        }


class FakeRuntime:
    def __init__(
        self,
        *,
        enable_commands=False,
    ):
        self.enable_commands = (
            bool(
                enable_commands
            )
        )
        self.command = (
            FakeCommandManager()
        )

    def get_system_status(self):
        return {
            "fake_runtime": True,
            "enable_commands": (
                self.enable_commands
            ),
        }


class RuntimeFactory:
    def __init__(self):
        self.calls = []
        self.instances = []

    def __call__(
        self,
        *,
        enable_commands=False,
    ):
        self.calls.append(
            {
                "enable_commands": (
                    enable_commands
                )
            }
        )

        runtime = FakeRuntime(
            enable_commands=(
                enable_commands
            )
        )

        self.instances.append(
            runtime
        )

        return runtime


def test_descriptor_preserves_pending_selection_state():
    adapter = UnitreeR1Adapter()

    descriptor = adapter.descriptor

    assert descriptor.id == "unitree_r1"
    assert descriptor.adapter == "UnitreeR1Adapter"

    # Section 36B implements the runtime boundary but does not yet make
    # Unitree selectable in the shared dashboard.
    assert (
        descriptor.integration_state
        == "integration_pending"
    )


def test_descriptor_reports_implemented_runtime_capabilities():
    adapter = UnitreeR1Adapter()

    capabilities = (
        adapter.descriptor.capabilities
    )

    assert capabilities.telemetry is True
    assert capabilities.teleop is True
    assert capabilities.motions is True
    assert capabilities.sensors is True

    assert capabilities.perception is False
    assert capabilities.navigation is False
    assert capabilities.manipulation is False
    assert capabilities.audio is False
    assert capabilities.ai is False


def test_runtime_is_lazy():
    factory = RuntimeFactory()

    adapter = UnitreeR1Adapter(
        runtime_factory=factory,
    )

    assert adapter.runtime_loaded is False
    assert factory.calls == []

    status = adapter.get_runtime_status()

    assert status["runtime_loaded"] is False
    assert status["runtime_status"] == "not_loaded"

    # Merely requesting dashboard status must not create hardware runtime.
    assert factory.calls == []


def test_commands_disabled_by_default_without_runtime_creation():
    factory = RuntimeFactory()

    adapter = UnitreeR1Adapter(
        runtime_factory=factory,
    )

    try:
        adapter.execute_command(
            "start"
        )
    except PermissionError as exc:
        assert (
            "command execution is disabled"
            in str(exc)
        )
    else:
        raise AssertionError(
            "disabled Unitree command was not rejected"
        )

    # Safety property:
    # rejected commands must not even instantiate the Unitree runtime.
    assert factory.calls == []
    assert adapter.runtime_loaded is False


def test_enabled_adapter_uses_existing_runtime_command_dispatcher():
    factory = RuntimeFactory()

    adapter = UnitreeR1Adapter(
        runtime_factory=factory,
        command_execution_enabled=True,
    )

    result = adapter.execute_command(
        "move",
        vx=0.1,
        vy=0.0,
        omega=0.0,
    )

    assert result["accepted"] is True
    assert result["command"] == "move"

    assert len(
        factory.calls
    ) == 1

    assert (
        factory.calls[0][
            "enable_commands"
        ]
        is True
    )

    runtime = (
        factory.instances[0]
    )

    assert runtime.command.calls == [
        (
            "move",
            {
                "vx": 0.1,
                "vy": 0.0,
                "omega": 0.0,
            },
        )
    ]


def test_runtime_is_reused_after_first_creation():
    factory = RuntimeFactory()

    adapter = UnitreeR1Adapter(
        runtime_factory=factory,
        command_execution_enabled=True,
    )

    adapter.execute_command(
        "start"
    )

    adapter.execute_command(
        "wave_hand",
        continuous=False,
    )

    assert len(
        factory.calls
    ) == 1

    assert len(
        factory.instances
    ) == 1

    assert (
        factory.instances[0]
        .command.calls
    ) == [
        (
            "start",
            {},
        ),
        (
            "wave_hand",
            {
                "continuous": False,
            },
        ),
    ]


def test_loaded_runtime_status_uses_existing_facade():
    factory = RuntimeFactory()

    adapter = UnitreeR1Adapter(
        runtime_factory=factory,
        command_execution_enabled=True,
    )

    adapter.get_runtime()

    status = (
        adapter.get_runtime_status()
    )

    assert status["runtime_loaded"] is True
    assert status["runtime_status"] == "loaded"

    assert status[
        "command_execution_enabled"
    ] is True

    assert status["system"] == {
        "fake_runtime": True,
        "enable_commands": True,
    }


def test_physical_execution_remains_test_later():
    adapter = UnitreeR1Adapter()

    status = (
        adapter.get_runtime_status()
    )

    assert status[
        "hardware_tested"
    ] is False

    assert status[
        "physical_execution"
    ] == "test_later"

"""Shared fixtures for Booster T2 regression tests."""

import sys
from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[3]

WORKSPACE_ROOT = PROJECT_ROOT / "perception_ws"

PACKAGE_ROOT = (
    WORKSPACE_ROOT
    / "src"
    / "booster_t2_perception"
)

MODULE_ROOT = PACKAGE_ROOT / "booster_t2_perception"

CI_ROOT = PROJECT_ROOT / "03_validation" / "ci"


if str(PACKAGE_ROOT) not in sys.path:
    sys.path.insert(0, str(PACKAGE_ROOT))


@pytest.fixture(scope="session")
def project_root():
    """Return the project root directory."""
    return PROJECT_ROOT


@pytest.fixture(scope="session")
def workspace_root():
    """Return the ROS 2 workspace directory."""
    return WORKSPACE_ROOT


@pytest.fixture(scope="session")
def package_root():
    """Return the production package directory."""
    return PACKAGE_ROOT


@pytest.fixture(scope="session")
def module_root():
    """Return the production Python module directory."""
    return MODULE_ROOT


@pytest.fixture(scope="session")
def ci_root():
    """Return the local CI directory."""
    return CI_ROOT

"""Regression tests for the development environment."""

import sys

import pytest


pytestmark = pytest.mark.unit


def test_python_version():
    """Require Python 3.10 or newer."""
    assert sys.version_info >= (3, 10)


def test_project_root(project_root):
    """Verify the project directory."""
    assert project_root.is_dir()


def test_workspace_root(workspace_root):
    """Verify the ROS 2 workspace."""
    assert workspace_root.is_dir()


def test_package_root(package_root):
    """Verify the production package directory."""
    assert package_root.is_dir()


def test_module_root(module_root):
    """Verify the production Python module directory."""
    assert module_root.is_dir()


def test_ocr_engine_source(module_root):
    """Verify OCR engine source availability."""
    assert (module_root / "ocr_engine.py").is_file()


def test_ocr_node_source(module_root):
    """Verify OCR node source availability."""
    assert (module_root / "ocr_node.py").is_file()


def test_ocr_visualizer_source(module_root):
    """Verify OCR visualizer source availability."""
    assert (module_root / "ocr_visualizer.py").is_file()


def test_camera_configuration(package_root):
    """Verify camera configuration availability."""
    path = package_root / "config" / "camera.yaml"
    assert path.is_file()


def test_ocr_configuration(package_root):
    """Verify OCR configuration availability."""
    path = package_root / "config" / "ocr.yaml"
    assert path.is_file()


def test_launch_file(package_root):
    """Verify production launch file availability."""
    path = (
        package_root
        / "launch"
        / "ocr_perception.launch.py"
    )
    assert path.is_file()


def test_ci_configuration(ci_root):
    """Verify CI configuration availability."""
    assert (ci_root / "ci_config.yaml").is_file()

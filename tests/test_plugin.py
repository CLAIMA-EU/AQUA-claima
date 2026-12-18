"""Tests for the aqua-claima plugin contract v2."""

from pathlib import Path

import pytest

import aqua.claima
from aqua.claima import get_install_dirs
from aqua.core.console.components import validate_install_dirs

pytestmark = pytest.mark.claima

CONFIG_ROOT = Path(aqua.claima.__file__).parent / "config"

PROJECT_DIRS = ["analysis", "collections", "grids"]


def test_namespace():
    """aqua.claima and aqua.core coexist in the aqua namespace."""
    import aqua.core

    assert aqua.claima.__version__
    assert aqua.core.__version__
    assert Path(aqua.claima.__file__).parent.parent.name == "aqua"


def test_namespace_diagnostics():
    """aqua.claima, aqua.core and aqua.diagnostics are importable in one process."""
    diagnostics = pytest.importorskip("aqua.diagnostics", reason="aqua-diagnostics is not installed")
    import aqua.core

    assert diagnostics.__version__ and aqua.core.__version__ and aqua.claima.__version__


def test_contract_accepted_by_core():
    """The validator of aqua-core accepts the contract: claima declares project folders only."""
    dirs = validate_install_dirs("claima", get_install_dirs())
    assert dirs == {"project": PROJECT_DIRS, "exclusive": [], "shared": []}


def test_project_dirs_exist():
    for name in get_install_dirs()["project"]:
        path = CONFIG_ROOT / name
        assert path.is_dir(), f"project: {path} missing"
        assert any(path.iterdir()), f"project: {path} is empty"

"""Install aqua-claima with the aqua console in a temporary HOME (plugin contract v2, project-scoped folders)."""

import io
import os
import sys

import pytest
from conftest import CONFIG_ROOT, PROJECT

from aqua.core.configurer.context import PROJECT_FOLDERS, PROJECT_KEY
from aqua.core.console.main import AquaConsole
from aqua.core.util import load_yaml, to_list

pytestmark = pytest.mark.claima

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(CONFIG_ROOT)))


@pytest.fixture
def aqua(monkeypatch, tmp_path):
    """Run the aqua console in-process with HOME in a temporary folder; return the ~/.aqua path."""
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.delenv("AQUA_CONFIG", raising=False)
    monkeypatch.delenv("AQUA_PROJECT", raising=False)

    def run(*args, answer="yes"):
        monkeypatch.setattr(sys, "argv", ["aqua", *args])
        monkeypatch.setattr(sys, "stdin", io.StringIO(answer + "\n"))
        AquaConsole().execute()

    run.configdir = os.path.join(tmp_path, ".aqua")
    return run


def _active_project(configdir):
    """The active project: the first of the project list (a single project is written as a plain name)."""
    return (to_list(load_yaml(os.path.join(configdir, "config-aqua.yaml")).get(PROJECT_KEY)) or [None])[0]


@pytest.mark.parametrize("editable", [False, True], ids=["standard", "editable"])
def test_install_layout(aqua, editable):
    """`aqua project add claima [-e path]` creates the nested project folders and selects claima."""
    aqua("install", "github", "--core")
    aqua("project", "add", PROJECT, *(["-e", REPO_ROOT] if editable else []))

    for folder in PROJECT_FOLDERS:
        target = os.path.join(aqua.configdir, folder, PROJECT)
        assert os.path.isdir(target), f"{target} missing"
        assert os.path.islink(target) == editable
    assert os.path.isfile(
        os.path.join(aqua.configdir, "collections", PROJECT, "jinja", "atmosphere2d", "config-atmosphere2d-era5.j2")
    )
    assert not os.path.exists(os.path.join(aqua.configdir, "catgen", PROJECT)), "catgen is not project-scoped"
    assert _active_project(aqua.configdir) == PROJECT

    # the claima layer of the grids, linked as a whole folder in editable mode
    grids = os.path.join(aqua.configdir, "grids", PROJECT)
    assert os.path.isfile(os.path.join(grids, "claima-example.yaml"))
    assert os.path.islink(grids) == editable

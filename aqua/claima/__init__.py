"""AQUA-claima: CLAIMA project configuration shipped as an aqua-core plugin."""

from .version import __version__

PLUGIN_CONTRACT = 2
# project folders: installed in ~/.aqua/<dir>/claima; grids is read only while claima is the active project
PROJECT_DIRECTORIES = ["analysis", "collections", "grids"]

__all__ = ["__version__", "get_install_dirs"]


def get_install_dirs():
    """Return the directories aqua-core installs from this plugin (contract v2).

    Paths are relative to ``aqua/claima/config``. The ``project`` folders are copied into
    ``~/.aqua/<dir>/claima``; ``grids`` is the claima layer of the grids, read next to the
    ``core`` and ``custom`` layers while claima is the active project.
    The minimum versions of aqua-core and aqua-diagnostics are the pins of ``pyproject.toml``.
    """
    return {"contract": PLUGIN_CONTRACT, "project": list(PROJECT_DIRECTORIES)}

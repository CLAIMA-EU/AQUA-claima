# Changelog

All notable changes to aqua-claima are documented here.

## [Unreleased]

- Plugin contract with the current keys: `analysis`, `collections` and `grids` are project folders, the grid is the claima layer of `~/.aqua/grids` (#1)
- Minimal `aqua.claima` plugin package for the aqua-core plugin contract v2, with project `analysis`, `collections` and `tools` configuration and one extra grid (#1)
- Minimum versions `aqua-core>=1.3.0` and `aqua-diagnostics>=0.28.0` (#1)
- Second collection `climate_metrics` (Gregory plot), legacy collections and the `claima-experiment-kind.yaml` experiment kinds (#2)
- Config contract, install and analysis dry-run tests (#2)
- CI workflows (tests in cross-check mode, PyPI, ruff, conda relock), dependabot, environment files, agent rules and contribution templates (#2)
- `conda-linux-64.lock` (conda-lock from `environment.yml`, Python 3.14) used by the default `local` mode of the PR tests; the relock workflow locks `environment.yml` alone, with the tests extra and `aqua-diagnostics` listed in it
- Nightly workflow (`environment` and `cross-check` against aqua-core and aqua-diagnostics `main`) and release workflow (wheel check and non-editable install, platform x Python matrix), with failure issues
- Cross-check workflow on the `cross-check` label or manually, against chosen aqua-core and aqua-diagnostics refs
- DVC checkout and test data steps commented out in the test runner (the tests are data-free), kept ready for later
- Coverage disabled in the PR tests until a `CODECOV_TOKEN` is set

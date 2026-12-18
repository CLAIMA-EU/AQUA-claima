# Changelog

All notable changes to aqua-claima are documented here.

## [Unreleased]

- Minimal `aqua.claima` plugin package for the aqua-core plugin contract v2, with project `analysis`, `collections` and `grids` (the claima layer of `~/.aqua/grids`) configuration (#1)
- Minimum versions `aqua-core>=1.3.0` and `aqua-diagnostics>=0.28.0` (#1)
- Second collection `climate_metrics` (Gregory plot) and the `claima-experiment-kind.yaml` experiment kinds (#2)
- Config contract, install and analysis dry-run tests (#2)
- CI workflows (tests in cross-check mode, ruff, conda relock), environment files, agent rules and contribution templates (#2)
- `conda-linux-64.lock` (conda-lock from `environment.yml`, Python 3.14) used by the default `local` mode of the PR tests; the relock workflow locks `environment.yml` alone, with the tests extra and `aqua-diagnostics` listed in it
- Nightly workflow (`environment` and `cross-check` against aqua-core and aqua-diagnostics `main`) and release workflow (wheel check and non-editable install, platform x Python matrix), with failure issues
- Cross-check workflow on the `cross-check` label or manually, against chosen aqua-core and aqua-diagnostics refs
- DVC checkout and test data steps commented out in the test runner (the tests are data-free), kept ready for later
- Coverage disabled in the PR tests until a `CODECOV_TOKEN` is set
- CI on plain Linux runners (no FDB container: the conda environment and lock file provide the libraries) and simpler issue templates (#2)
- Test data, DVC, catalog and Polytope steps, secrets and inputs of the CI commented out (the tests are data-free), kept ready for later (#2)
- Container build and publish workflow on release (Dockerfile from aqua-diagnostics, untested) (#2)

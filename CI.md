# CI, Branching, and Launchpad Builds

This document describes how `astral-ty` is built, tested, synced with upstream [`astral-sh/ty`](https://github.com/astral-sh/ty), and released to the Snap Store.

## Branches and Rulesets

| Branch | Purpose | Protection |
| :--- | :--- | :--- |
| `candidate` (default) | Tracks tagged releases of `astral-sh/ty` (`version:` in `snap/snapcraft.yaml`). | **Require PR for candidate** ruleset: requires PRs and blocks deletions/force-pushes; `DeployKey` bypasses for automated version bumps. |
| `edge` | Tracks upstream `astral-sh/ty` `main` using `adopt-info: ty` and `git describe --tags`. | **Require PR for edge** ruleset: requires PRs and blocks deletions/force-pushes; `DeployKey` bypasses for `sync-to-edge`. |

## Launchpad Builds

Snap packages are built by Launchpad under the [`ty-snap` project](https://launchpad.net/ty-snap/+snaps) for `amd64`, `arm64`, and `riscv64` on `core26`:

| Recipe | Git Ref | Snap Store Channel | Auto-build |
| :--- | :--- | :--- | :--- |
| [`ty-candidate`](https://launchpad.net/~lengau/astral-ty/+snap/ty-candidate) | `refs/heads/candidate` | `candidate` | Enabled |
| [`ty-edge`](https://launchpad.net/~lengau/astral-ty/+snap/ty-edge) | `refs/heads/edge` | `edge` | Enabled |

## GitHub Actions Workflows

| Workflow | Trigger | Runner | Purpose |
| :--- | :--- | :--- | :--- |
| [`.github/workflows/pull-request.yaml`](.github/workflows/pull-request.yaml) | `pull_request`, `workflow_dispatch` | `ubuntu-24.04` | Builds the snap with `canonical/craft-actions/snapcraft/pack` (`test: true`), runs the `spread` suite via [`snapcraft-test.yaml`](snapcraft-test.yaml), and reviews the built snap with `snapcrafters/ci/review-snap`. |
| [`.github/workflows/sync-version-with-upstream.yaml`](.github/workflows/sync-version-with-upstream.yaml) | Hourly (`0 * * * *`), `workflow_dispatch`, PRs touching the workflow | `ubuntu-slim` | Queries the latest `astral-sh/ty` release with `gh release view`, updates `version:` in `snap/snapcraft.yaml`, and pushes to `candidate` using the `DEPLOY_KEY` secret (`Candidate Branch` environment). |
| [`.github/workflows/sync-to-edge.yaml`](.github/workflows/sync-to-edge.yaml) | `push` to `candidate`, `workflow_dispatch`, `workflow_call` | `ubuntu-slim` | Merges `origin/candidate` into `edge` with `-s ort -X ours` (preserving `edge`'s `snap/snapcraft.yaml` overrides) and pushes using `EDGE_DEPLOY_KEY`. |
| [`.github/workflows/cachebust.yaml`](.github/workflows/cachebust.yaml) | Hourly (`0 * * * *`), `workflow_dispatch` | `ubuntu-slim` | Updates `.cachebust` on `edge` so Launchpad regularly rebuilds upstream `main`. |
| [`.github/workflows/call-for-testing.yaml`](.github/workflows/call-for-testing.yaml) | Every 30 minutes (`*/30 * * * *`), `workflow_dispatch` | `ubuntu-latest` / `ubuntu-slim` | Runs [`.github/scripts/check_launchpad_builds.py`](.github/scripts/check_launchpad_builds.py) against `~lengau/astral-ty/+snap/ty-candidate` and opens a `testing`-labeled Call for Testing issue once all architectures are built and published to `latest/candidate`. |
| [`.github/workflows/promote-to-stable.yaml`](.github/workflows/promote-to-stable.yaml) | `issue_comment` (`/promote ` on `testing`-labeled issues) | `ubuntu-latest` | Promotes revisions from `candidate` to `stable` via `snapcrafters/ci/promote-to-stable` using `SNAP_STORE_STABLE`. |

## Integration Tests (`snapcraft test`)

Integration tests live under [`spread/general/`](spread/general) and are configured by [`snapcraft-test.yaml`](snapcraft-test.yaml) (using `craft:ubuntu-24.04` and [`spread/.extension`](spread/.extension)):

- `version`: verifies `astral-ty.ty --version`.
- `smoketest`: verifies `astral-ty.ty --version`, `--help`, and subcommand `--help` outputs.
- `check-valid`: copies valid Python fixtures to `/home/ty-test.*` (required under `strict` confinement since `/root/proj` is inaccessible) and verifies `astral-ty.ty check` succeeds.
- `check-invalid`: copies invalid Python fixtures to `/home/ty-test.*` and verifies `astral-ty.ty check` fails with diagnostics (and not a permission error).
- `completion`: verifies `ty-completion.bash` is installed and bash completion returns `check` for `astral-ty.ty ch`.

To run locally (requires `snapcraft` and LXD):

```bash
snapcraft test
```

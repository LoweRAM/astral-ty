<h1 align="center">
  <img src="snap/gui/icon.svg" alt="astral-ty" width="128" />
  <br />
  astral-ty
</h1>

<p align="center"><b>This is the snap for <a href="https://github.com/astral-sh/ty">ty</a></b>, <i>“An extremely fast Python type checker and language server, written in Rust.”</i> It works on Ubuntu, Fedora, Debian, and other major Linux distributions.</p>

<p align="center">
  <a href="https://snapcraft.io/astral-ty">
    <img alt="astral-ty" src="https://snapcraft.io/astral-ty/badge.svg" />
  </a>
  <a href="https://snapcraft.io/astral-ty">
    <img alt="astral-ty" src="https://snapcraft.io/astral-ty/trending.svg?name=0" />
  </a>
</p>

<p align="center">Published for <img src="https://raw.githubusercontent.com/anythingcodes/slack-emoji-for-techies/gh-pages/emoji/tux.png" align="top" width="24" /> with 💝 by Snapcrafters</p>

## Install

```bash
sudo snap install astral-ty
```

[![Get it from the Snap Store](https://snapcraft.io/static/images/badges/en/snap-store-white.svg)](https://snapcraft.io/astral-ty)

([Don't have snapd installed?](https://snapcraft.io/docs/core/install))

While the Snap Store auto-alias request for `ty` is pending, you can add the `ty` command alias manually:

```bash
sudo snap alias astral-ty.ty ty
```

### Release channels

| Channel | Command | Description |
| :--- | :--- | :--- |
| `stable` | `sudo snap install astral-ty` | Latest stable release (default) |
| `candidate` | `sudo snap install astral-ty --channel=candidate` | Release candidates ahead of `stable` |
| `edge` | `sudo snap install astral-ty --channel=edge` | Latest automated builds from `main` |

To switch channels on an existing installation:

```bash
sudo snap refresh astral-ty --channel=candidate
```

## Interfaces

The `ty` application runs under `strict` confinement on `core24` and declares the following plugs in [`snap/snapcraft.yaml`](snap/snapcraft.yaml):

- **`home`** (auto-connected): Grants access to non-hidden files in your home directory.
- **`removable-media`**: Grants access to files on mounted removable media (such as `/media`, `/mnt`, and `/run/media`). Connect it manually if needed:
  ```bash
  sudo snap connect astral-ty:removable-media
  ```

## Upstream Syncing and Builds

- **Upstream source**: [`astral-sh/ty`](https://github.com/astral-sh/ty), built for `amd64`, `arm64`, and `riscv64`.
- **Version syncing**: [`.github/workflows/sync-version-with-upstream.yaml`](.github/workflows/sync-version-with-upstream.yaml) runs hourly (and via manual dispatch) using `snapcrafters/ci/sync-version` to check the latest release tag from `astral-sh/ty` and update `version` in `snap/snapcraft.yaml`.
- **Launchpad / Snapcraft builds**: Snap packages are built by Launchpad from this repository and published to the Snap Store. [`.github/workflows/cachebust.yaml`](.github/workflows/cachebust.yaml) runs hourly against `main` (which feeds the `edge` channel) to update `.cachebust` and trigger regular Launchpad rebuilds.

## Upstream

| [![Astral](https://avatars.githubusercontent.com/u/115962839?s=128)](https://github.com/astral-sh/ty) |
| :---: |
| [astral-sh/ty](https://github.com/astral-sh/ty) |

If you have any questions, [post in the Snapcraft forum](https://forum.snapcraft.io).

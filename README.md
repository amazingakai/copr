# amazingakai/copr

[![Supported Fedora](https://img.shields.io/badge/Fedora-43%20%7C%2044%20%7C%2045-blue?logo=fedora&logoColor=white)](https://copr.fedorainfracloud.org/coprs/amazingakai/)
[![Architectures](https://img.shields.io/badge/Arch-x86__64%20%7C%20aarch64-blue)](https://copr.fedorainfracloud.org/coprs/amazingakai/)
[![Build and Dispatch to Fedora COPR](https://github.com/amazingakai/copr/actions/workflows/copr-build.yml/badge.svg)](https://github.com/amazingakai/copr/actions/workflows/copr-build.yml)
[![Upstream Version Checker](https://github.com/amazingakai/copr/actions/workflows/version-check.yml/badge.svg)](https://github.com/amazingakai/copr/actions/workflows/version-check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Personal Fedora COPR repositories for custom, repackaged, and patched RPMs, organized into separate COPR projects by vendor/app.

**COPR Profile:** [copr.fedorainfracloud.org/coprs/amazingakai](https://copr.fedorainfracloud.org/coprs/amazingakai/)

---

## Quick Start

Enable only the COPR project(s) you want and install the corresponding package(s):

```bash
# Antigravity (Desktop Client, CLI, Standalone IDE)
sudo dnf copr enable amazingakai/antigravity
sudo dnf install -y antigravity antigravity-cli antigravity-ide

# Claude (Claude Code CLI & Claude Desktop)
sudo dnf copr enable amazingakai/claude
sudo dnf install -y claude-code claude-desktop

# Zed & Delta
sudo dnf copr enable amazingakai/zed-industries
sudo dnf install -y zed delta

# Starship Prompt
sudo dnf copr enable amazingakai/starship
sudo dnf install -y starship

# Slack Desktop Client
sudo dnf copr enable amazingakai/slack
sudo dnf install -y slack

# Zoom Workplace
sudo dnf copr enable amazingakai/zoom
sudo dnf install -y zoom
```

---

## Available Packages

| Package               | Command           | Version        | COPR Project                                                                                        | Build Status                                                                                                                                                                                                                     | Description                               |
| :-------------------- | :---------------- | :------------- | :-------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------- |
| **`antigravity`**     | `antigravity`     | `2.38.0-1`     | [`amazingakai/antigravity`](https://copr.fedorainfracloud.org/coprs/amazingakai/antigravity/)       | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/antigravity/package/antigravity/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/antigravity/package/antigravity/)         | Google Antigravity Desktop Client         |
| **`antigravity-cli`** | `agy`             | `1.5.25-1`     | [`amazingakai/antigravity`](https://copr.fedorainfracloud.org/coprs/amazingakai/antigravity/)       | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/antigravity/package/antigravity-cli/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/antigravity/package/antigravity-cli/) | Google Antigravity CLI terminal interface |
| **`antigravity-ide`** | `antigravity-ide` | `2.10.0-1`      | [`amazingakai/antigravity`](https://copr.fedorainfracloud.org/coprs/amazingakai/antigravity/)       | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/antigravity/package/antigravity-ide/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/antigravity/package/antigravity-ide/) | Google Antigravity Standalone IDE         |
| **`claude-code`**     | `claude`          | `2.1.339-1`    | [`amazingakai/claude`](https://copr.fedorainfracloud.org/coprs/amazingakai/claude/)                 | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/claude/package/claude-code/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/claude/package/claude-code/)                   | Claude Code Terminal Agent CLI            |
| **`claude-desktop`**  | `claude-desktop`  | `18.35363.2-1` | [`amazingakai/claude`](https://copr.fedorainfracloud.org/coprs/amazingakai/claude/)                 | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/claude/package/claude-desktop/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/claude/package/claude-desktop/)             | Claude Desktop Application & Code Agent   |
| **`delta`**           | `delta`           | `0.31.3-1`     | [`amazingakai/zed-industries`](https://copr.fedorainfracloud.org/coprs/amazingakai/zed-industries/) | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/zed-industries/package/delta/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/zed-industries/package/delta/)               | AI-native Collaborative Code Editor       |
| **`zed`**             | `zed`             | `1.31.0-1`     | [`amazingakai/zed-industries`](https://copr.fedorainfracloud.org/coprs/amazingakai/zed-industries/) | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/zed-industries/package/zed/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/zed-industries/package/zed/)                   | High-performance, Multiplayer Code Editor |
| **`starship`**        | `starship`        | `1.28.0-1`     | [`amazingakai/starship`](https://copr.fedorainfracloud.org/coprs/amazingakai/starship/)             | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/starship/package/starship/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/starship/package/starship/)                     | Cross-shell Prompt for Astronauts         |
| **`slack`**           | `slack`           | `4.53.287-1`   | [`amazingakai/slack`](https://copr.fedorainfracloud.org/coprs/amazingakai/slack/)                   | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/slack/package/slack/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/slack/package/slack/)                                 | Slack Desktop Client                      |
| **`zoom`**            | `zoom`            | `7.2.5.6661-1` | [`amazingakai/zoom`](https://copr.fedorainfracloud.org/coprs/amazingakai/zoom/)                     | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/zoom/package/zoom/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/zoom/package/zoom/)                                     | Zoom Workplace Video Conferencing         |

---

## License

This packaging repository and automation scripts are licensed under the [MIT License](LICENSE). Google Antigravity, Antigravity IDE, `agy`, Slack, Zoom, Claude Desktop, Claude Code, Zed, and Delta binaries are subject to their respective terms of service and software licenses.

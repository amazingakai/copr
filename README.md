# amazingakai/copr

[![Supported Fedora](https://img.shields.io/badge/Fedora-43%20%7C%2044%20%7C%2045-blue?logo=fedora&logoColor=white)](https://copr.fedorainfracloud.org/coprs/amazingakai/)
[![Architectures](https://img.shields.io/badge/Arch-x86__64%20%7C%20aarch64-blue)](https://copr.fedorainfracloud.org/coprs/amazingakai/)
[![Build and Dispatch to Fedora COPR](https://github.com/amazingakai/copr/actions/workflows/copr-build.yml/badge.svg)](https://github.com/amazingakai/copr/actions/workflows/copr-build.yml)
[![Upstream Version Checker](https://github.com/amazingakai/copr/actions/workflows/version-check.yml/badge.svg)](https://github.com/amazingakai/copr/actions/workflows/version-check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Personal Fedora COPR repositories for open-source RPMs, organized into separate COPR projects by app.

**COPR Profile:** [copr.fedorainfracloud.org/coprs/amazingakai](https://copr.fedorainfracloud.org/coprs/amazingakai/)

---

## Quick Start

Enable only the COPR project(s) you want and install the corresponding package(s):

```bash
# Starship Prompt
sudo dnf copr enable amazingakai/starship
sudo dnf install -y starship

# Zed Editor
sudo dnf copr enable amazingakai/zed-industries
sudo dnf install -y zed
```

---

## Available Packages

| Package        | Command    | Version    | COPR Project                                                                                        | Build Status                                                                                                                                                                                                     | Description                               |
| :------------- | :--------- | :------------- | :-------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------- |
| **`starship`** | `starship` | `1.28.1-1` | [`amazingakai/starship`](https://copr.fedorainfracloud.org/coprs/amazingakai/starship/)             | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/starship/package/starship/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/starship/package/starship/)     | Cross-shell Prompt for Astronauts         |
| **`zed`**      | `zed`      | `1.33.0-1` | [`amazingakai/zed-industries`](https://copr.fedorainfracloud.org/coprs/amazingakai/zed-industries/) | [![Build Status](https://copr.fedorainfracloud.org/coprs/amazingakai/zed-industries/package/zed/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/amazingakai/zed-industries/package/zed/) | High-performance, Multiplayer Code Editor |

---

## License

This packaging repository and automation scripts are licensed under the [MIT License](LICENSE). Starship and Zed are subject to their respective open-source licenses.

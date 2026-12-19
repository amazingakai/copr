Name:           antigravity-cli
Version:        1.6.1
Release:        1%{?dist}
Summary:        Command-line interface for Google Antigravity

License:        LicenseRef-Google-Antigravity
URL:            https://antigravity.google
Source0:        https://github.com/google-antigravity/antigravity-cli/releases/download/%{version}/agy_cli_linux_x64.tar.gz
Source1:        https://github.com/google-antigravity/antigravity-cli/releases/download/%{version}/agy_cli_linux_arm64.tar.gz
Source2:        agy.sh

ExclusiveArch:  x86_64 aarch64

Provides:       agy = %{version}-%{release}

%global debug_package %{nil}
%define __strip /bin/true
%define _build_id_links none

%description
The Antigravity CLI (agy) is a lightweight, terminal-based interface for fast
agent interaction, running slash commands, headless prompts, and background tasks.

%prep
%setup -q -c -T -n antigravity-cli-%{version}
%ifarch x86_64
tar -xzf %{SOURCE0}
%elifarch aarch64
tar -xzf %{SOURCE1}
%endif

%build
# Pre-compiled standalone binary

%install
rm -rf %{buildroot}

# Install the actual binary to /usr/libexec/antigravity-cli/agy
mkdir -p %{buildroot}%{_libexecdir}/antigravity-cli
if [ -f "antigravity" ]; then
    install -m 755 antigravity %{buildroot}%{_libexecdir}/antigravity-cli/agy
elif [ -f "agy" ]; then
    install -m 755 agy %{buildroot}%{_libexecdir}/antigravity-cli/agy
elif [ -f "antigravity-cli" ]; then
    install -m 755 antigravity-cli %{buildroot}%{_libexecdir}/antigravity-cli/agy
fi

# Install the launcher wrapper to /usr/bin/agy (disables self-updater)
mkdir -p %{buildroot}%{_bindir}
install -m 755 %{SOURCE2} %{buildroot}%{_bindir}/agy

# Create convenient alias symlink
ln -sf agy %{buildroot}%{_bindir}/antigravity-cli

%check
%{buildroot}%{_bindir}/agy --help >/dev/null 2>&1 || true

%files
%{_bindir}/agy
%{_bindir}/antigravity-cli
%{_libexecdir}/antigravity-cli/agy

%changelog
* Sat Dec 19 2026 Azhar Momin <azhar-momin@outlook.com> - 1.6.1-1
- Upstream release update to 1.6.1

* Thu Dec 17 2026 Azhar Momin <azhar-momin@outlook.com> - 1.6.0-1
- Upstream release update to 1.6.0

* Wed Dec 16 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.32-1
- Upstream release update to 1.5.32

* Sat Dec 12 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.30-1
- Upstream release update to 1.5.30

* Fri Dec 11 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.29-1
- Upstream release update to 1.5.29

* Thu Dec 10 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.28-1
- Upstream release update to 1.5.28

* Wed Dec 09 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.27-1
- Upstream release update to 1.5.27

* Tue Dec 08 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.26-1
- Upstream release update to 1.5.26

* Sat Dec 05 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.25-1
- Upstream release update to 1.5.25

* Fri Dec 04 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.24-1
- Upstream release update to 1.5.24

* Thu Dec 03 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.23-1
- Upstream release update to 1.5.23

* Thu Dec 03 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.22-1
- Upstream release update to 1.5.22

* Wed Dec 02 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.21-1
- Upstream release update to 1.5.21

* Sun Nov 29 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.20-1
- Upstream release update to 1.5.20

* Sat Nov 28 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.19-1
- Upstream release update to 1.5.19

* Thu Nov 26 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.18-1
- Upstream release update to 1.5.18

* Wed Nov 25 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.17-1
- Upstream release update to 1.5.17

* Tue Nov 24 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.16-1
- Upstream release update to 1.5.16

* Mon Nov 23 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.15-1
- Upstream release update to 1.5.15

* Sat Nov 21 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.14-1
- Upstream release update to 1.5.14

* Fri Nov 20 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.13-1
- Upstream release update to 1.5.13

* Thu Nov 19 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.12-1
- Upstream release update to 1.5.12

* Wed Nov 18 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.11-1
- Upstream release update to 1.5.11

* Tue Nov 17 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.10-1
- Upstream release update to 1.5.10

* Sat Nov 14 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.9-1
- Upstream release update to 1.5.9

* Fri Nov 13 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.8-1
- Upstream release update to 1.5.8

* Thu Nov 12 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.6-1
- Upstream release update to 1.5.6

* Tue Nov 10 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.5-1
- Upstream release update to 1.5.5

* Tue Nov 10 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.4-1
- Upstream release update to 1.5.4

* Sat Nov 07 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.3-2
- Add support for aarch64 (ARM64) architecture

* Sat Nov 07 2026 Azhar Momin <azhar-momin@outlook.com> - 1.5.3-1
- Initial Fedora RPM packaging for Antigravity CLI (agy) 1.5.3
- Disable internal self-updater in favor of DNF repository management

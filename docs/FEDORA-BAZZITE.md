# Install Folio on Fedora and Bazzite

## Fedora RPM

- If you already have the Folio binary RPM for your Fedora release and architecture, install it with `sudo dnf install /absolute/path/to/folio.rpm`. To build it yourself, run these commands from the repository root on Fedora or inside a Fedora Distrobox.

  ```bash
  sudo dnf install rpm-build rpmdevtools dnf5-plugins
  rpmdev-setuptree
  sudo dnf builddep packaging/fedora/folio.spec
  spectool -g -R packaging/fedora/folio.spec
  rpmbuild -bb packaging/fedora/folio.spec
  ```

- The spec builds the upstream commit pinned in `packaging/fedora/folio.spec`. `spectool` downloads that source into the RPM build tree.
- Use the binary RPM path printed by `rpmbuild` in the install command above. Select the `folio` package for your architecture and skip the debug packages. Use `rpm -ql folio` to list installed files.
- Open **Files** from the app launcher or run `folio "$HOME"`. Remove the RPM with `sudo dnf remove folio`.

## Bazzite with Fedora Distrobox

- On the Bazzite host, create and enter a Fedora box. This example uses Fedora 45. If you already have a binary RPM, use a Fedora image for the release it was built on. [Bazzite Distrobox guide](https://docs.bazzite.gg/Installing_and_Managing_Software/Distrobox/)

  ```bash
  distrobox create --name folio-fedora --image registry.fedoraproject.org/fedora:45
  distrobox enter folio-fedora
  ```

- Inside the box, install the RPM with `sudo dnf install /absolute/path/to/folio.rpm` or build and install it using the Fedora steps above. Keep the checkout or downloaded RPM in your shared home directory so it is accessible inside the box.
- Inside the box, export the **Files** launcher to the host. [Distrobox export reference](https://distrobox.it/usage/distrobox-export/)

  ```bash
  distrobox-export --app /usr/share/applications/folio.desktop
  ```

- Launch **Files (on folio-fedora)** from the host menu or run `distrobox enter folio-fedora -- folio "$HOME"` from a host terminal. Host applications still use the host's portal and D-Bus service configuration.
- To remove the launcher and RPM, run `distrobox-export --app /usr/share/applications/folio.desktop --delete` inside the box, followed by `sudo dnf remove folio`.

## User-local install from source

- Use this option for a native executable in `~/.local/bin`. On Fedora, the RPM build dependencies above provide the build tools and headers. On Bazzite, build inside a Fedora Distrobox that matches the host's Fedora release. The host needs compatible Qt 6 and other runtime libraries, including Qt's Wayland platform plugin for a Wayland session. Compare the `qt6-qtbase` versions in the box and on the host because the build can use Qt's private GUI API.
- Configure with the final prefix so Folio can find its packaged plugins and CMake can write the correct executable path into the D-Bus service files. Run these commands from the repository root. For a build in Distrobox, use the default shared home directory.

  ```bash
  cmake -S . -B build-local -G Ninja -DCMAKE_BUILD_TYPE=Release \
    -DBUILD_TESTING=OFF -DCMAKE_INSTALL_PREFIX="$HOME/.local"
  cmake --build build-local
  cmake --install build-local
  ```

- On the host, launch `"$HOME/.local/bin/folio" "$HOME"` or select **Files** in the app menu. Add `~/.local/bin` to your session's `PATH` if the launcher cannot find `folio`. If the host reports missing libraries or Qt plugins, use the Distrobox launcher or the host RPM route below.
- CMake records the installed files in `build-local/install_manifest.txt`. Keep it to identify the files to remove when uninstalling.

## Local RPM on the Bazzite host

- For a system-wide install on Bazzite, use an RPM built for the host's Fedora release and architecture. Layer it from a host terminal and reboot into the new deployment. [Bazzite package layering guide](https://docs.bazzite.gg/Installing_and_Managing_Software/rpm-ostree/)

  ```bash
  sudo rpm-ostree install /absolute/path/to/folio.rpm
  systemctl reboot
  ```

- To remove the layered package, run `sudo rpm-ostree uninstall folio` and reboot.
- The RPM includes Folio's chooser backend. To use it for other apps' Open and Save dialogs, set `org.freedesktop.impl.portal.FileChooser=folio` under `[preferred]` in the portal configuration for your active desktop and restart `xdg-desktop-portal` with `systemctl --user restart xdg-desktop-portal`. See the [README](../README.md#open-and-save-dialogs) for the Hyprland example.

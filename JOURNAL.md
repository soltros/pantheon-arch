# Journal — Pantheon on Arch Linux

## [2026-12-24] Source discovery and Arch baseline

- Mapped Arch `extra`'s `pantheon` group: 73 packages. All source code is under
  `https://github.com/elementary` (some repos renamed: `wingpanel-indicator-*` →
  `panel-*`, `switchboard-plug-*` → `settings-*`; `lightdm-pantheon-greeter` →
  `elementary/greeter`, `pantheon-session` → `elementary/session-settings`, etc.).
  Full map in `SOURCES.md`, machine-readable in `manifest.json`.
- Checked Arch's official packaging (GitLab `archlinux/packaging/packages`): Arch
  carries local patches for mutter 51 / GTK 4 / Granite 7. Installed the official
  `pantheon` group in a clean `archlinux:latest` Docker container — resolves and
  installs cleanly. Session is Wayland-only:
  `gnome-session --session=pantheon-wayland`; no X11 session.
- Historical mutter conflict is fixed in Arch packaging; gala/wingpanel currently
  depend on the current `mutter` package with cherry-picked patches.

## [2026-12-24] Latest upstream overlay

- Compared each package to the latest upstream release tag (excluding Debian/rc tags).
  24 packages have newer upstream tags than Arch's recipes (elementary OS 9 cycle):
  gala 9.0.0, granite 6.3.0, granite7 7.9.0, appcenter 8.5.0, bluetooth-daemon 8.0.0,
  dock 9.1.0, mail 8.0.2, notifications 9.0.0, session-settings 9.1.0,
  settings-daemon 9.1.0, tasks 8.0.0, pantheon-wayland 9.0.0, switchboard 9.0.0,
  portals 9.0.0, settings-applications 8.3.1, settings-datetime 9.0.0,
  settings-desktop 9.0.0, settings-keyboard 9.1.0, settings-locale 8.0.4,
  settings-screentime-limits 8.0.2, settings-power 9.0.0,
  settings-security-privacy 8.0.3, settings-useraccounts 9.0.0, settings-wacom 9.0.0.
- Generated `recipes/latest/<pkg>/PKGBUILD` from Arch's recipes with upstream tags.
  Latest gala 9.0.0 supports mutter 51 natively — no old Arch patches needed.
  session-settings 9.1.0 still names its session `Secure Session`; recipe adds a sed
  to `Name=Pantheon`.
- All 24 latest packages built successfully from source inside the Arch container
  (`makepkg --nodeps --nocheck`), after installing all external runtime deps as a
  dependency union in the container (first switchboard-plug-applications failure was
  only missing `flatpak` under `--nodeps`).

## [2026-12-24] Build-first updater

- Wrote `pantheon-update` (Python 3 stdlib):
  - `bootstrap`: installs Arch's official `pantheon` group on a fresh machine
    (needed for internal build headers; official binaries already work).
  - `status`, `build`, `apply`, `update`, `install`, `rollback`, `sync-recipes`;
    `--track upstream|arch`, `--only`, `--all`, `--force`, `--dry-run`, `--skip-deps`.
  - Build stage: topo-sorts dirty packages using `depends` + `makedepends` against
    `provides` providers; copies recipe to state work dir; runs `makepkg` with
    `PKGDEST` staging repo, logs per package; installs missing external deps via
    `pacman -T` + `sudo pacman -S --asdeps`; refuses to run as root.
  - Build-first guarantee: any build failure exits before `pacman -U`; system untouched.
  - Apply: snapshots old cached packages from `/var/cache/pacman/pkg` into
    `rollback/<timestamp>/`, runs `pacman -U`, verifies installed versions; writes
    state files. `rollback` restores old cached packages and removes newly introduced
    packages.
- Added `tests/selftest.py` (manifest/recipes count, topo order assertions, overlay
  version consistency). Passes offline.
- Lessons: `makepkg` refuses root; `--nodeps` requires pre-installed deps; Arch's
  `vercmp` is used for version comparisons; `sudo docker cp DIR/. container:/dest/`
  avoids nesting; `rm -rf` under `/home` is blocked by the safety wrapper — use a
  fresh state dir name instead. Python SIGPIPE needs restoring to default when piping.
- TODO/next: user tests the GUI session on their Arch desktop; rollback depends on
  cached old packages at apply time; full 73-package source rebuild optional
  (`install --force`); `sync-recipes` does not auto-update the curated latest overlay.

## [2026-12-24] End-to-end verified in Arch container

- Fixed argparse bug where subcommand-level `--state`/`--track` defaults shadowed
  options given before the subcommand; added an invocation-order regression check to
  `tests/selftest.py`.
- Ran the real tool in the `archlinux:latest` container from a fresh state dir:
  `build --track upstream --only <24 latest> --force --skip-deps` -> 24/24 built into
  the state repo, exit 0, system untouched.
- Ran `apply` as root: all 24 upgraded/installed (gala 9.0.0-1, session 9.1.0-1,
  settings-daemon 9.1.0-1, switchboard 9.0.0-1, portals 9.0.0-1, ...); `gala --version`
  reports `Gala 9.0.0`; `/usr/share/wayland-sessions/pantheon-wayland.desktop` is
  `Name=Pantheon` with `Exec=gnome-session --session=pantheon-wayland`.
- Ran `rollback` as root: restored the 12 previously installed packages to Arch versions
  (gala 8.6.2-4, session 8.1.0-2, ...) and removed the 12 packages first installed by
  the update (mail, tasks, 10 switchboard plugs).
- Ran `apply` again: returned to all 24 latest versions successfully.
- Remaining unverified: actual graphical session on the user's Arch/Omarchy hardware.

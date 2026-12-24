# Pantheon on Arch Linux — sources, recipes, build-first updater

Pantheon is elementary OS's desktop: **gala** (Wayland window manager),
**wingpanel** + indicators (top panel), **pantheon-session** (session-settings),
**pantheon-settings-daemon**, **switchboard** + settings plugs, **xdg-desktop-portal-pantheon**,
the elementary GTK theme/icons/fonts, and the bundled applications (Files, Code, Terminal,
AppCenter, Mail, Photos, Music, Videos, Calendar, Camera, Tasks, …).

This directory gathers the complete source map, Arch recipes, and a build-first updater.

## Contents

- `SOURCES.md` — all 73 packages in Arch's `pantheon` group mapped to their canonical
  upstream repository and latest upstream tag. Upstream lives under
  `https://github.com/elementary` (the `wingpanel-indicator-*` repos are now `panel-*`,
  and `switchboard-plug-*` repos are now `settings-*`; see the notes in `SOURCES.md`).
- `manifest.json` — machine-readable metadata for the 73 packages: Arch version/repo,
  upstream repo and latest tag, dependencies, makedepends, provides.
- `recipes/stable/<pkg>/` — Arch Linux's official PKGBUILDs and patches for all 73
  packages (vendored from `gitlab.archlinux.org/archlinux/packaging/packages`).
- `recipes/latest/<pkg>/` — 24 overlay PKGBUILDs targeting the newest upstream tags
  where upstream has moved past Arch's recipe (gala 9.0.0, switchboard 9.0.0,
  session-settings 9.1.0, settings-daemon 9.1.0, dock 9.1.0, notifications 9.0.0,
  granite7 7.9.0, portals 9.0.0, the 9.0 settings plugs, and others).
- `pantheon-update` — stdlib-only Python 3 CLI: builds recipes from source into a
  staging area, installs only after every build succeeds, and keeps a rollback snapshot.
- `tests/selftest.py` — offline checks for manifest, recipes, dependency ordering and
  overlay versions (`python3 tests/selftest.py`).

## What was wrong, what Arch does today

Arch's `extra` repository ships the **`pantheon` group** (73 packages). It is currently
Wayland-only through `gnome-session --session=pantheon-wayland`; there is no X11 session
(`/usr/share/wayland-sessions/pantheon-wayland.desktop`). Arch patches its 8.x packages
for the current stack: mutter 51, GTK 4.24, libadwaita 1.10, Granite 7.8.1. Installing
the group in a clean Arch container works without dependency conflicts today.

Upstream has moved ahead to the elementary OS 9 cycle: gala **9.0.0** natively supports
mutter 51 and no longer needs Arch's 8.6.2 patches; switchboard, settings-daemon,
session-settings, notifications, dock, portals, most settings plugs, and others also
have newer tags. `recipes/latest/` covers those 24 packages. The remaining 49 use the
official Arch recipe as-is (their upstream latest equals Arch's current version).

Session-settings 9.1.0 still names its session `Secure Session`; the latest recipe
renames it to `Pantheon` in `wayland-sessions/pantheon-wayland.desktop.in`.

All 24 overlay packages were build-verified from source in a clean Arch container
(<PII type="DATE" id=155/>), and `tests/selftest.py` validates the full 73-package
manifest, dependency order and overlay versions offline.

## Quick start on your Arch machine

The directory is in the Samba `OpenCode Files` share (server path
`/mnt/hdd4/files/opencode/pantheon-arch`). Copy it anywhere on your Arch machine.

Requirements: an Arch system with `base-devel`, `git`, `python3` and working `sudo`
(`pacman`/`vercmp` are part of base). `makepkg` must run as your normal user — never
root. The tool uses `sudo` only for `pacman` calls.

```bash
# 1. Only on a machine without Pantheon yet: install the working official group.
#    Its binary packages also provide the headers needed to compile the shell.
./pantheon-update bootstrap

# 2. See where you are (installed / recipe / upstream versions).
./pantheon-update status

# 3. Build everything dirty from source, then install only if all builds pass.
./pantheon-update update
```

What `update` does for the default `upstream` track:

1. selects every installed Pantheon package whose recipe is newer than the installed
   version (24 packages on an official-Arch bootstrap);
2. topsorts the set and builds each in `~/.local/share/pantheon-update/work/upstream/<pkg>`
   with `makepkg --cleanbuild --nodeps --nocheck --force`, output packages going to
   `~/.local/share/pantheon-update/repo/`; logs go to `logs/upstream/<pkg>.log`;
   missing external dependencies are installed as dependencies via `sudo pacman -S`;
3. if **any** build fails, the system is untouched;
4. snapshots the old package files from the pacman cache, then runs `pacman -U` on all
   newly built packages and verifies `pacman -Q`;
5. writes `last-build.json` and `last-applied.json`.

Useful options and commands:

```bash
./pantheon-update build --dry-run          # show selection/build order only
./pantheon-update build                    # build only; do not install
./pantheon-update apply                    # apply the last successful build
./pantheon-update update --only gala,pantheon-session
./pantheon-update update --force           # rebuild even if same/older version
./pantheon-update rollback                 # restore the previous snapshot
./pantheon-update rollback --snapshot <name>
./pantheon-update sync-recipes             # refresh recipes/stable from Arch GitLab
./pantheon-update --track arch status      # use Arch official recipes only (no overlay)
./pantheon-update install --force          # rebuild & install all 73 from source
```

State lives in `~/.local/share/pantheon-update` (override with `--state DIR` or
`PANTHEON_UPDATE_STATE`). `--skip-deps` skips the automatic dependency install, e.g. on a
system where dependencies are already present.

## Testing on your Arch desktop (needed)

Everything above has been build-tested in a clean Arch container on the server (no
display), not on real hardware. You are the only one who can verify the live session:

1. Run `./pantheon-update status` and `./pantheon-update update` on your Arch machine.
2. Log out and pick the **Pantheon** (Wayland) session in your display manager. This does
   not change your Omarchy/Hyprland config; just select Pantheon for the test login.
3. Check gala/panel/switchboard/apps, then report anything broken. Logs to include:
   `~/.local/share/pantheon-update/logs/upstream/<pkg>.log`, `journalctl --user -b`,
   and `gala --version`.
4. Test rollback once: `./pantheon-update rollback` restores the old cached packages.

## Limitations / notes

- The GUI session, greeter, and hardware integration are **untested** until you try them
  on the Arch desktop; container validation only proves packages build and install.
- A truly fresh Arch system needs `bootstrap` first: the updater intentionally does not
  install anything before the build, so it cannot create the internal build headers
  (e.g. `switchboard`) from scratch without an installed base. After bootstrap, `update`
  rebuilds from source and swaps everything in one `pacman -U`.
- Rollback needs the old package files: `apply` snapshots them from
  `/var/cache/pacman/pkg` into `rollback/<timestamp>/pkgs` at apply time. If a snapshot
  has no old file (cache cleared before apply), rollback warns for that package.
- `sync-recipes` updates `recipes/stable/` and `manifest.json` from Arch's GitLab; the
  24-package `recipes/latest/` overlay is curated and not auto-bumped.
- All sources are pinned to release tags (`git+https://github.com/elementary/<repo>.git#tag=<ver>`).
  Builds need network access for the initial clones; sources are cached in `sources/`.
- `tests/selftest.py` passes offline; run it after editing recipes or the tool.

## Verification status

Verified in a clean Arch Linux container (`archlinux:latest`):

- Arch's official `pantheon` group resolves and installs.
- All 24 `latest` overlay packages build from source through `pantheon-update`.
- `apply` installs/upgrades them; `gala --version` reports 9.0.0; the Wayland session
  entry is named `Pantheon` with `Exec=gnome-session --session=pantheon-wayland`.
- `rollback` restores Arch versions and removes packages first installed by the update;
  a second `apply` returns to the latest versions.
- `tests/selftest.py` passes offline.

Not yet verified: launching the graphical session on real hardware (was not run on the
server; needs a local Arch test).

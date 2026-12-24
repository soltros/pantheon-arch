#!/usr/bin/env python3
"""Offline sanity checks for the Pantheon Arch deliverable (no pacman needed)."""
import importlib.machinery
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
loader = importlib.machinery.SourceFileLoader("pantheon_update", str(ROOT / "pantheon-update"))
spec = importlib.util.spec_from_loader(loader.name, loader)
pu = importlib.util.module_from_spec(spec)
loader.exec_module(pu)

manifest = pu.load_manifest()
assert len(manifest) == 73, len(manifest)
assert all((ROOT / "recipes/stable" / p / "PKGBUILD").is_file() for p in manifest), "missing stable recipe"
for p, entry in manifest.items():
    assert entry.get("upstream_repo") and entry.get("upstream_latest"), f"incomplete manifest entry: {p}"

metas = pu.load_metas("upstream", manifest)
order = pu.topo_order(metas, set(manifest))
assert set(order) == set(manifest) and len(order) == len(metas), "topo order lost packages"
pos = {p: i for i, p in enumerate(order)}
providers = pu.provider_map(metas)
for p, meta in metas.items():
    for dep in meta["depends"] + meta["makedepends"]:
        owner = providers.get(pu.strip_dep(dep))
        if owner and owner != p:
            assert pos[owner] < pos[p], f"{owner} must build before {p}"

assert providers.get("libswitchboard-3.so") == "switchboard"
assert pos["switchboard"] < pos["switchboard-plug-applications"]
assert pos["pantheon-wayland"] < pos["xdg-desktop-portal-pantheon"]
assert pos["gala"] < pos["pantheon-dock"]

latest = [p for p in manifest if (ROOT / "recipes/latest" / p / "PKGBUILD").is_file()]
assert len(latest) == 24, latest
for p in latest:
    meta = pu.read_recipe(p, "upstream")
    assert meta["pkgver"] == manifest[p]["upstream_latest"], (p, meta["pkgver"], manifest[p]["upstream_latest"])
    text = (ROOT / "recipes/latest" / p / "PKGBUILD").read_text()
    assert "git+https://github.com/elementary/" in text, p
    assert "b2sums=('SKIP')" in text, p

# Arch-track recipe versions match manifest metadata.
for p in manifest:
    meta = pu.read_recipe(p, "arch")
    assert meta["pkgver"] == manifest[p]["arch_version"], (p, meta["pkgver"], manifest[p]["arch_version"])

r = subprocess.run([str(ROOT / "pantheon-update"), "--help"], capture_output=True, text=True)
assert r.returncode == 0 and "bootstrap" in r.stdout and "rollback" in r.stdout

# Options must work both before and after the subcommand without subparser defaults clobbering them.
import contextlib
import io
orig_cmd_status = pu.cmd_status
pu.cmd_status = lambda a: print(f"{a.state}|{a.track}")
try:
    for argv, expected in (
        (["pantheon-update", "--state", "/x", "--track", "arch", "status"], "/x|arch"),
        (["pantheon-update", "status", "--state", "/y", "--track", "arch"], "/y|arch"),
        (["pantheon-update", "--state", "/z", "status"], "/z|upstream"),
    ):
        sys.argv = argv
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            pu.main()
        assert buf.getvalue().strip() == expected, (argv, buf.getvalue())
finally:
    pu.cmd_status = orig_cmd_status

print(f"ok: {len(manifest)} packages, {len(latest)} latest overlays, topological order valid")

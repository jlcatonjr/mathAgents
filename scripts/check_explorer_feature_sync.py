#!/usr/bin/env python3
"""check_explorer_feature_sync.py — Fail-closed Obsidian Signal feature-tab & exposure gate (P3).

Delegates to :mod:`agentteams.explorer_sync` when ``agentteams`` is importable, and falls back to
an equivalent stdlib-only validator in minimal CI environments (such as hash-locked docs builds)
where ``agentteams`` is not installed.

    python3 scripts/check_explorer_feature_sync.py --check
    python3 scripts/check_explorer_feature_sync.py --check --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))


def _standalone_main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Validate docs_src/explorer-features.json (P3).")
    parser.add_argument("--check", action="store_true", help="Exit non-zero on drift or exposure findings.")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Emit JSON report.")
    parser.add_argument("--root", default=str(_REPO_ROOT), help="Repository root.")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    manifest_path = root / "docs_src" / "explorer-features.json"
    report: dict[str, Any] = {
        "ok": False,
        "project_root": str(root),
        "manifest_path": str(manifest_path),
        "explorer_entry": "",
        "package_name": "",
        "declared_tabs": [],
        "html_views": [],
        "missing_tab_views": [],
        "missing_integrated_targets": [],
        "unregistered_modules": [],
        "stale_module_refs": [],
        "exposure_hits": [],
        "errors": [],
    }

    if not manifest_path.is_file() or manifest_path.is_symlink():
        report["errors"].append("docs_src/explorer-features.json is missing or a symlink")
    else:
        raw_manifest = manifest_path.read_text(encoding="utf-8")
        data = json.loads(raw_manifest)
        if data.get("schema_version") != 1:
            report["errors"].append(f"schema_version must be 1, got {data.get('schema_version')!r}")

        pkg_name = str(data.get("package_dir") or "mathagents").strip().rstrip("/")
        pkg_dir = (root / pkg_name).resolve()
        report["package_name"] = pkg_name
        if not (pkg_dir / "__init__.py").is_file():
            report["errors"].append(f"package_dir {pkg_name!r} has no __init__.py")

        entry_rel = str(data.get("explorer_entry") or "docs_src/explorer/index.html").strip()
        entry_path = (root / entry_rel).resolve()
        report["explorer_entry"] = entry_rel
        html_views: set[str] = set()
        if not entry_path.is_file() or entry_path.is_symlink():
            report["errors"].append(f"explorer_entry missing or symlink: {entry_rel}")
        else:
            html_text = entry_path.read_text(encoding="utf-8")
            html_views.update(re.findall(r"""data-view\s*=\s*["']([A-Za-z0-9_-]+)["']""", html_text))
            html_views.update(re.findall(r"""id\s*=\s*["']view-([A-Za-z0-9_-]+)["']""", html_text))
            html_views.update(re.findall(r"""aria-controls\s*=\s*["']view-([A-Za-z0-9_-]+)["']""", html_text))
            report["html_views"] = sorted(html_views)

        declared_tabs: list[str] = []
        registered_modules: set[str] = set()
        for tab in data.get("tabs", []):
            tid = str(tab.get("id", "")).strip()
            if tid:
                declared_tabs.append(tid)
                if tid not in html_views:
                    report["missing_tab_views"].append(tid)
            for mod in tab.get("modules", []):
                registered_modules.add(str(mod).strip())
        report["declared_tabs"] = declared_tabs

        tab_set = set(declared_tabs)
        for feat in data.get("integrated_features", []):
            target_tab = str(feat.get("integrated_in_tab", "")).strip()
            if target_tab not in tab_set:
                report["missing_integrated_targets"].append(f"{feat.get('feature', '?')}->{target_tab}")
            for mod in feat.get("modules", []):
                registered_modules.add(str(mod).strip())

        if (pkg_dir / "__init__.py").is_file():
            public_mods: set[str] = set()
            for py in pkg_dir.glob("*.py"):
                if not py.is_symlink() and py.stem != "__init__" and not py.stem.startswith("_"):
                    public_mods.add(f"{pkg_name}.{py.stem}")
            for sub in pkg_dir.iterdir():
                if sub.is_dir() and not sub.is_symlink() and not sub.name.startswith("_"):
                    if (sub / "__init__.py").is_file():
                        public_mods.add(f"{pkg_name}.{sub.name}")
            report["unregistered_modules"] = sorted(public_mods - registered_modules)
            for mod in sorted(registered_modules):
                parts = mod.split(".")
                target = pkg_dir.joinpath(*parts[1:]) if parts[0] == pkg_name else root.joinpath(*parts)
                if not (target.with_suffix(".py").is_file() or (target / "__init__.py").is_file()):
                    report["stale_module_refs"].append(mod)

        exposure_patterns = (
            ("macos-home", re.compile(r"/Users/[A-Za-z0-9_-]+")),
            ("linux-home", re.compile(r"/home/[A-Za-z0-9_-]+")),
            ("windows-home", re.compile(r"C:\\\\?Users\\\\?[A-Za-z0-9_-]+")),
            ("github-pat", re.compile(r"ghp_[A-Za-z0-9]{20,}")),
            ("api-sk-token", re.compile(r"sk-[A-Za-z0-9]{20,}")),
        )
        for scan_path in [manifest_path] + ([entry_path] if entry_path.is_file() else []):
            txt = scan_path.read_text(encoding="utf-8")
            for label, pat in exposure_patterns:
                if pat.search(txt):
                    report["exposure_hits"].append(f"{scan_path.relative_to(root)}:{label}")

        report["ok"] = not (
            report["errors"]
            or report["missing_tab_views"]
            or report["missing_integrated_targets"]
            or report["unregistered_modules"]
            or report["stale_module_refs"]
            or report["exposure_hits"]
        )

    if args.as_json:
        print(json.dumps(report, indent=2))
    else:
        status = "PASS" if report["ok"] else "FAIL"
        print(f"[explorer-sync] {status}: {len(report['declared_tabs'])} tab(s), {len(report['unregistered_modules'])} unregistered, {len(report['stale_module_refs'])} stale, {len(report['exposure_hits'])} exposure hit(s)")
        for key in ("errors", "missing_tab_views", "missing_integrated_targets", "unregistered_modules", "stale_module_refs", "exposure_hits"):
            for item in report[key]:
                print(f"  - {key}: {item}", file=sys.stderr)

    return 0 if report["ok"] else 1


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    try:
        from agentteams.explorer_sync import main as at_main
    except ImportError:
        return _standalone_main(args)
    return int(at_main(args))


if __name__ == "__main__":
    raise SystemExit(main())

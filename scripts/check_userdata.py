#!/usr/bin/env python3
"""Check a Modrinth .mrpack for leftover user data before publishing.

PrismLauncher exports every file of the instance into ``overrides/`` except
resolved mods and resource packs, so logs, waypoints, caches, key histories and
device identifiers end up in the archive unless they are removed from the
instance before the export (see ``docs/DEVELOPMENT.md``).

Usage:
    python3 scripts/check_userdata.py [ARCHIVE ...] [--fix]

Without arguments the script scans every ``*.mrpack`` in the repository root.
It exits with status 1 when anything suspicious is found.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

# Paths (relative to the archive root) that never belong in a distributed pack.
USER_DATA_PREFIXES = (
    "overrides/.autoupdate/",
    "overrides/.cache/",
    "overrides/.fabric/",
    "overrides/.quilt/",
    "overrides/command_history.txt",
    "overrides/crash-reports/",
    "overrides/downloads/",
    "overrides/fancymenu_data/",
    "overrides/logs/",
    "overrides/modflared/bin/",
    "overrides/oneconfig/",
    "overrides/saves/",
    "overrides/screenshots/",
    "overrides/server-resource-packs/",
    "overrides/spiffy_instance_data/",
    "overrides/wwaypoints/",
)

USER_DATA_FILES = (
    "overrides/config/axiom/.axiom.json.backup",
    "overrides/config/axiom/imgui.ini",
    "overrides/config/flashback/imgui.ini",
    "overrides/config/flashbackturbo_telemetry.json",
    "overrides/config/sodium-fingerprint.json",
    "overrides/config/voicechat/category-volumes.properties",
    "overrides/config/voicechat/player-volumes.properties",
    "overrides/config/voicechat/username-cache.json",
    "overrides/config/voicechat/voicechat-client.properties",
)

# Text entries that are scanned for absolute paths and identifiers.
TEXT_SUFFIXES = (
    ".cfg",
    ".db",
    ".fmdata",
    ".ini",
    ".json",
    ".json5",
    ".jsonc",
    ".lewidget",
    ".mcmeta",
    ".properties",
    ".toml",
    ".txt",
    ".yaml",
    ".yml",
)

CONTENT_PATTERNS = (
    ("absolute Linux home path", re.compile(rb"/home/[A-Za-z0-9_.-]+/")),
    ("absolute Windows user path", re.compile(rb"[A-Za-z]:\\\\+Users\\\\+")),
    ("absolute macOS home path", re.compile(rb"/Users/[A-Za-z0-9_.-]+/")),
    ("PrismLauncher instance path", re.compile(rb"PrismLauncher/instances/")),
    ("telemetry identifier", re.compile(rb'"anonymous_id"')),
    ("authentication token", re.compile(rb"(?i)(accessToken|refreshToken|clientToken|sessionToken)\s*[:=]\s*\"?[A-Za-z0-9._-]{16,}")),
)

def is_user_data_path(name: str) -> bool:
    return name in USER_DATA_FILES or any(name.startswith(prefix) for prefix in USER_DATA_PREFIXES)


def is_text(name: str) -> bool:
    return name.endswith(TEXT_SUFFIXES)


def scan_text(name: str, data: bytes) -> list[str]:
    findings: list[str] = []
    for label, pattern in CONTENT_PATTERNS:
        match = pattern.search(data)
        if match:
            snippet = data[max(0, match.start() - 30):match.end() + 30].decode("utf-8", "replace")
            findings.append(f"{name}: {label}: ...{snippet.strip()}...")

    if name == "overrides/options.txt":
        for line in data.decode("utf-8", "replace").splitlines():
            key, _, value = line.partition(":")
            if key == "lastServer" and value:
                findings.append(f"{name}: last joined server: {value}")
            if key == "soundDevice" and value not in ('""', ""):
                findings.append(f"{name}: sound device name: {value}")

    if name == "overrides/config/sounds/chat.json":
        try:
            config = json.loads(data)
        except json.JSONDecodeError:
            return findings
        keywords = config.get("mentionKeywords") or []
        if keywords:
            findings.append(f"{name}: personal mention keywords: {', '.join(keywords)}")

    return findings


def scan_archive(path: Path) -> list[str]:
    findings: list[str] = []
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            name = info.filename
            if is_user_data_path(name):
                findings.append(f"{name}: user data file or directory")
                continue
            if is_text(name):
                findings.extend(scan_text(name, archive.read(info)))
    return findings


def sanitize(name: str, data: bytes) -> bytes:
    if name == "overrides/options.txt":
        lines = data.decode("utf-8", "replace").splitlines()
        fixed = []
        for line in lines:
            key, _, _ = line.partition(":")
            if key == "lastServer":
                fixed.append("lastServer:")
            elif key == "soundDevice":
                fixed.append('soundDevice:""')
            else:
                fixed.append(line)
        return ("\n".join(fixed) + ("\n" if lines else "")).encode()

    if name in ("overrides/config/sounds/chat.json", "overrides/config/flashback/flashback.json"):
        try:
            config = json.loads(data)
        except json.JSONDecodeError:
            return data
        if name.endswith("chat.json"):
            config["mentionKeywords"] = []
            indent = "\t"
        else:
            config.setdefault("internal", {})["recentReplays"] = []
            indent = 2
        return (json.dumps(config, indent=indent, ensure_ascii=False) + "\n").encode()

    return data


def fix_archive(path: Path) -> list[str]:
    backup = path.with_suffix(path.suffix + ".bak")
    shutil.copy2(path, backup)

    removed: list[str] = []
    with zipfile.ZipFile(path) as archive, tempfile.NamedTemporaryFile(
        dir=path.parent, suffix=".mrpack", delete=False
    ) as handle:
        temp_path = Path(handle.name)
        with zipfile.ZipFile(handle, "w", zipfile.ZIP_DEFLATED) as output:
            for info in archive.infolist():
                if info.is_dir():
                    continue
                data = archive.read(info)
                if is_user_data_path(info.filename):
                    removed.append(info.filename)
                    continue
                output.writestr(info, sanitize(info.filename, data))

    temp_path.replace(path)
    return removed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("archives", nargs="*", type=Path)
    parser.add_argument("--fix", action="store_true", help="rewrite the archive without user data (keeps a .bak copy)")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    archives = args.archives or sorted(root.glob("*.mrpack"))
    if not archives:
        print("No .mrpack files found.")
        return 0

    failed = False
    for archive in archives:
        if not archive.exists():
            print(f"{archive}: not found")
            failed = True
            continue

        if args.fix:
            for name in fix_archive(archive):
                print(f"removed: {archive.name}: {name}")

        findings = scan_archive(archive)
        if findings:
            failed = True
            print(f"\n{archive.name}: found {len(findings)} suspicious item(s):")
            for finding in findings:
                print(f"- {finding}")
        else:
            print(f"OK: {archive.name} contains no known user data")

    if failed:
        print("\nClean the instance before the export, or run with --fix.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

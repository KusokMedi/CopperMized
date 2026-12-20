# Development Guide

This document describes the repository structure and the basic workflow for maintaining CopperMized.

## Repository structure

- `pack/` contains the intended source tree for the Modrinth `.mrpack` layout.
- `docs/` contains developer and publishing documentation.
- `scripts/` contains helper scripts.
- `.github/` contains issue templates, the pull request template, and GitHub Actions.

## Modpack artifact

The current modpack artifact is `CopperMized 26.3.mrpack` at the repository root. It is a Modrinth modpack archive containing `modrinth.index.json` and an `overrides/` directory.

## Validation

Run the validation script to check any `.mrpack` file found in the repository root:

```bash
python3 scripts/validate_mrpack.py
```

The script checks that:

- the archive contains `modrinth.index.json` at its root;
- required fields are present (`name`, `versionId`, `dependencies`, `files`);
- `dependencies` contains `minecraft` and `fabric-loader`;
- every file entry has a unique path, download URLs, hashes, and file size;
- the declared file count matches the number of entries.

## Exporting from PrismLauncher

The maintainer exports the `.mrpack` manually from the PrismLauncher instance with **Export → Modrinth pack**. Prism resolves mods and resource packs through Modrinth and puts every other instance file into `overrides/`, including logs, caches and personal data.

### Cleaning user data before an export

Delete these paths from `minecraft/` before exporting. They are recreated by the game or mods on the next launch, so check them again before every export:

- `command_history.txt`, `.autoupdate/`, `downloads/`;
- `fancymenu_data/`, `wwaypoints/`, `oneconfig/`;
- `config/sodium-fingerprint.json`, `config/flashbackturbo_telemetry.json`;
- `config/axiom/imgui.ini`, `config/axiom/.axiom.json.backup`, `config/flashback/imgui.ini`;
- `config/voicechat/`;
- `config/resourceful-config-web.json`;
- `config/ExploitPreventer.json`, `config/flashback-extras.json`, `config/midnightlib.json` (configs of removed mods);
- `modflared/bin/` (downloaded `cloudflared` binary);
- user content folders: `saves/`, `screenshots/`, `shaderpacks/`, `texturepacks/`, `coremods/`, `server-resource-packs/`, `spiffy_instance_data/`.

In personal config files, clear the personal values but keep the pack settings:

- `config/flashback/flashback.json` — `internal.recentReplays` must be an empty array;
- `config/sounds/chat.json` — `mentionKeywords` must be an empty array;
- `options.txt` — `lastServer` and `soundDevice` must be empty.

Never delete pack content: `immersivepanoramas/` (custom panorama of the official server), `modflared/forced_tunnels.json` (Modflared tunnel host for `mc.kusokmedi.com`), `options.txt` and the default `config/` files, `icon.png`, `data/`, and `servers.dat`/`servers.dat_old` (they advertise the official GridMC server and the second server `GridMC (proxy II)` / `mc.kusokmedi.com`). Prism excludes `logs/`, `crash-reports/`, `.cache/`, `.fabric/`, and `.quilt/` automatically.

### Verifying the artifact

After exporting, scan the archive before committing or publishing it:

```bash
python3 scripts/check_userdata.py "CopperMized 26.3.mrpack"
```

The script reports user-data paths (logs, waypoints, FancyMenu buddy data, device fingerprints, telemetry IDs, voice chat caches) and absolute paths or identifiers inside config files. With `--fix` it rewrites the archive, keeps a `.bak` copy next to it, and clears known offenders such as personal chat mention keywords.

## Updating the included mod list

`INCLUDED-MODS.md` is generated from `modrinth.index.json`. Regenerate it whenever the modpack contents change. Do not edit the list by hand unless the artifact itself has changed.

## Commits

Use Conventional Commits. Keep each commit focused on a single logical change.

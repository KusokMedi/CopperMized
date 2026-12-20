# AGENTS.md — CopperMized repository context

## Project

CopperMized is a lightweight Fabric client-side Minecraft modpack focused on performance, FPS, and quality-of-life improvements. Minecraft version 26.3, Fabric Loader 0.20.1, Sodium is the core mod.

## Repository layout

- `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `INCLUDED-MODS.md`, `CHANGELOG.md`.
- `pack/` — intended source tree for the Modrinth `.mrpack` layout (`modrinth.index.json` + `overrides/`).
- `docs/` — developer and Modrinth publishing documentation.
- `scripts/validate_mrpack.py` — validates `.mrpack` structure.
- `scripts/check_userdata.py` — scans `.mrpack` archives for leftover user data.
- `.github/` — issue templates, pull request template, GitHub Actions.
- `CopperMized 26.3.mrpack` — current modpack artifact at repository root.

## Important rules

- Do not invent mods, versions, links, or test results. Derive the mod list from `modrinth.index.json` inside the `.mrpack`.
- Do not store `.jar` files in Git.
- Do not edit or replace the existing `.mrpack` unless explicitly asked. The maintainer always exports the `.mrpack` manually; never export, replace, or regenerate the artifact on your own initiative.
- Delete user data from `minecraft/` in the PrismLauncher instance before every export (list below). Delete only user data: keep `immersivepanoramas/` (pack panorama), game settings (`options.txt`, default `config/` files, `icon.png`, `data/`), `modflared/forced_tunnels.json` (Modflared tunnel host), and `servers.dat`/`servers.dat_old` (the official GridMC server and the second server `GridMC (proxy II)`).
- Do not mention user-data cleanup in `CHANGELOG.md` or other release notes: removing personal files from the instance before an export is routine maintenance, not a modpack change.
- After every export, run `python3 scripts/check_userdata.py "<archive>"` and do not publish an artifact with findings.
- Documentation is written in English.
- Commit messages follow Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, ...).
- License choice is pending; do not finalize or overwrite `LICENSE` without user confirmation.
- `overrides/servers.dat` and `overrides/servers.dat_old` are part of the modpack: they advertise the official GridMC server (`adequately-valet.tun.ply.gg`) with auto-downloaded resource packs and the second server `GridMC (proxy II)` (`mc.kusokmedi.com`). Do not remove, clear, or treat them as user data when cleaning the instance or editing the `.mrpack`.
- `modflared/forced_tunnels.json` (`["mc.kusokmedi.com"]`) is part of the modpack: it tells Modflared to connect to the second server through the Cloudflare tunnel. Do not delete it when cleaning user data or exporting the instance. `modflared/bin/` (the downloaded `cloudflared` binary) is generated data and must not be shipped.
- Release tags use the `vX.X.X` format (for example `v1.0`, `v1.0.1`). Release titles are `CopperMized [ClientVersion] (vX.X.X)` (for example `CopperMized 26.3 (v1.0.1)`). Do not create tags without the `v` prefix.

## User data in the PrismLauncher instance

Prism exports every instance file that is not a resolved mod or resource pack into `overrides/`. Before an export, remove from `minecraft/`:

`command_history.txt`, `.autoupdate/`, `downloads/`, `fancymenu_data/`, `wwaypoints/`, `oneconfig/`, `config/sodium-fingerprint.json`, `config/flashbackturbo_telemetry.json`, `config/axiom/imgui.ini`, `config/axiom/.axiom.json.backup`, `config/flashback/imgui.ini`, `config/voicechat/`, `config/resourceful-config-web.json`, `config/ExploitPreventer.json`, `config/flashback-extras.json`, `config/midnightlib.json`, `modflared/bin/`, and the user content folders (`saves/`, `screenshots/`, `shaderpacks/`, `texturepacks/`, `coremods/`, `server-resource-packs/`, `spiffy_instance_data/`).

Never delete pack content: `immersivepanoramas/`, `modflared/forced_tunnels.json`, `options.txt` and the default `config/` files, `icon.png`, `data/`, and `servers.dat`/`servers.dat_old` (the official GridMC server and `GridMC (proxy II)` / `mc.kusokmedi.com`).

Clear personal values while keeping the pack settings in `config/flashback/flashback.json` (`internal.recentReplays`), `config/sounds/chat.json` (`mentionKeywords`), and `options.txt` (`lastServer`, `soundDevice`).

`logs/`, `crash-reports/`, `.cache/`, `.fabric/`, and `.quilt/` are excluded by Prism automatically.

## Validation

```bash
python3 scripts/validate_mrpack.py
```

## Useful commands

- List repository files: `find . -path ./.git -prune -o -type f -print`
- Check Git status: `git status`
- Run repository checks locally: `python3 scripts/validate_mrpack.py`
- Check an exported `.mrpack` for user data: `python3 scripts/check_userdata.py "<archive>"`

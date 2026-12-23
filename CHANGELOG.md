# Changelog

All notable changes to CopperMized are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.4] - 2026-12-23

### Added

- New mod: InvMove.
- New resource pack: `[1.6] Enhanced Boss Bars.zip`.
- Added default InvMove configs (`config/invmove.json`, `config/invmove/`).

### Changed

- Bumped modpack version to `1.4` and refreshed `CopperMized 26.3.mrpack`.
- Updated Asphodel API and Smooth Scrolling to their latest 26.3-compatible releases.
- Updated the bundled `snappy_blocks` override to `1.0.1`.
- Refreshed the bundled Immersive Panoramas capture for `mc.kusokmedi.com`.
- Updated default keybinds and compatibility baselines/snapshots for the mod changes.
- Regenerated `INCLUDED-MODS.md` and updated `CREDITS.md` from the new `modrinth.index.json`.

### Removed

- Removed the Self Nametag mod.

## [1.3] - 2026-12-21

### Added

- New mods: Asphodel API, Clickthrough Plus, Modflared, Online PatPat, and PatPat.
- Added default configs for the new mods (`config/asphodel_api.toml`, `config/clickthrough.toml`, `config/no-pat-pat.json`, `config/patpat/`) and `modflared/forced_tunnels.json` for the `mc.kusokmedi.com` tunnel host.
- Added the `GridMC (proxy II)` server (`mc.kusokmedi.com`) to the bundled `servers.dat`/`servers.dat_old`.

### Changed

- Bumped modpack version to `1.3` and refreshed `CopperMized 26.3.mrpack`.
- Updated 10 mods to their latest 26.3-compatible releases: Accurate Block Placement Reborn, Dynamic Crosshair, Fabric API, Inventory Particles, ItemPhysic Lite Config, MossyLib, OneConfig, PolyCompose, Smooth Scrolling, and wWaypoints.
- Updated the bundled Immersive Panoramas capture to a `mc.kusokmedi.com` panorama.
- Updated default keybinds and compatibility baselines/snapshots for the added mods.
- Regenerated `INCLUDED-MODS.md` and updated `CREDITS.md` from the new `modrinth.index.json`.

## [1.2] - 2026-12-15

### Added

- `scripts/check_userdata.py`, which scans an exported `.mrpack` for leftover user data: logs, waypoints, FancyMenu buddy data, device fingerprints, telemetry IDs, voice chat caches, and absolute paths or identifiers inside config files.

### Changed

- Bumped modpack version to `1.2` and refreshed `CopperMized 26.3.mrpack`.
- Updated 39 mods to their latest 26.3-compatible releases: Accurate Block Placement Reborn, Axiom, BadOptimizations, Better Statistics Screen (+ TCDCommons API), Chat Animation, Cloth Config API, Consumable Optimizer, Drippy Loading Screen, Entity Culling, Fabric API, Fabric Language Kotlin, FancyMenu, Fast IP Ping, Flashback Turbo, Gamma Utils, ImmediatelyFast, Immersive Panoramas, Inventory Particles, ItemPhysic Lite Config, LambDynamicLights, Lithium, Mod Menu, ModernFix, MossyLib, Not Enough Animations, OneConfig, PolyCompose, Reese's Sodium Options, Simple Voice Chat, Sodium, Sodium Extra, Sound Physics Remastered, SpiffyHUD, Tick Sync, ViaFabricPlus, WalksyLib, YetAnotherConfigLib (YACL), and Zoomify.
- Immersive Panoramas 1.2 stores the bundled GridMC panorama in `immersivepanoramas/` instead of `config/immersivepanoramas/` and adds `config/immersivepanoramas.json`.
- Updated the bundled `snappy_blocks` override to `0.0.88`.
- Regenerated `INCLUDED-MODS.md` and refreshed the file names in `CREDITS.md` from the new `modrinth.index.json`.
- CI now compiles `scripts/check_userdata.py` and scans changed `.mrpack` files for user data.

### Removed

- Removed the remaining user data from the artifact: `fancymenu_data/`, `config/voicechat/`, `config/sodium-fingerprint.json`, `config/flashbackturbo_telemetry.json`, `config/axiom/imgui.ini`, `config/flashback/imgui.ini`, `config/resourceful-config-web.json`, and leftover configs of mods that are no longer included (`ExploitPreventer.json`, `flashback-extras.json`, `midnightlib.json`).
- Cleared personal values in `config/flashback/flashback.json` (`internal.recentReplays`) and `config/sounds/chat.json` (`mentionKeywords`) while keeping the pack settings.

## [1.1] - 2026-11-29

### Added

- New mods: Accurate Block Placement Reborn, AnimatedDoors, Cool Rain, Gamma Utils, Held Item Info, Immersive Panoramas, Inventory HUD+, Inventory Particles, ItemPhysic Lite (+ config lib), MossyLib, No Report Button, OneConfig, PolyCompose, and Sprint After Death.
- New resource packs: `CTM-Overhaul-V_6.0-Pre1.zip` and `VisibleOres26.1.zip`.
- New default configs and overrides for added mods/features (including Immersive Panoramas, FancyMenu, AuthMe, Gamma Utils, and related client settings).

### Changed

- Bumped modpack version to `1.1` and refreshed `CopperMized 26.3.mrpack`.
- Updated existing mods/libraries, including Sodium, Sodium Extra, Reese's Sodium Options, Lithium, Fabric API, Flashback, FancyMenu, Cloth Config, Entity Culling, Sound Physics Remastered, ViaFabricPlus, wWaypoints, Zoomify, BetterStats/TCDCommons, and others.
- Updated `INCLUDED-MODS.md` from the new `modrinth.index.json`.
- Updated `MODRINTH_README.md` to clarify Russian-player focus and manual language adjustment note.
- Updated repository `AGENTS.md` to note that the `.mrpack` is built/exported manually by the user.

### Removed

- Removed incompatible/problematic mods: `ExploitPreventer` and `flashback-extras`.
- Removed `Icon Branding Remover - For 1.8-1.21.8.zip` resource pack.
- Removed user-specific/local data from the artifact (e.g. waypoint data, download logs, autoupdate state, and local FancyMenu/voice chat cache data).

## [1.0.1] - 2026-11-16

### Changed

- Updated modpack configuration (MouseTweaks, render distance, Smooth Swapping, Axiom, Jade).
- Refreshed modpack artifact `CopperMized 26.3.mrpack` (versionId 1.0.1).

### Fixed

- Restored `servers.dat` and `servers.dat_old` advertising the official GridMC server (`adequately-valet.tun.ply.gg`) with auto-downloaded resource packs. These files are part of the modpack, not user data.

### Removed

- User-specific data from the modpack artifact (waypoints, FancyMenu last world, voice chat caches).
# Changelog

All notable changes to CopperMized are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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
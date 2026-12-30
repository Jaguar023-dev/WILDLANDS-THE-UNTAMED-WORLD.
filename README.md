# WILDLANDS: THE UNTAMED WORLD

An ambitious, fully offline, open-world adventure for Android phones and tablets, built with Unreal Engine 5.

## Project status

**Phase 0 — Foundation and Android build pipeline**

This is the clean starting point for the new WILDLANDS project. It is not a continuation of CITY OF LAWS.

- Engine baseline: Unreal Engine 5.8
- Target: Android ARM64 phones and tablets
- Rendering: mobile-first scalable settings
- Gameplay: designed for fully offline operation
- Automation: GitHub Actions validation plus a separate Unreal-enabled Android packaging runner

## Repository layout

- `WILDLANDS.uproject` — Unreal project descriptor
- `Source/Wildlands/` — native game module and build targets
- `Config/` — Android package, maps, input and mobile rendering defaults
- `.github/workflows/` — validation and Android packaging workflows
- `Docs/` — setup, build and project decisions
- `Content/` — Unreal assets will be added here in verified batches
- `AssetsSource/` — source asset records, licences and import notes

## Important build requirement

A normal GitHub-hosted runner does **not** include Unreal Engine. The Android packaging workflow therefore targets a self-hosted GitHub Actions runner labelled `ue5-android`, with a licensed Unreal Engine installation and the matching Android SDK/NDK/JDK configured. The ordinary validation workflow can run on GitHub-hosted runners immediately.

See [Docs/ANDROID_BUILD.md](Docs/ANDROID_BUILD.md) before attempting to package an APK.

## First development milestone

Establish a reproducible UE project and Android ARM64 packaging path before importing large assets or building the open world. No placeholder asset pack is being represented as finished game content.

## Licence and asset policy

The project source is not yet assigned an open-source licence. Every third-party model, texture, animation, sound or voice asset must have its licence and source recorded before it is committed. Do not commit Epic Marketplace/Fab assets unless their licence permits storage and use in this repository.

# Android build pipeline

## Engine baseline

The project descriptor is pinned to Unreal Engine 5.8. Keep the engine and Android toolchain versions aligned. Epic's Android requirements list SDK 35, NDK r27c and OpenJDK 21 for UE 5.8. Confirm exact patch/build-tools requirements against the installed engine before changing the runner image.

## Why there are two workflows

1. `validate.yml` runs on GitHub-hosted Ubuntu and checks project structure/configuration. It does not need Unreal Engine.
2. `android-package.yml` runs only when manually dispatched and requires a self-hosted runner with labels `self-hosted`, `linux`, `x64`, and `ue5-android`.

GitHub-hosted runners do not provide Unreal Engine. The packaging workflow cannot compile/cook/package the game until a runner has a licensed UE installation.

## Self-hosted runner requirements

Install and configure on the runner:

- Unreal Engine 5.8 with Android platform support and command-line tools
- Android SDK platform 35 and build tools 35.0.1, or exact versions required by the installed UE 5.8 build
- Android NDK r27c
- OpenJDK 21
- Git and standard Linux build dependencies required by Unreal
- Enough disk space for the engine, Android toolchain, Derived Data Cache and cooked output

Set these runner environment variables:

- `UE_ROOT`: absolute path to the Unreal Engine installation directory
- `ANDROID_HOME` or `ANDROID_SDK_ROOT`
- `JAVA_HOME`
- `NDKROOT` if required by the installed engine/toolchain

The runner must have access to an Unreal Engine installation under terms permitted by Epic's licence. Do not upload or redistribute engine binaries through this repository.

## Triggering a build

Open **Actions → WILDLANDS Android Package → Run workflow**. A successful run uploads an artifact named `WILDLANDS-Android-Development`.

The initial project is only a code/config foundation. It does not yet contain the finished playable world, final menu, characters or asset library. The first package is a pipeline smoke test, not a finished game.

## Android target

- Application ID: `com.wildlands.untamedworld`
- Architecture: ARM64
- Minimum Android API: 26
- Target Android API: 35
- Offline-first: no network-dependent gameplay services are included

Review store target API requirements again before release.

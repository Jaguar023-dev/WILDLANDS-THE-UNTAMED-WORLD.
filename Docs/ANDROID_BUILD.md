# Android build plan

## Engine
Godot 4.8 stable, GDScript, Compatibility renderer initially. This choice prioritises broad Android support and a phone-based workflow.

## Phone-based editor
Godot publishes an Android editor that can create, edit, run and export 2D/3D projects. It is early access and has limitations. For non-Gradle export from the Android editor, the normal Java and Android SDK installation is not required. Gradle export has extra requirements.

Official editor guide: https://docs.godotengine.org/en/stable/tutorials/editor/using_the_android_editor.html
Android export guide: https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html

## GitHub Actions
The public repository uses GitHub-hosted Actions for headless validation. No persistent server or self-hosted runner is needed for validation. APK export will be added after Android export presets and signing are configured.

## Offline guarantee
Gameplay must not depend on network access. No mandatory login, analytics, remote assets, server-side saves or post-install downloads. Runtime assets must ship inside the APK or its permitted expansion package.

## Verification
Headless validation is not proof of a working APK or playable game. APK export, installation, frame rate, thermal behaviour, memory use and offline operation require separate tests on real Android devices.

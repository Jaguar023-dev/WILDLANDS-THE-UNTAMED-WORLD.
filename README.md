# WILDLANDS: THE UNTAMED WORLD

An Android-first, fully offline open-world wildlife and exploration game built with Godot 4.8.

## Engine migration
This project is migrating from Unreal Engine to Godot. Godot is free and open source under the MIT licence. The previous Unreal foundation remains preserved on the Repo branch; this migration is isolated on godot-migration.

## Target experience
- Android phones and tablets.
- One enormous, continuous African-inspired world.
- Offline gameplay after installation; no mandatory game servers or downloads.
- Mountains, valleys, forests, rivers, lakes, oceans, settlements and cities.
- Wildlife, people, accessible buildings, vehicles, aircraft and boats.
- Real 3D models, textures, materials, rigs, animation and audio with recorded source/licence details.
- Local saves and mobile touch controls.

## Rendering strategy
The project starts with Godot's Compatibility renderer for broad Android support. Detailed assets, efficient lighting, level-of-detail, occlusion and careful memory budgets will be used to push visual quality while testing on real devices. Godot does not automatically provide Unreal-level graphics; this is a performance-conscious mobile design.

## Current status
This is the engine migration foundation. The boot scene is only a project-start test, not a playable world. No finished environment, imported asset library or APK is claimed yet.

## Layout
- Scenes/ and Scripts/ contain Godot project files.
- AssetsSource/ tracks third-party asset sources and licences.
- Docs/ contains build notes.
- .github/workflows/ contains GitHub Actions validation.

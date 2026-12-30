# WILDLANDS — Scene 1 asset acquisition plan

Scene 1 is the African savanna showcase. This register distinguishes downloaded files from planned/engine-generated systems.

## Already present in Assets/Models
| Asset | Source | Licence |
|---|---|---|
| Umbrella acacia LOD1 | https://tevy.dev/models/umbrella-acacia | CC0 1.0 |
| Savanna grass patch LOD1 | https://tevy.dev/models/savanna-grass-patch | CC0 1.0 |
| Savanna thornbush LOD2 | https://tevy.dev/models/savanna-thornbush | CC0 1.0 |
| Kopje boulder cluster | https://3dassets.dev/assets/savanna-wildlife-kopje-boulder-cluster-e7eee35e | CC0 1.0 |

## New wildlife acquisition batch
The acquisition workflow downloads original binary GLB files from Mint's published free-model download routes. Mint states these library models are CC0 1.0. The GLBs are static meshes unless the specific source page explicitly says otherwise; do not assume they include rigs or animation.

Planned models: African lion, African elephant, giraffe, plains zebra, gazelle, cheetah, leopard, crocodile, hyena, impala, cape buffalo, white rhinoceros, warthog, blue wildebeest, ostrich, hippopotamus.

Source collection: https://mint.gg/free-3d-safari-animal-models
Licence: CC0 1.0 Universal, as stated by Mint on the collection and individual model pages.
Format: GLB (binary glTF 2.0), with embedded materials/textures where supplied.

## Scene 1 asset coverage
- Terrain: current scene uses generated terrain mesh and collision. Future terrain texture maps and terrain detail meshes are a separate batch.
- Vegetation and rocks: four real GLBs already present above.
- Wildlife: acquired in this batch; animation/rig availability must be inspected separately.
- Water: currently generated as a water surface; later add shoreline/foam details if a suitable mobile-friendly CC0 asset is found.
- Player: no suitable rigged third-person player has yet been verified and acquired.
- Audio: no wildlife/environment audio has yet been verified and acquired.
- Effects: dust, insects, water ripples and weather remain to be implemented or sourced.
- All game assets must be stored locally and packaged into the Android build. No runtime asset downloads.

## Quality gate
Every acquired model must pass HTTP download and non-empty file check, GLB magic/header check, Godot 4.8 headless import, and repository commit with source/licence record.
A successful import does not prove that a model is rigged, animated, anatomically accurate, or optimized for Android. Those are separate review steps.

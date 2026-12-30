#!/usr/bin/env python3
"""Download verified CC0 GLB landscape modules for WILDLANDS Scene 1."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError
import hashlib
import json
import time

ROOT = Path("Assets/Models/EnvironmentGeometry")
ROOT.mkdir(parents=True, exist_ok=True)
UA = "WILDLANDS-Asset-Acquirer/1.0 (+https://github.com/Jaguar023-dev/WILDLANDS-THE-UNTAMED-WORLD.)"

ASSETS = [
    {
        "file": "alpine_mountain_range.glb",
        "name": "Alpine Mountain Range",
        "url": "https://mint.gg/free-3d-models/download/alpine-mountain-range.glb",
        "page": "https://mint.gg/free-3d-models/alpine-mountain-range",
        "triangles": 26190,
        "size": 1332368,
        "use": "Distant mountain silhouette and highland terrain reference; snow detail can be hidden by placement or material treatment."
    },
    {
        "file": "river_valley_landscape.glb",
        "name": "River Valley Landscape",
        "url": "https://mint.gg/free-3d-models/download/river-valley-landscape.glb",
        "page": "https://mint.gg/free-3d-models/river-valley-landscape",
        "triangles": 38376,
        "size": None,
        "use": "River and valley composition module/reference; inspect and separate water/terrain meshes before integration."
    },
    {
        "file": "swamp_landscape_dead_trees.glb",
        "name": "Swamp Landscape With Dead Trees",
        "url": "https://mint.gg/free-3d-models/download/swamp-landscape-with-dead-trees.glb",
        "page": "https://mint.gg/free-3d-models/swamp-landscape-with-dead-trees",
        "triangles": 26130,
        "size": 1201052,
        "use": "Wetland/marsh dressing module; inspect mesh separation and scale before integration."
    },
    {
        "file": "granite_cliff_rock.glb",
        "name": "Granite Cliff Rock",
        "url": "https://mint.gg/free-3d-models/download/granite-cliff-rock.glb",
        "page": "https://mint.gg/free-3d-models/granite-cliff-rock",
        "triangles": 19614,
        "size": None,
        "use": "Rocky escarpments, cliff faces and kopje variation."
    },
    {
        "file": "brown_karoo_boulder.glb",
        "name": "Brown Karoo Boulder",
        "url": "https://mint.gg/free-3d-models/download/brown-karoo-boulder.glb",
        "page": "https://mint.gg/free-3d-models/brown-karoo-boulder",
        "triangles": 19393,
        "size": None,
        "use": "African dryland sandstone outcrops and riverbed boulders."
    },
    {
        "file": "coastal_cliffs_beach.glb",
        "name": "Coastal Cliffs With Beach",
        "url": "https://mint.gg/free-3d-models/download/coastal-cliffs-with-beach.glb",
        "page": "https://mint.gg/free-3d-models/coastal-cliffs-with-beach",
        "triangles": 32444,
        "size": 1769384,
        "use": "Coastal cliff/beach module for later shoreline regions; not part of the inland savanna core."
    },
]

def download(asset):
    target = ROOT / asset["file"]
    if target.exists() and target.stat().st_size > 1024:
        data = target.read_bytes()
    else:
        last_error = None
        for attempt in range(4):
            try:
                req = Request(asset["url"], headers={"User-Agent": UA, "Accept": "model/gltf-binary,application/octet-stream,*/*"})
                with urlopen(req, timeout=180) as response:
                    data = response.read()
                break
            except Exception as exc:
                last_error = exc
                time.sleep(2 * (attempt + 1))
        else:
            raise RuntimeError(f"Download failed for {asset['name']}: {last_error}")
    if len(data) < 1024 or data[:4] != b"glTF":
        raise ValueError(f"{asset['name']} is not a valid binary GLB (magic/size check failed)")
    if asset["size"] and len(data) != asset["size"]:
        raise ValueError(f"{asset['name']} size mismatch: expected {asset['size']}, received {len(data)}")
    target.write_bytes(data)
    return len(data), hashlib.sha256(data).hexdigest()

manifest = [
    "# Scene 1 environment geometry assets",
    "",
    "All models below are published by Mint under CC0 1.0 Universal, as stated on their individual source pages. Free commercial use and modification are permitted without attribution.",
    "Licence: https://creativecommons.org/publicdomain/zero/1.0/",
    "Source catalogue: https://mint.gg/free-realistic-3d-rock-models",
    "",
    "| File | Model | Triangles (source) | Download size | SHA-256 | Intended use | Source |",
    "|---|---|---:|---:|---|---|---|",
]
total = 0
for asset in ASSETS:
    size, digest = download(asset)
    total += size
    manifest.append(
        f"| {asset['file']} | {asset['name']} | {asset['triangles']:,} | {size:,} bytes | "
        f"`{digest}` | {asset['use']} | {asset['page']} |"
    )
    print(f"ACQUIRED {asset['file']}: {size:,} bytes; SHA-256 {digest}")

manifest += [
    "",
    f"Total: {len(ASSETS)} GLB files, {total:,} bytes.",
    "",
    "Validation performed by this script: HTTP download, binary GLB magic, minimum file size, and exact published byte size where the source page states one. Godot headless import is performed by the workflow.",
    "Important: these are static geometry modules, not a finished continuous world. Confirm mesh/material structure, dimensions, collision, LOD and mobile texture budgets before placing them in the playable scene. Some are complete diorama-like landscape modules and may be used as reference or selectively separated rather than dropped into the world unchanged.",
]
(ROOT / "SOURCES.md").write_text("\n".join(manifest) + "\n", encoding="utf-8")
print(f"Environment geometry acquisition complete: {len(ASSETS)} GLBs, {total:,} bytes.")

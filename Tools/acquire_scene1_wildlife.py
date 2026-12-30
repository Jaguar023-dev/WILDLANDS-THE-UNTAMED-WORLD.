#!/usr/bin/env python3
"""Download and validate the Scene 1 CC0 wildlife GLBs."""
from pathlib import Path
from urllib.request import Request, urlopen
import time

ASSETS = [
    ("african_lion.glb", "african-lion"),
    ("african_elephant.glb", "african-elephant"),
    ("giraffe.glb", "giraffe"),
    ("plains_zebra.glb", "plains-zebra"),
    ("gazelle.glb", "gazelle"),
    ("cheetah.glb", "cheetah"),
    ("leopard.glb", "leopard"),
    ("saltwater_crocodile.glb", "saltwater-crocodile"),
    ("hyena.glb", "hyena"),
    ("impala_antelope.glb", "impala-antelope"),
    ("cape_buffalo.glb", "cape-buffalo"),
    ("white_rhinoceros.glb", "white-rhinoceros"),
    ("warthog.glb", "warthog"),
    ("blue_wildebeest.glb", "blue-wildebeest"),
    ("ostrich.glb", "ostrich"),
    ("hippopotamus.glb", "hippopotamus"),
]
DEST = Path("Assets/Models/Wildlife")
DEST.mkdir(parents=True, exist_ok=True)

def fetch(slug: str, target: Path) -> bytes:
    url = f"https://mint.gg/free-3d-models/download/{slug}.glb"
    last_error = None
    for attempt in range(4):
        try:
            req = Request(url, headers={
                "User-Agent": "WILDLANDS-Scene1-Asset-Acquirer/1.0",
                "Accept": "model/gltf-binary,application/octet-stream,*/*",
            })
            with urlopen(req, timeout=90) as response:
                data = response.read()
            if len(data) < 1024 or data[:4] != b"glTF":
                raise ValueError(f"{slug}: response is not a binary GLB (size={len(data)}, header={data[:16]!r})")
            target.write_bytes(data)
            return data
        except Exception as exc:
            last_error = exc
            if attempt < 3:
                time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"Could not acquire {slug}: {last_error}")

results = []
for filename, slug in ASSETS:
    data = fetch(slug, DEST / filename)
    results.append((filename, len(data), slug))
    print(f"ACQUIRED {filename}: {len(data):,} bytes")

lines = [
    "# Scene 1 wildlife asset manifest",
    "",
    "Downloaded binary GLB files from Mint's published free-model routes.",
    "Mint identifies this library as CC0 1.0 Universal. Source: https://mint.gg/free-3d-safari-animal-models",
    "",
    "| File | Size (bytes) | Source page | Licence |",
    "|---|---:|---|---|",
]
for filename, size, slug in results:
    lines.append(f"| {filename} | {size} | https://mint.gg/free-3d-models/{slug} | CC0 1.0 |")
lines += ["", "These source files are static GLB meshes unless an individual source page explicitly identifies an animated variant. No skeleton or animation is assumed.", ""]
(DEST / "SOURCES.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Validated {len(results)} GLB wildlife assets.")

# Workflow trigger revision: acquisition remains deterministic and repeatable.

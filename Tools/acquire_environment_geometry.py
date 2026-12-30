#!/usr/bin/env python3
"""Acquire verified CC0 landscape GLBs for WILDLANDS Scene 1."""
from __future__ import annotations
import hashlib
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "Assets" / "Models" / "EnvironmentGeometry"
ASSETS = [
    ("alpine_mountain_range.glb", "https://mint.gg/free-3d-models/download/alpine-mountain-range.glb", "Alpine Mountain Range", "26,190", "Distant highland silhouette; avoid snow in the playable savanna foreground."),
    ("river_valley_landscape.glb", "https://mint.gg/free-3d-models/download/river-valley-landscape.glb", "River Valley Landscape", "38,376", "River-valley terrain reference/module."),
    ("swamp_landscape_with_dead_trees.glb", "https://mint.gg/free-3d-models/download/swamp-landscape-with-dead-trees.glb", "Swamp Landscape With Dead Trees", "26,130", "Wetland and marsh reference/module."),
    ("granite_cliff_rock.glb", "https://mint.gg/free-3d-models/download/granite-cliff-rock.glb", "Granite Cliff Rock", "19,614", "Cliff and escarpment rock formation."),
    ("brown_karoo_boulder.glb", "https://mint.gg/free-3d-models/download/brown-karoo-boulder.glb", "Brown Karoo Boulder", "19,393", "African dryland boulder formation."),
    ("coastal_cliffs_with_beach.glb", "https://mint.gg/free-3d-models/download/coastal-cliffs-with-beach.glb", "Coastal Cliffs With Beach", "32,444", "Future coastal region module, not core inland savanna."),
]

def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    rows = ["# Scene 1 environment geometry sources", "", "All listed models are published by Mint as CC0 1.0. Verify each asset in-engine before use.", ""]
    for filename, url, title, triangles, intended in ASSETS:
        target = DEST / filename
        if not target.exists():
            request = urllib.request.Request(url, headers={"User-Agent": "WILDLANDS-Asset-Acquisition/1.0 (GitHub Actions)"})
            with urllib.request.urlopen(request, timeout=90) as response:
                data = response.read()
            if len(data) < 1000 or data[:4] != b"glTF":
                raise RuntimeError(f"{title}: response is not a valid binary GLB ({len(data)} bytes)")
            target.write_bytes(data)
        data = target.read_bytes()
        if len(data) < 1000 or data[:4] != b"glTF":
            raise RuntimeError(f"{title}: invalid GLB at {target}")
        digest = hashlib.sha256(data).hexdigest()
        rows += [f"## {title}", f"- File: `{filename}`", f"- Source: https://mint.gg/free-3d-models/{filename[:-4].replace('_', '-')}", f"- Direct download: {url}", "- Licence: CC0 1.0 (as stated on source page)", f"- Published triangles: {triangles}", f"- Downloaded size: {len(data):,} bytes", f"- SHA-256: `{digest}`", f"- Intended use: {intended}", ""]
        print(f"Verified {filename}: {len(data):,} bytes SHA256={digest}")
    (DEST / "SOURCES.md").write_text("\n".join(rows), encoding="utf-8")
    print(f"Acquired and verified {len(ASSETS)} environment GLBs.")

if __name__ == "__main__":
    main()

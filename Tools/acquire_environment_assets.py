#!/usr/bin/env python3
"""Acquire curated CC0 terrain/environment materials and sky lighting from Poly Haven."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import hashlib, json, re, time

BASE = "https://api.polyhaven.com"
UA = "WILDLANDS/0.1 (https://github.com/Jaguar023-dev/WILDLANDS-THE-UNTAMED-WORLD.; offline Android wildlife game)"
ROOT = Path("Assets/Environment")
TEXTURE_DIR = ROOT / "Textures"
HDRI_DIR = ROOT / "HDRI"
TEXTURE_DIR.mkdir(parents=True, exist_ok=True)
HDRI_DIR.mkdir(parents=True, exist_ok=True)

def get_json(url):
    req = Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode("utf-8"))

def download(url, target, expected_md5=None):
    if target.exists() and target.stat().st_size > 2048:
        return target.stat().st_size
    req = Request(url, headers={"User-Agent": UA})
    last = None
    for n in range(4):
        try:
            with urlopen(req, timeout=180) as r:
                data = r.read()
            if len(data) < 2048:
                raise ValueError("download too small")
            if expected_md5 and hashlib.md5(data).hexdigest() != expected_md5:
                raise ValueError("MD5 mismatch")
            target.write_bytes(data)
            return len(data)
        except Exception as e:
            last = e
            time.sleep(2 * (n + 1))
    raise RuntimeError(f"{url}: {last}")

def score(meta, words):
    hay = " ".join([meta.get("name",""), meta.get("description",""), meta.get("category","")] + meta.get("tags",[])).lower()
    return sum(1 for w in words if w in hay)

# Carefully capped for mobile project size; 1K maps are source assets, not final runtime settings.
texture_catalogue = get_json(BASE + "/assets?type=textures")
texture_rules = [
    ("rock_stone", ["rock", "stone", "cliff", "boulder"]),
    ("soil_dirt", ["soil", "dirt", "ground", "earth"]),
    ("sand_gravel", ["sand", "gravel", "desert"]),
    ("grass_ground", ["grass", "meadow", "field", "ground"]),
    ("bark_wood", ["bark", "tree", "wood"]),
    ("leaf_foliage", ["leaf", "leaves", "foliage", "plant"]),
]
chosen = {}
for group, words in texture_rules:
    ranked = sorted(texture_catalogue.items(), key=lambda kv: score(kv[1], words), reverse=True)
    for asset_id, meta in ranked:
        if score(meta, words) and asset_id not in chosen:
            chosen[asset_id] = (group, meta)
            break

manifest = [
    "# Environment asset acquisition manifest",
    "",
    "Downloaded source files are Poly Haven CC0 assets. They are source-quality assets; optimize/resample for Android before runtime use.",
    "Poly Haven asset licence: https://polyhaven.com/license",
    "Poly Haven API terms require identifying the project in the User-Agent; assets are CC0 and the API is free.",
    "",
    "| File | Asset | Type | Licence | Source |",
    "|---|---|---|---|---|",
]
ok = 0
for asset_id, (group, meta) in chosen.items():
    try:
        files = get_json(f"{BASE}/files/{asset_id}")
        # Poly Haven texture files are grouped by map, resolution and format.
        for map_name, resolutions in files.items():
            if not isinstance(resolutions, dict):
                continue
            res = resolutions.get("1k") or resolutions.get("2k") or resolutions.get("1k-JPG")
            if not isinstance(res, dict):
                continue
            item = res.get("jpg") or res.get("png")
            if not isinstance(item, dict) or not item.get("url"):
                continue
            safe_map = re.sub(r"[^a-z0-9]+", "_", map_name.lower()).strip("_")
            ext = "jpg" if "jpg" in res else "png"
            filename = f"{asset_id}_{safe_map}.{ext}"
            size = download(item["url"], TEXTURE_DIR / filename, item.get("md5"))
            manifest.append(f"| {filename} | {meta.get('name', asset_id)} | Texture {map_name} ({group}) | CC0 | https://polyhaven.com/a/{asset_id} |")
            ok += 1
        print(f"TEXTURE {asset_id}: processed")
    except Exception as e:
        print(f"SKIP texture {asset_id}: {e}")

hdri_catalogue = get_json(BASE + "/assets?type=hdris")
hdri_words = ["outdoor", "landscape", "sun", "cloud", "sky", "mountain", "forest", "savanna", "sunset", "overcast"]
ranked = sorted(hdri_catalogue.items(), key=lambda kv: score(kv[1], hdri_words), reverse=True)
for asset_id, meta in ranked:
    if not score(meta, hdri_words):
        continue
    try:
        files = get_json(f"{BASE}/files/{asset_id}")
        hdri = files.get("hdri", {})
        res = hdri.get("1k") or hdri.get("2k") or {}
        item = res.get("hdr")
        if not isinstance(item, dict) or not item.get("url"):
            continue
        filename = f"{asset_id}_1k.hdr"
        download(item["url"], HDRI_DIR / filename, item.get("md5"))
        manifest.append(f"| {filename} | {meta.get('name', asset_id)} | HDRI environment lighting | CC0 | https://polyhaven.com/a/{asset_id} |")
        ok += 1
        print(f"HDRI {asset_id}: acquired")
        if sum(1 for x in manifest if "HDRI environment lighting" in x) >= 4:
            break
    except Exception as e:
        print(f"SKIP HDRI {asset_id}: {e}")

manifest += [
    "",
    "Selection is curated automatically by relevant names, descriptions, categories and tags. Every downloaded file is checked for non-trivial size and, when supplied by the API, MD5.",
    "Poly Haven requires clear project credit when using its live API. Add 'Environment assets from Poly Haven' to the game's credits screen.",
    "",
]
(ROOT / "SOURCES.md").write_text("\n".join(manifest), encoding="utf-8")
if ok == 0:
    raise SystemExit("No environment files were acquired; refusing a false-success commit.")
print(f"Environment acquisition complete: {ok} source files.")

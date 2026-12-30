#!/usr/bin/env python3
"""Acquire and validate Scene 1 CC0 African wildlife GLBs from Mint."""
from pathlib import Path
from urllib.request import Request, urlopen
import time

# Existing species are retained. New additions broaden mammals, birds and age variants.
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
    # Additional African mammals
    ("african_lioness.glb", "african-lioness"),
    ("african_wild_dog.glb", "african-wild-dog"),
    ("african_aardvark.glb", "african-aardvark"),
    ("african_civet.glb", "african-civet"),
    ("african_wild_ass.glb", "african-wild-ass"),
    ("black_backed_jackal.glb", "black-backed-jackal"),
    ("bongo_antelope.glb", "bongo-antelope"),
    ("caracal.glb", "caracal-wild-cat"),
    ("gelada_baboon.glb", "gelada-baboon"),
    ("gemsbok_oryx.glb", "gemsbok-oryx"),
    ("greater_kudu.glb", "greater-kudu"),
    ("ground_pangolin.glb", "ground-pangolin"),
    ("hamadryas_baboon.glb", "hamadryas-baboon"),
    ("honey_badger.glb", "honey-badger"),
    ("mandrill_monkey.glb", "mandrill-monkey"),
    ("meerkat.glb", "meerkat-standing"),
    ("nyala_antelope.glb", "nyala-antelope"),
    ("olive_baboon.glb", "olive-baboon"),
    ("roan_antelope.glb", "roan-antelope"),
    ("sable_antelope.glb", "sable-antelope"),
    ("serval.glb", "serval-wild-cat"),
    ("thomsons_gazelle.glb", "thomsons-gazelle"),
    ("topi_antelope.glb", "topi-antelope"),
    # African birds
    ("african_grey_parrot.glb", "african-grey-parrot"),
    ("secretary_bird.glb", "secretary-bird"),
    ("griffon_vulture.glb", "griffon-vulture"),
    ("pink_flamingo.glb", "pink-flamingo"),
    # Young animals and herd-life variants
    ("baby_elephant.glb", "baby-elephant"),
    ("baby_giraffe.glb", "baby-giraffe"),
    ("baby_hippo.glb", "baby-hippo"),
    ("baby_rhinoceros.glb", "baby-rhinoceros"),
    ("lion_cub.glb", "lion-cub"),
    ("leopard_cub.glb", "leopard-cub"),
    ("cheetah_cub.glb", "cheetah-cub"),
    ("zebra_foal.glb", "zebra-foal"),
]
DEST = Path("Assets/Models/Wildlife")
DEST.mkdir(parents=True, exist_ok=True)

def fetch(slug: str, target: Path) -> bytes:
    url = f"https://mint.gg/free-3d-models/download/{slug}.glb"
    last_error = None
    for attempt in range(4):
        try:
            req = Request(url, headers={
                "User-Agent": "WILDLANDS-Scene1-Asset-Acquirer/1.1",
                "Accept": "model/gltf-binary,application/octet-stream,*/*",
            })
            with urlopen(req, timeout=90) as response:
                data = response.read()
            if len(data) < 1024 or data[:4] != b"glTF":
                raise ValueError(f"{slug}: not a binary GLB (size={len(data)}, header={data[:16]!r})")
            target.write_bytes(data)
            return data
        except Exception as exc:
            last_error = exc
            if attempt < 3:
                time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"Could not acquire {slug}: {last_error}")

results = []
for filename, slug in ASSETS:
    target = DEST / filename
    if target.exists() and target.stat().st_size >= 1024:
        data = target.read_bytes()
        if data[:4] == b"glTF":
            results.append((filename, len(data), slug))
            print(f"KEPT {filename}: {len(data):,} bytes")
            continue
    data = fetch(slug, target)
    results.append((filename, len(data), slug))
    print(f"ACQUIRED {filename}: {len(data):,} bytes")

lines = [
    "# Scene 1 wildlife asset manifest",
    "",
    "Binary GLB models downloaded from Mint's published free-model routes.",
    "Mint identifies this model collection as CC0 1.0 Universal; source catalogue: https://mint.gg/free-3d-models/collection/african-animals",
    "",
    "| File | Size (bytes) | Source page | Licence |",
    "|---|---:|---|---|",
]
for filename, size, slug in results:
    lines.append(f"| {filename} | {size} | https://mint.gg/free-3d-models/{slug} | CC0 1.0 |")
lines += [
    "",
    "GLB header and non-trivial file size are checked before retention. These checks do not prove skeletons or animations; inspect each model's glTF nodes, skins and animation tracks separately.",
    "",
]
(DEST / "SOURCES.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Validated {len(results)} wildlife GLBs in the manifest.")

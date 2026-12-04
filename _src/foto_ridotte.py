"""Crea le versioni ridotte delle fotografie descritte in contenuti/foto.py.

Uso, dalla cartella principale del sito:  python _src/foto_ridotte.py
Serve Pillow (pip install pillow). Per ogni foto scrive, accanto all'originale,
i file «nome-480.jpg» e «nome-800.jpg» (solo le larghezze minori dell'originale),
senza dati EXIF, e «nome-192.jpg» per i ritratti dei professionisti in sito.py.
build.py li trova da solo e li elenca nell'attributo srcset.
"""
import pathlib
import sys

from PIL import Image

RADICE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RADICE / "_src"))
from contenuti.foto import FOTO  # noqa: E402
import sito as S  # noqa: E402

LARGHEZZE = (480, 800)

for chiave, f in FOTO.items():
    originale = RADICE / f["file"]
    with Image.open(originale) as im:
        im = im.convert("RGB")
        for w in LARGHEZZE:
            if w >= im.width:
                continue
            h = round(im.height * w / im.width)
            ridotta = im.resize((w, h), Image.LANCZOS)
            dest = originale.with_name(f"{originale.stem}-{w}{originale.suffix}")
            ridotta.save(dest, "JPEG", quality=80, optimize=True, progressive=True)
            print(f"{dest.relative_to(RADICE).as_posix()}  {w}x{h}  {dest.stat().st_size // 1024} KB")

# Ritratti dei professionisti: si vedono a 96 px, quindi 192 px bastano anche agli schermi 2x
for x in S.PROFESSIONISTI:
    if not x.get("foto"):
        continue
    originale = RADICE / x["foto"]
    with Image.open(originale) as im:
        im = im.convert("RGB")
        if im.width <= 192:
            continue
        ridotta = im.resize((192, round(im.height * 192 / im.width)), Image.LANCZOS)
        dest = originale.with_name(f"{originale.stem}-192{originale.suffix}")
        ridotta.save(dest, "JPEG", quality=82, optimize=True, progressive=True)
        print(f"{dest.relative_to(RADICE).as_posix()}  {ridotta.width}x{ridotta.height}  {dest.stat().st_size // 1024} KB")

# Immagini degli articoli del blog (assets/blog/): stesse larghezze ridotte
for originale in sorted((RADICE / "assets" / "blog").glob("*.jpg")):
    if originale.stem.endswith(tuple(f"-{w}" for w in LARGHEZZE)):
        continue
    with Image.open(originale) as im:
        im = im.convert("RGB")
        for w in LARGHEZZE:
            if w >= im.width:
                continue
            h = round(im.height * w / im.width)
            dest = originale.with_name(f"{originale.stem}-{w}{originale.suffix}")
            im.resize((w, h), Image.LANCZOS).save(dest, "JPEG", quality=80, optimize=True, progressive=True)
            print(f"{dest.relative_to(RADICE).as_posix()}  {w}x{h}  {dest.stat().st_size // 1024} KB")

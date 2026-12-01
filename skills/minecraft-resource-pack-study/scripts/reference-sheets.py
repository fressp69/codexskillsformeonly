#!/usr/bin/env python3
"""Generate local contact sheets from exact reference assets; never extract or execute pack code."""
import argparse
import hashlib
import io
import json
import math
import runpy
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "references/source-atlas/manifest.json"

def sheet(pack, source, out):
    with zipfile.ZipFile(source) as archive:
        if pack.get("cats"):
            reader = runpy.run_path(str(ROOT / "scripts/cats-to-study-zip.py"))
            if archive.getinfo("pack.cats").file_size > reader["MAX_ARCHIVE"]:
                raise ValueError("CATS member exceeds reader limit")
            wanted = {e["path"] for e in pack["examples"]}
            assets = {n: data for n, data in reader["decode"](archive.read("pack.cats")) if n in wanted}
            def get(path):
                return assets[path]
        else:
            def get(path):
                if archive.getinfo(path).file_size > 64 * 1024 * 1024:
                    raise ValueError("PNG exceeds member limit")
                return archive.read(path)
        tiles = []
        for example in pack["examples"]:
            try:
                with Image.open(io.BytesIO(get(example["path"]))) as src:
                    image = src.convert("RGBA")
                if example.get("frame_height"):
                    image = image.crop((0, 0, image.width, example["frame_height"]))
                tiles.append((example, image))
            except (KeyError, ValueError, OSError) as exc:
                print("Missing/unreadable:", pack["id"], example["path"], str(exc))
        if not tiles:
            return
        cols = 4
        tw, th = 248, 270
        canvas = Image.new("RGB", (cols*tw, 44+math.ceil(len(tiles)/cols)*th), "#202632")
        draw = ImageDraw.Draw(canvas)
        draw.text((12, 12), pack["archive"]+" | original source pixels, local study only", fill="white")
        for i, (example, image) in enumerate(tiles):
            x, y = (i % cols)*tw+10, 44+(i//cols)*th
            width, height = image.size
            scale = min(224/width, 210/height)
            if scale >= 1:
                scale = max(1, int(scale))
            sample = image.resize((max(1, round(width*scale)),max(1, round(height*scale))), Image.Resampling.NEAREST)
            bg = Image.new("RGB", (224,210), "#424957")
            checker = ImageDraw.Draw(bg)
            for cy in range(0,210,8):
                for cx in range(0,224,8):
                    if (cx//8+cy//8)%2:
                        checker.rectangle((cx,cy,cx+7,cy+7),fill="#515a69")
            bg.paste(sample,((224-sample.width)//2,(210-sample.height)//2),sample)
            canvas.paste(bg,(x,y))
            draw.text((x,y+215),example["title"],fill="white")
            draw.text((x,y+232),f"{width} x {height} pixels",fill="#a9b9cc")
            draw.text((x,y+247),example["lesson"][:36],fill="#a9b9cc")
        canvas.save(out / (pack["id"]+"-reference.png"))
        print(pack["id"],"rendered",len(tiles),"of",len(pack["examples"]),"examples")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--packs",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--only",action="append",help="Pack ID; repeat to select multiple")
    a=p.parse_args()
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
    a.out.mkdir(parents=True,exist_ok=True)
    for pack in manifest["packs"]:
        if a.only and pack["id"] not in a.only:
            continue
        source=a.packs / pack["archive"]
        if not source.is_file():
            print("Missing source archive:",source)
            continue
        with source.open("rb") as f:
            digest=hashlib.file_digest(f,"sha256").hexdigest()
        if digest != pack["sha256"]:
            print("Different archive hash; skipping to avoid incorrect references:",source)
            continue
        try:
            sheet(pack,source,a.out)
        except (ValueError,OSError,KeyError,zipfile.BadZipFile) as exc:
            print("Unable to inspect",source, str(exc))

if __name__=="__main__":
    main()

"""Shared read-only helpers for the offline Java cuboid preview and UV extraction."""
import base64
import io
import json
from pathlib import Path
from PIL import Image

FACES = ("north", "south", "east", "west", "up", "down")

def read_model(path):
    model = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    fmt = model.get("meta", {}).get("model_format", "java_block")
    if fmt != "java_block":
        raise ValueError(f"Unsupported model format {fmt!r}; preview supports java_block only")
    return model

def lookup_texture(model, ref):
    if ref is None or ref is False or ref == -1:
        return None
    textures = model.get("textures", [])
    if isinstance(ref, int) and 0 <= ref < len(textures):
        return ref
    ref = str(ref).lstrip("#")
    for i, t in enumerate(textures):
        if ref in (str(t.get("id", "")), str(t.get("uuid", ""))):
            return i
    if ref.isdigit() and int(ref) < len(textures):
        return int(ref)
    return None

def load_texture(t, root):
    source = t.get("source", "")
    if source.startswith("data:image/") and ";base64," in source:
        with Image.open(io.BytesIO(base64.b64decode(source.split(",", 1)[1]))) as image:
            return image.convert("RGBA")
    for key in ("relative_path", "path", "source"):
        value = t.get(key)
        if not value or value.startswith(("data:", "http:", "https:")):
            continue
        p = Path(value)
        if p.is_absolute():
            continue
        p = (root / p).resolve()
        if not p.is_relative_to(root.resolve()):
            continue
        if p.is_file():
            with Image.open(p) as image:
                return image.convert("RGBA")
    return None

def uv_size(model, texture):
    r = model.get("resolution", {})
    # Per-texture logical sizes are explicit when present, not bitmap width/height.
    return (float(texture.get("uv_width") or r.get("width") or 16),
            float(texture.get("uv_height") or r.get("height") or 16))

def frame_image(image, texture, model):
    if image is None:
        return None
    w, h = image.size
    fh = texture.get("frame_height")
    fw = texture.get("frame_width")
    uw, uh = uv_size(model, texture)
    if not fh and w and uw == uh and h > w and h % w == 0:
        fh = w
    return image.crop((0, 0, int(fw or w), int(fh or h)))

def face_vertices(lo, hi, name):
    x,y,z = lo; X,Y,Z = hi
    # top-left, top-right, bottom-right, bottom-left, viewed from outside.
    return {
        "south": [(x,Y,Z),(X,Y,Z),(X,y,Z),(x,y,Z)],
        "north": [(X,Y,z),(x,Y,z),(x,y,z),(X,y,z)],
        "east": [(X,Y,Z),(X,Y,z),(X,y,z),(X,y,Z)],
        "west": [(x,Y,z),(x,Y,Z),(x,y,Z),(x,y,z)],
        "up": [(x,Y,z),(X,Y,z),(X,Y,Z),(x,Y,Z)],
        "down": [(x,y,Z),(X,y,Z),(X,y,z),(x,y,z)]
    }[name]

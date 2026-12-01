#!/usr/bin/env python3
"""Read-only ZIP inventory for Minecraft Java reference study; no extraction or validation."""
import argparse
import collections
import io
import json
from pathlib import Path
import zipfile
from PIL import Image

def refs(node):
    if isinstance(node, dict):
        for k,v in node.items():
            if k == "model" and isinstance(v,str):
                yield v
            else:
                yield from refs(v)
    elif isinstance(node,list):
        for v in node:
            yield from refs(v)

def category(path, name):
    return ("/"+name+"/") in ("/"+path)

def catalogue(path):
    with zipfile.ZipFile(path) as z:
        names=[n for n in z.namelist() if not n.endswith("/")]
        models=[]; images=[]; fonts=[]; items=[]; animations=[]; errors=[]; meta=[]
        for n in names:
            try:
                if n.endswith(".png"):
                    with Image.open(io.BytesIO(z.read(n))) as im:
                        images.append({"path":n,"size":list(im.size)})
                elif n.endswith("pack.mcmeta"):
                    meta.append({"path":n,"data":json.loads(z.read(n))})
                elif n.endswith(".png.mcmeta"):
                    j=json.loads(z.read(n))
                    if "animation" in j:animations.append({"path":n,"animation":j["animation"]})
                elif n.endswith(".json") and category(n,"models"):
                    j=json.loads(z.read(n)); es=j.get("elements",[])
                    models.append({"path":n,"parent":j.get("parent"),"elements_key":"elements" in j,
                      "elements":len(es),"planar_elements":sum(any(a==b for a,b in zip(e.get("from",[]),e.get("to",[]))) for e in es),
                      "xyz_rotation_elements":sum(any(k in e.get("rotation",{}) for k in ("x","y","z")) for e in es),
                      "textures":j.get("textures",{}),"display_contexts":list(j.get("display",{}))})
                elif n.endswith(".json") and category(n,"items"):
                    j=json.loads(z.read(n));items.append({"path":n,"model_references":sorted(set(refs(j)))})
                elif n.endswith(".json") and category(n,"font"):
                    j=json.loads(z.read(n));fonts.append({"path":n,"provider_types":dict(collections.Counter(p.get("type") for p in j.get("providers",[])))})
            except (ValueError,TypeError,KeyError,OSError,AttributeError) as e:
                errors.append({"path":n,"error":str(e)})
        return {"archive":path.name,"files":len(names),"metadata":meta,
          "namespaces":sorted({n.split("assets/",1)[1].split("/",1)[0] for n in names if "assets/" in n}),
          "summary":{"models":len(models),"models_with_elements_key":sum(m["elements_key"] for m in models),
            "nonempty_models":sum(m["elements"]>0 for m in models),"total_elements":sum(m["elements"] for m in models),
            "pngs":len(images),"texture_sizes":dict(collections.Counter("x".join(map(str,i["size"])) for i in images)),
            "animation_metadata":len(animations),"font_definitions":len(fonts),"item_definitions":len(items)},
          "models":models,"images":images,"fonts":fonts,"items":items,"animations":animations,
          "equipment":[n for n in names if category(n,"equipment") and n.endswith(".json")],
          "sounds":[n for n in names if n.endswith(".ogg") or n.endswith("sounds.json")],
          "gui":[n for n in names if category(n,"gui")],
          "shaders":[n for n in names if category(n,"shaders")],
          "client_mod_assets":[n for n in names if category(n,"optifine") or category(n,"mcpatcher")],
          "license_files":[n for n in names if "license" in n.lower()],
          "parse_limits":errors}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("pack",type=Path);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    result=catalogue(a.pack)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(result["summary"],indent=2))
if __name__=="__main__":main()

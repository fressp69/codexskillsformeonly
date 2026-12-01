#!/usr/bin/env python3
"""Offline illustration of a concrete exported Java pack model; no game or validation."""
import argparse
import base64
import io
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from PIL import Image

def split_id(value):
    ns,sep,path=value.partition(":")
    return (ns,path) if sep else ("minecraft",ns)

def render(pack,model_id,out,size,turntable):
    notes=set()
    with zipfile.ZipFile(pack) as z:
        names=set(z.namelist())
        def member(id,kind,ext):
            ns,path=split_id(id)
            suffix=f"assets/{ns}/{kind}/{path}{ext}"
            if suffix in names:return suffix
            matches=sorted(n for n in names if n.endswith("/"+suffix))
            if len(matches)==1:return matches[0]
            return None
        def resolve(id,chain):
            if id in chain:raise ValueError("Cyclic model parent: "+id)
            name=member(id,"models",".json")
            if not name:
                notes.add("Missing parent/dependency: "+id)
                return {}
            child=json.loads(z.read(name)); parent=child.get("parent")
            inherited=resolve(parent,chain|{id}) if parent else {}
            merged={**inherited,**child}
            merged["textures"]={**inherited.get("textures",{}),**child.get("textures",{})}
            merged["display"]={**inherited.get("display",{}),**child.get("display",{})}
            return merged
        if not member(model_id,"models",".json"):raise ValueError("Concrete model not found: "+model_id)
        m=resolve(model_id,set()); bindings=m.get("textures",{}); textures=[]; index={}
        def texture_id(ref):
            seen=set()
            while isinstance(ref,str) and ref.startswith("#"):
                key=ref[1:]
                if key in seen:return None
                seen.add(key); ref=bindings.get(key)
            if isinstance(ref,dict):
                notes.add("Texture object rendering flags not reproduced")
                ref=ref.get("sprite")
            return ref if isinstance(ref,str) else None
        def tex_index(ref):
            id=texture_id(ref)
            if id in index:return index[id]
            path=member(id,"textures",".png") if id else None
            if not path:
                notes.add("Missing texture: "+str(ref))
                im=Image.new("RGBA",(1,1),(220,45,160,255))
            else:
                with Image.open(io.BytesIO(z.read(path))) as src:im=src.convert("RGBA")
                if path+".mcmeta" in names:
                    meta=json.loads(z.read(path+".mcmeta"));anim=meta.get("animation")
                    if isinstance(anim,dict):
                        w,h=im.size;fw=anim.get("width");fh=anim.get("height")
                        if fw is None and fh is None:fw=fh=min(w,h)
                        elif fw is None:fw=w
                        elif fh is None:fh=h
                        frames=anim.get("frames",[0]);first=frames[0] if frames else 0
                        if isinstance(first,dict):first=first.get("index",0)
                        cols=max(1,w//fw);x=(first%cols)*fw;y=(first//cols)*fh
                        im=im.crop((x,y,x+fw,y+fh))
                        notes.add("Animated textures use one selected frame")
                amin,amax=im.getchannel("A").getextrema()
                if amin<255:notes.add("Transparency approximated as alpha cutout; fractional alpha not composited")
            buf=io.BytesIO();im.save(buf,format="PNG")
            i=len(textures);index[id]=i
            textures.append({"id":str(i),"name":id or "missing","uv_width":16,"uv_height":16,
             "width":im.width,"height":im.height,"frame_width":im.width,"frame_height":im.height,
             "source":"data:image/png;base64,"+base64.b64encode(buf.getvalue()).decode()})
            return i
        elements=[]
        for e in m.get("elements",[]):
            r=e.get("rotation",{}); angles=[r.get("x",0),r.get("y",0),r.get("z",0)]
            if r.get("axis") in ("x","y","z"):
                angles["xyz".index(r["axis"])]=r.get("angle",0)
            if r.get("rescale"):notes.add("Rotation rescale not reproduced")
            faces={}
            for name,f in e.get("faces",{}).items():
                if "uv" not in f:
                    notes.add("Implicit face UV omitted");continue
                if "texture" not in f:continue
                faces[name]={"uv":f["uv"],"texture":tex_index(f["texture"]),"rotation":f.get("rotation",0)}
                if "tintindex" in f:notes.add("Tint index not reproduced")
            elements.append({"type":"cube","from":e["from"],"to":e["to"],
              "origin":r.get("origin",[8,8,8]),"rotation":angles,"faces":faces})
        if not elements:raise ValueError("No explicit local cuboid geometry; generated sprites and special models unsupported")
    project={"meta":{"model_format":"java_block"},"resolution":{"width":16,"height":16},
             "textures":textures,"elements":elements}
    renderer=Path(__file__).resolve().parents[2]/"blockbench-model-architect"/"scripts"/"render-bbmodel.py"
    for note in sorted(notes):print("Preview limitation:",note)
    print("Preview limitation: exact display transforms, client lighting and shader behavior not reproduced")
    with tempfile.TemporaryDirectory() as d:
        temp=Path(d)/"source.bbmodel";temp.write_text(json.dumps(project),encoding="utf-8")
        subprocess.run([sys.executable,str(renderer),str(temp),"--out",str(out),"--size",str(size),
                        "--turntable",str(turntable)],check=True)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("pack",type=Path);p.add_argument("model")
    p.add_argument("--out",type=Path,required=True);p.add_argument("--size",type=int,default=420)
    p.add_argument("--turntable",type=int,default=0);a=p.parse_args()
    render(a.pack,a.model,a.out,a.size,a.turntable)
if __name__=="__main__":main()

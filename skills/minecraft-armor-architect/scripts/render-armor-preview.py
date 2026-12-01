#!/usr/bin/env python3
"""Offline static cuboid or classic armor-layer illustration; not a client emulator."""
import argparse
import base64
import io
import json
import sys
import tempfile
import uuid
import subprocess
from pathlib import Path
from PIL import Image
MODEL = Path(__file__).resolve().parents[2]/"blockbench-model-architect"/"scripts"
sys.path.insert(0,str(MODEL))
from bbmodel_io import load_texture

def embedded(im):
    b=io.BytesIO(); im.save(b,format="PNG")
    return "data:image/png;base64,"+base64.b64encode(b.getvalue()).decode()

def layers_model(paths):
    textures=[]; elements=[]
    def cube(name,lo,hi,whd,uv,index,inflate=0,mirror=False):
        w,h,d=whd; u,v=uv
        # Standard box unwrap, in logical texels. Mirror local U for opposite limb.
        faces={"west":[u,v+d,u+d,v+d+h],
               "south":[u+d,v+d,u+d+w,v+d+h],
               "east":[u+d+w,v+d,u+2*d+w,v+d+h],
               "north":[u+2*d+w,v+d,u+2*d+2*w,v+d+h],
               "up":[u+d,v,u+d+w,v+d],
               "down":[u+d+w,v,u+d+2*w,v+d]}
        if mirror:
            faces["east"],faces["west"]=faces["west"],faces["east"]
            faces={k:[r[2],r[1],r[0],r[3]] for k,r in faces.items()}
        elements.append({"name":name,"type":"cube","uuid":str(uuid.uuid4()),
            "from":[n-inflate for n in lo],"to":[n+inflate for n in hi],
            "origin":[0,0,0],"rotation":[0,0,0],"box_uv":False,
            "faces":{k:{"uv":r,"texture":index} for k,r in faces.items()}})
    for layer,path in paths:
        with Image.open(path) as src: im=src.convert("RGBA")
        if im.width%64 or im.height*2!=im.width:
            raise ValueError("Layer preview expects an integer-scaled classic 64x32 atlas")
        i=len(textures); textures.append({"id":str(i),"name":path.name,"uv_width":64,"uv_height":32,
            "width":im.width,"height":im.height,"frame_width":im.width,"frame_height":im.height,"source":embedded(im)})
        if layer==1:
            cube("Head",[-4,24,-4],[4,32,4],(8,8,8),(0,0),i,1)
            cube("Chest",[-4,12,-2],[4,24,2],(8,12,4),(16,16),i,1)
            for x in (-8,4):cube("Arm",[x,12,-2],[x+4,24,2],(4,12,4),(40,16),i,1,x<0)
        else:
            cube("Waist",[-4,12,-2],[4,24,2],(8,12,4),(16,16),i,.5)
        for x in (-4,0):
            cube("Boot layer" if layer==1 else "Legging layer",[x,0,-2],[x+4,12,2],(4,12,4),(0,16),i,1 if layer==1 else .5,x<0)
    return {"meta":{"model_format":"java_block"},"resolution":{"width":64,"height":32},"textures":textures,"elements":elements}

def static_model(path):
    m=json.loads(path.read_text(encoding="utf-8-sig"))
    fmt=m.get("meta",{}).get("model_format","java_block")
    if fmt not in ("java_block","free","generic"):
        raise ValueError("Only static Java/generic cuboid projects supported")
    def walk(nodes):
        for n in nodes:
            if isinstance(n,dict):
                if any(n.get("rotation",[0,0,0])):
                    raise ValueError("Rotated groups require a rig-aware renderer")
                walk(n.get("children",[]))
    walk(m.get("outliner",[]));walk(m.get("groups",[]))
    if any(e.get("type","cube")!="cube" or e.get("box_uv") for e in m.get("elements",[])):
        raise ValueError("Explicit per-face cuboids required; meshes and box UV unsupported")
    for t in m.get("textures",[]):
        im=load_texture(t,path.parent)
        if im is None:raise ValueError("Texture unavailable: "+str(t.get("name")))
        t["source"]=embedded(im)
    m["meta"]["model_format"]="java_block"
    return m

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("model",type=Path,nargs="?");p.add_argument("--layer1",type=Path);p.add_argument("--layer2",type=Path)
    p.add_argument("--out",type=Path,required=True);p.add_argument("--size",type=int,default=480)
    a=p.parse_args(); layers=[(i,v) for i,v in [(1,a.layer1),(2,a.layer2)] if v]
    if bool(a.model)==bool(layers):p.error("Specify a model OR one/both layer textures")
    m=static_model(a.model.resolve()) if a.model else layers_model(layers)
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/"preview.bbmodel";f.write_text(json.dumps(m),encoding="utf-8")
        subprocess.run([sys.executable,str(MODEL/"render-bbmodel.py"),str(f),"--out",str(a.out),"--size",str(a.size)],check=True)
    print("Static illustration only; standard layer mapping approximate; no rig, glint, trim or client shader rendering.")
if __name__=="__main__":main()

#!/usr/bin/env python3
"""Export actual explicit Java cuboid UV rectangles as a JSON atlas brief, not a validator."""
import argparse
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"blockbench-model-architect"/"scripts"))
from bbmodel_io import read_model, lookup_texture, load_texture, uv_size, frame_image

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("model",type=Path); p.add_argument("--out",type=Path,required=True); a=p.parse_args()
    path=a.model.resolve(); m=read_model(path); textures=m.get("textures",[])
    info=[]
    for i,t in enumerate(textures):
        im=frame_image(load_texture(t,path.parent),t,m)
        uw,uh=uv_size(m,t)
        info.append({"index":i,"name":t.get("name"),"logical_size":[uw,uh],
                     "frame_size":list(im.size) if im else None,"regions":[]})
    unmapped=[]
    for e in m.get("elements",[]):
        if e.get("type","cube")!="cube" or e.get("export") is False:continue
        if "from" not in e or "to" not in e:continue
        x,y,z=[abs(b-a) for a,b in zip(e["from"],e["to"])]
        lengths={"north":[x,y],"south":[x,y],"east":[z,y],"west":[z,y],"up":[x,z],"down":[x,z]}
        for name,f in e.get("faces",{}).items():
            uv=f.get("uv"); i=lookup_texture(m,f.get("texture"))
            if f.get("enabled") is False or f.get("texture") in (None,-1):continue
            if name not in lengths or not isinstance(uv,list) or len(uv)!=4 or i is None:
                unmapped.append({"element":e.get("name"),"face":name});continue
            row=info[i]; uw,uh=row["logical_size"]; rotation=f.get("rotation",0) or 0
            lu,lv=lengths[name]
            if int(rotation)%180==90:lu,lv=lv,lu
            region={"element":e.get("name"),"uuid":e.get("uuid"),"face":name,
                    "uv":uv,"rotation":rotation,"surface_lengths":[lu,lv]}
            if row["frame_size"]:
                fw,fh=row["frame_size"]; x1,y1,x2,y2=uv
                px=[x1*fw/uw,y1*fh/uh,x2*fw/uw,y2*fh/uh]
                region["pixel_rect"]=px
                region["pixels_per_unit"]=[abs(px[2]-px[0])/lu if lu else None,
                                           abs(px[3]-px[1])/lv if lv else None]
            row["regions"].append(region)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps({"model":path.name,"origin":"top-left","textures":info,
                                 "unmapped_faces":unmapped},indent=2),encoding="utf-8")
    print("UV atlas brief:",a.out)
if __name__=="__main__":main()

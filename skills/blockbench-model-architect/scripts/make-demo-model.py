#!/usr/bin/env python3
"""Author an editable, embedded-texture Java cuboid energy-cell demo."""
import argparse
import base64
import io
import json
import uuid
from pathlib import Path
from PIL import Image, ImageDraw

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("out",type=Path); a=p.parse_args()
    atlas=Image.new("RGBA",(32,32),(0,0,0,0)); d=ImageDraw.Draw(atlas)
    swatches=[(0,0,"#323b49","#526379"),(16,0,"#166b75","#64d9d6"),
              (0,16,"#6d5236","#d2a15d"),(16,16,"#252b37","#475262")]
    for x,y,b,h in swatches:
        d.rectangle((x,y,x+15,y+15),fill=b)
        d.line((x,y,x+15,y),fill=h,width=2)
        d.line((x,y,x,y+15),fill=h)
        d.line((x+2,y+13,x+13,y+13),fill="#1e2731")
        for i in range(3,14,4):d.point((x+i,y+5),fill=h)
    stream=io.BytesIO(); atlas.save(stream,format="PNG")
    source="data:image/png;base64,"+base64.b64encode(stream.getvalue()).decode()
    elements=[]
    def cube(name,lo,hi,tile):
        x,y=tile; uid=str(uuid.uuid4())
        sizes={"north":(hi[0]-lo[0],hi[1]-lo[1]),"south":(hi[0]-lo[0],hi[1]-lo[1]),
               "east":(hi[2]-lo[2],hi[1]-lo[1]),"west":(hi[2]-lo[2],hi[1]-lo[1]),
               "up":(hi[0]-lo[0],hi[2]-lo[2]),"down":(hi[0]-lo[0],hi[2]-lo[2])}
        faces={f:{"uv":[x,y,x+w,y+h],"texture":0} for f,(w,h) in sizes.items()}
        elements.append({"name":name,"type":"cube","uuid":uid,"from":lo,"to":hi,
                         "origin":[8,8,8],"rotation":[0,0,0],"box_uv":False,"faces":faces})
    cube("Energy core",[4,3,4],[12,13,12],(16,0))
    cube("Lower chassis",[3,2,3],[13,5,13],(0,0))
    cube("Upper chassis",[3,11,3],[13,14,13],(0,0))
    for x in (3,11):
        for z in (3,11):
            cube("Corner rail",[x,5,z],[x+2,11,z+2],(16,16))
    cube("Top contact",[6,14,6],[10,15,10],(0,16))
    model={"meta":{"format_version":"4.10","model_format":"java_block","box_uv":False},
           "name":"energy_cell_demo","resolution":{"width":32,"height":32},
           "elements":elements,"outliner":[e["uuid"] for e in elements],
           "textures":[{"name":"energy_cell.png","id":"0","uuid":str(uuid.uuid4()),
                        "width":32,"height":32,"uv_width":32,"uv_height":32,
                        "mode":"bitmap","source":source}]}
    a.out.parent.mkdir(parents=True,exist_ok=True)
    with a.out.open("x",encoding="utf-8") as f:json.dump(model,f,indent=2)
    print("Editable demo project:",a.out)
if __name__=="__main__":main()

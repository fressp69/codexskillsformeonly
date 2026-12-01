#!/usr/bin/env python3
"""Offline textured orthographic preview for a subset of Java Blockbench cuboids."""
import argparse
import math
from pathlib import Path
from PIL import Image, ImageDraw
from bbmodel_io import read_model, lookup_texture, load_texture, uv_size, frame_image, face_vertices

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(a):
    l=math.sqrt(dot(a,a))
    return tuple(x/l for x in a) if l else (0,0,0)

def rotate(p, origin, angles):
    x,y,z=sub(p,origin)
    # Fixed XYZ Euler order, sufficient for single-axis Java element rotations.
    a,b,c=map(math.radians, angles)
    y,z=y*math.cos(a)-z*math.sin(a),y*math.sin(a)+z*math.cos(a)
    x,z=x*math.cos(b)+z*math.sin(b),-x*math.sin(b)+z*math.cos(b)
    x,y=x*math.cos(c)-y*math.sin(c),x*math.sin(c)+y*math.cos(c)
    return (x+origin[0],y+origin[1],z+origin[2])

def scene(path):
    model=read_model(path)
    textures=model.get("textures",[])
    images=[load_texture(t,path.parent) for t in textures]
    frames=[frame_image(im,t,model) for im,t in zip(images,textures)]
    quads=[]; notes=set()
    for e in model.get("elements",[]):
        if e.get("export") is False or e.get("visibility") is False:
            continue
        if e.get("type","cube")!="cube" or "from" not in e or "to" not in e:
            notes.add("Non-cuboid element skipped"); continue
        if e.get("box_uv"):
            notes.add("Box-UV element: explicit faces only")
        if e.get("rescale"):
            notes.add("Element rescale not reproduced")
        if e.get("inflate"):
            notes.add("Inflate not reproduced")
        lo,hi=e["from"],e["to"]
        angles=e.get("rotation",[0,0,0])
        if not isinstance(angles,list) or len(angles)!=3:
            notes.add("Unsupported element rotation skipped"); continue
        if sum(abs(a)>1e-7 for a in angles)>1:
            notes.add("Multi-axis rotation approximated")
        origin=e.get("origin",[8,8,8])
        for name,face in e.get("faces",{}).items():
            if name not in ("north","south","east","west","up","down"):
                continue
            if face.get("enabled") is False or face.get("texture") is None or face.get("texture")==-1:
                continue
            uv=face.get("uv")
            if not isinstance(uv,list) or len(uv)!=4:
                notes.add("Face without explicit rectangle skipped"); continue
            i=lookup_texture(model,face.get("texture"))
            im=frames[i] if i is not None else None
            if im is None:
                notes.add("Missing texture shown in diagnostic magenta")
                im=Image.new("RGBA",(1,1),(220,45,160,255)); uw,uh=16,16
            else:
                uw,uh=uv_size(model,textures[i])
            u1,v1,u2,v2=uv
            coords=[(u1,v1),(u2,v1),(u2,v2),(u1,v2)]
            r=face.get("rotation",0) or 0
            if r%90: notes.add("Non-quarter-turn UV rotation approximated")
            k=(int(r)//90)%4
            coords=coords[-k:]+coords[:-k] if k else coords
            coords=[(u*im.width/uw,v*im.height/uh) for u,v in coords]
            verts=[rotate(p,origin,angles) for p in face_vertices(lo,hi,name)]
            n=unit(cross(sub(verts[3],verts[0]),sub(verts[1],verts[0])))
            if dot(n,n)<1e-12: continue
            quads.append((verts,coords,im,n))
    def walk(nodes):
        for node in nodes:
            if isinstance(node,dict):
                if any(abs(x)>1e-7 for x in node.get("rotation",[0,0,0])):
                    notes.add("Group rotation not reproduced")
                walk(node.get("children",[]))
    walk(model.get("outliner",[]))
    for g in model.get("groups",[]):
        if any(abs(x)>1e-7 for x in g.get("rotation",[0,0,0])):
            notes.add("Group rotation not reproduced")
    if not quads: raise ValueError("No supported textured cuboid faces")
    return quads,images,notes

def render(quads, camera, size):
    camera=unit(camera)
    up=(0,0,-1) if abs(camera[1])>.999 else (0,1,0)
    right=unit(cross(up,camera)); up=unit(cross(camera,right))
    pts=[p for verts,_,_,_ in quads for p in verts]
    def project(p): return dot(p,right),-dot(p,up),dot(p,camera)
    allp=[project(p) for p in pts]
    x0=min(p[0] for p in allp); x1=max(p[0] for p in allp)
    y0=min(p[1] for p in allp); y1=max(p[1] for p in allp)
    scale=(size-32)/max(x1-x0,y1-y0,1e-9)
    def pixel(p):
        x,y,z=project(p)
        return ((x-(x0+x1)/2)*scale+size/2,(y-(y0+y1)/2)*scale+size/2,z)
    out=Image.new("RGBA",(size,size),(27,32,42,255)); dst=out.load()
    depth=[-float("inf")]*(size*size)
    light=unit((.6,1,.7))
    for verts,uv,texture,n in quads:
        if dot(n,camera)<=1e-8: continue
        a,b,_,d=map(pixel,verts)
        bx,by,bz=sub(b,a); dx,dy,dz=sub(d,a)
        det=bx*dy-by*dx
        if abs(det)<1e-8: continue
        corners=[pixel(p) for p in verts]
        minx=max(0,math.floor(min(v[0] for v in corners)))
        maxx=min(size-1,math.ceil(max(v[0] for v in corners)))
        miny=max(0,math.floor(min(v[1] for v in corners)))
        maxy=min(size-1,math.ceil(max(v[1] for v in corners)))
        tex=texture.load(); shade=.65+.35*max(0,dot(n,light))
        u0,v0=uv[0]; du1=uv[1][0]-u0; dv1=uv[1][1]-v0
        du2=uv[3][0]-u0; dv2=uv[3][1]-v0
        for y in range(miny,maxy+1):
            for x in range(minx,maxx+1):
                px,py=x+.5-a[0],y+.5-a[1]
                s=(px*dy-py*dx)/det; t=(bx*py-by*px)/det
                if not (0<=s<=1 and 0<=t<=1): continue
                z=a[2]+s*bz+t*dz; index=y*size+x
                if z<=depth[index]: continue
                u=int(math.floor(u0+s*du1+t*du2))
                v=int(math.floor(v0+s*dv1+t*dv2))
                u=max(0,min(texture.width-1,u)); v=max(0,min(texture.height-1,v))
                r,g,b,a0=tex[u,v]
                if a0<128: continue
                dst[x,y]=(int(r*shade),int(g*shade),int(b*shade),255); depth[index]=z
    return out

def atlas(images,path):
    images=[im for im in images if im is not None]
    if not images:return
    thumbs=[]
    for im in images:
        factor=min(8,256/max(im.size))
        thumbs.append(im.resize(tuple(max(1,round(v*factor)) for v in im.size),Image.Resampling.NEAREST))
    w=max(t.width for t in thumbs)+24
    out=Image.new("RGBA",(w,sum(t.height+26 for t in thumbs)+12),(38,44,54,255))
    d=ImageDraw.Draw(out); y=12
    for i,t in enumerate(thumbs):
        d.text((12,y),f"Texture {i}",fill="white")
        out.alpha_composite(t,(12,y+14)); y+=t.height+26
    out.save(path)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("model",type=Path); p.add_argument("--out",type=Path,required=True)
    p.add_argument("--size",type=int,default=480); p.add_argument("--turntable",type=int,default=0)
    a=p.parse_args()
    if not 64<=a.size<=1024 or not 0<=a.turntable<=72:p.error("size 64..1024, turntable 0..72")
    quads,images,notes=scene(a.model.resolve()); a.out.mkdir(parents=True,exist_ok=True)
    for name,view in {"front":(0,0,1),"side":(1,0,0),"top":(0,1,0),"iso":(1,.75,1)}.items():
        render(quads,view,a.size).save(a.out/(name+".png"))
    atlas(images,a.out/"atlas.png")
    if a.turntable:
        frames=[render(quads,(math.sin(2*math.pi*i/a.turntable),.65,math.cos(2*math.pi*i/a.turntable)),a.size)
                for i in range(a.turntable)]
        frames[0].save(a.out/"turntable.gif",save_all=True,append_images=frames[1:],duration=90,loop=0)
    for note in sorted(notes):print("Preview limitation:",note)
    print("Offline illustrative previews:",a.out)
if __name__=="__main__":main()

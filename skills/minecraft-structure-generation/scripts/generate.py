#!/usr/bin/env python3
"""Generate a sparse sitepack from explicit local voxel coordinates and states."""
import argparse, json, pathlib, collections, gzip, zipfile, re
from sitepack import write, read, encode_group, group, counts, get, ls

def generate(spec, dest):
 name=spec['name']; assert re.fullmatch(r'[a-z0-9_]+',name)
 w,h,l=spec['size']; assert all(isinstance(v,int) and v>0 for v in (w,h,l)); assert h<=384
 air=spec.get('airMode','keep');assert air in ('keep','clear','column')
 base=spec.get('absoluteBaseY'); assert base is None or -64<=base<=320-h
 void={'Name':(8,'minecraft:structure_void')}; sections={};seen=set()
 for x,y,z,state in spec['blocks']:
  assert 0<=x<w and 0<=y<h and 0<=z<l and (x,y,z) not in seen;seen.add((x,y,z))
  if isinstance(state,str):state={'Name':state}
  assert re.fullmatch(r'minecraft:[a-z0-9_]+',state['Name'])
  tag={'Name':(8,state['Name'])}
  if 'Properties' in state:tag['Properties']=(10,{k:(8,str(v)) for k,v in state['Properties'].items()})
  key=(x//16,z//16,y//16);sections.setdefault(key,{})[((y%16)*16+z%16)*16+x%16]=tag
 chunks=collections.defaultdict(list)
 for (cx,cz,sy),cells in sorted(sections.items()):
  palette=[void];lookup={write(void):0};indices=[0]*4096
  for i,tag in cells.items():
   k=write(tag)
   if k not in lookup:lookup[k]=len(palette);palette.append(tag)
   indices[i]=lookup[k]
  import struct
  sec={'y':(3,sy),'palette':(9,(10,palette))}
  if len(palette)>1:sec['idx']=(7,bytes(indices) if len(palette)<=256 else struct.pack('>4096H',*indices))
  chunks[cx,cz].append(sec)
 assert chunks
 # Explicit void in every absent section prevents unintentional carving.
 sycount=(h+15)//16
 groups=collections.defaultdict(list)
 for (cx,cz),secs in sorted(chunks.items()):
  existing={get(s,'y') for s in secs}
  secs+= [{'y':(3,i),'palette':(9,(10,[void]))} for i in range(sycount) if i not in existing]
  ch={'sections':(9,(10,sorted(secs,key=lambda s:get(s,'y')))),'block_entities':(9,(10,[]))}
  groups[cx//8,cz//8].append((cx,cz,ch))
 assert not spec.get('block_entities'), 'typed block entity authoring requires manual implementation'
 meta={'DataVersion':(3,spec.get('DataVersion',4671)),'name':(8,name),'sizeChunksX':(3,(w+15)//16),'sizeChunksZ':(3,(l+15)//16),'height':(3,h),'sectionsY':(3,sycount),'airMode':(8,air),'sparse':(1,1),'hasVoid':(1,1),'bundled':(1,1),'group':(3,8),'originChunkX':(3,0),'originChunkZ':(3,0),'chunks':(11,[(x<<16)|z for x,z in sorted(chunks)])}
 if base is not None:meta['absoluteBaseY']=(3,base)
 root=dest/name;root.mkdir(parents=True,exist_ok=False);(root/'site.nbt').write_bytes(gzip.compress(write(meta)))
 assert read((root/'site.nbt').read_bytes())==meta
 for (gx,gz),rows in groups.items():
  b=encode_group(rows);assert list(group(b))==rows;(root/f'g_{gx}_{gz}.bin').write_bytes(b)
 with zipfile.ZipFile(dest/(name+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted(root.iterdir()):z.write(p, f'{name}/{p.name}')
 print(f'{root}: {len(seen)} explicit voxels, {len(chunks)} chunks, {len(groups)} groups; round-trip passed')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('spec',type=pathlib.Path);p.add_argument('destination',type=pathlib.Path);a=p.parse_args();generate(json.loads(a.spec.read_text()),a.destination)

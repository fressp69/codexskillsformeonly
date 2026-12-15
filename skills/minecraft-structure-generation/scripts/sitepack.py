#!/usr/bin/env python3
import struct as s, gzip, lzma, io, zipfile, pathlib, collections, json, sys, math
# Typed NBT: (tag id, value); lists carry element tag.
def read(b):
 f=io.BytesIO(gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b)
 def num(fmt): return s.unpack('>'+fmt,f.read(s.calcsize('>'+fmt)))[0]
 def st(): return f.read(num('H')).decode('utf-8','surrogateescape')
 def val(t):
  if t in (1,2,3,4,5,6): return num(' bh iqfd'.replace(' ','')[t-1])
  if t==7:return f.read(num('i'))
  if t==8:return st()
  if t==9:
   k=num('B');return k,[val(k) for _ in range(num('i'))]
  if t==10:
   d={}
   while (k:=num('B')):
    n=st();d[n]=(k,val(k))
   return d
  if t in (11,12):
   n=num('i');return list(s.unpack('>'+str(n)+('i' if t==11 else 'q'),f.read(n*(4 if t==11 else 8))))
  raise ValueError(t)
 assert num('B')==10;st();d=val(10);assert not f.read();return d

def write(d):
 def st(x):
  b=x.encode('utf-8','surrogateescape');return s.pack('>H',len(b))+b
 def v(t,x):
  if t in (1,2,3,4,5,6):return s.pack('>'+'bhiqfd'[t-1],x)
  if t==7:return s.pack('>i',len(x))+x
  if t==8:return st(x)
  if t==9:return s.pack('>Bi',x[0],len(x[1]))+b''.join(v(x[0],a) for a in x[1])
  if t==10:return b''.join(bytes([k])+st(n)+v(k,a) for n,(k,a) in x.items())+b'\0'
  if t in (11,12):return s.pack('>i',len(x))+s.pack('>'+str(len(x))+('i' if t==11 else 'q'),*x)
  raise ValueError(t)
 return b'\x0a\0\0'+v(10,d)
def get(d,k,default=None):return d.get(k,(0,default))[1]
def ls(d,k):return get(d,k,(10,[]))[1]
def group(b):
 n=s.unpack_from('>i',b)[0]; assert 0<=n<=100000
 rows=list(s.iter_unpack('>hhii',b[4:4+12*n]));end=max((o+l for x,z,o,l in rows),default=0)
 dec=lzma.LZMADecompressor(format=lzma.FORMAT_ALONE);raw=dec.decompress(b[4+12*n:],max_length=end);assert len(raw)==end
 for x,z,o,l in rows:
  assert o>=0 and l>0 and o+l<=end
  yield x,z,read(raw[o:o+l])
def encode_group(rows):
 raw=bytearray();idx=bytearray()
 for x,z,d in rows:
  b=write(d);idx+=s.pack('>hhii',x,z,len(raw),len(b));raw+=b
 return s.pack('>i',len(rows))+idx+lzma.compress(raw,format=lzma.FORMAT_ALONE)
def counts(sec):
 p=ls(sec,'palette'); assert p
 idx=get(sec,'idx');data=get(sec,'data');n=len(p)
 if n==1:c={0:4096}
 elif idx is not None:
  assert len(idx) in (4096,8192);c=collections.Counter(idx if len(idx)==4096 else memoryview(idx).cast('H')); c= c if len(idx)==4096 else {((i&255)<<8)|(i>>8):k for i,k in c.items()}
 elif data is not None:
  bits=max(4,(n-1).bit_length());per=64//bits;c=collections.Counter((data[i//per]>>(i%per*bits))&((1<<bits)-1) for i in range(4096))
 else: c={0:4096}
 assert max(c)<n
 out=collections.Counter()
 for i,k in c.items():out[get(p[i],'Name')]+=k
 return out
def audit(jar, sample=1):
 out=[]
 with zipfile.ZipFile(jar) as z:
  names=z.namelist()
  for n in names:
   if n.endswith('/site.nbt'):
    d=read(z.read(n));prefix=n.rsplit('/',1)[0]+'/'; files=[f for f in names if f.startswith(prefix) and not f.endswith('/')];c=collections.Counter();be=collections.Counter();sections=chunks=0;errors=[];seen=set()
    for f in [f for f in files if f.rsplit('/',1)[1].startswith('g_')][:sample or None]:
     if not f.rsplit('/',1)[1].startswith('g_'):continue
     try:
      for x,zz,ch in group(z.read(f)):
       assert (x,zz) not in seen;seen.add((x,zz));chunks+=1
       for sec in ls(ch,'sections'):c.update(counts(sec));sections+=1
       for e in ls(ch,'block_entities'):be[get(e,'id','unknown')]+=1
     except Exception as e:errors.append(f+': '+repr(e))
    meta={k:v for k,(t,v) in d.items() if t in (1,2,3,4,8)}
    out.append(dict(path=prefix,meta=meta,declared_chunks=len(get(d,'chunks',[])),decoded_chunks=chunks,group_files=sum(f.rsplit('/',1)[1].startswith('g_') for f in files),sample_limit=sample,sections=sections,materials=c,block_entities=be,auxiliary=[f[len(prefix):] for f in files if not f.rsplit('/',1)[1].startswith('g_')],errors=errors))
   elif '/templates/' in n and n.endswith('.nbt'):
    d=read(z.read(n));p=ls(d,'palette');c=collections.Counter();be=0
    for (i,) in s.iter_unpack('>H',get(d,'blocks')):c[get(p[i],'Name')]+=1
    be=len(ls(d,'block_entities'))
    out.append(dict(path=n,size=[get(d,k) for k in ('W','H','L')],category=get(d,'size'),ground=get(d,'ground'),loot=len(ls(d,'loot')),materials=c,block_entities=be,DataVersion=get(d,'DataVersion')))
 return out
if __name__=='__main__':
 if sys.argv[1]=='audit':print(json.dumps({pathlib.Path(p).name:audit(p) for p in sys.argv[2:]},indent=2))

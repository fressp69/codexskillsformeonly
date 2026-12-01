#!/usr/bin/env python3
"""Read CATS v1 into a local inspection ZIP; no mod execution or path extraction."""
import argparse
import gzip
import io
import struct
import zipfile
from pathlib import Path

MAX_ARCHIVE=256*1024*1024
MAX_MEMBER=64*1024*1024
MAX_TOTAL=1024*1024*1024
MAX_ENTRIES=200000

def decode(raw):
    if len(raw)>MAX_ARCHIVE or raw[:5]!=b"CATS\x01":
        raise ValueError("Expected bounded CATS v1 archive")
    cursor=5; entries=[]; names=set()
    def take(n):
        nonlocal cursor
        if cursor+n>len(raw):raise ValueError("Truncated header")
        result=raw[cursor:cursor+n];cursor+=n
        return result
    def directory(prefix="",depth=0):
        if depth>64:raise ValueError("Directory nesting limit")
        count=struct.unpack(">H",take(2))[0]
        for _ in range(count):
            kind,length=take(2); name=take(length).decode("ascii")
            if not name or name in (".","..") or any(not 33<=ord(c)<=126 or c in "/\\" for c in name):
                raise ValueError("Invalid entry name")
            path=prefix+name
            if kind==1:directory(path+"/",depth+1)
            elif kind==0:
                if path in names or len(entries)>=MAX_ENTRIES:raise ValueError("Duplicate or too many entries")
                names.add(path);offset,size,compression=struct.unpack(">IIB",take(9))
                entries.append((path,offset,size,compression))
            else:raise ValueError("Unknown entry type")
    directory()
    start=cursor; total=0
    for path,offset,size,compression in entries:
        if start+offset+size>len(raw) or size>MAX_MEMBER:raise ValueError("Invalid member range")
        data=raw[start+offset:start+offset+size]
        if compression==0xfe:
            with gzip.GzipFile(fileobj=io.BytesIO(data)) as g:data=g.read(MAX_MEMBER+1)
        elif compression!=0xff:raise ValueError("Unknown compression")
        total+=len(data)
        if len(data)>MAX_MEMBER or total>MAX_TOTAL:raise ValueError("Decoded size limit")
        yield path,data

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    if a.source.resolve()==a.out.resolve() or a.out.exists():p.error("Choose a new output file")
    if a.source.stat().st_size>MAX_ARCHIVE:p.error("Source too large")
    if zipfile.is_zipfile(a.source):
        with zipfile.ZipFile(a.source) as z:
            entry=z.getinfo("pack.cats")
            if entry.file_size>MAX_ARCHIVE:raise ValueError("CATS entry too large")
            raw=z.read(entry)
    else:raw=a.source.read_bytes()
    a.out.parent.mkdir(parents=True,exist_ok=True)
    count=0
    try:
        with zipfile.ZipFile(a.out,"x",compression=zipfile.ZIP_DEFLATED) as z:
            for path,data in decode(raw):z.writestr(path,data);count+=1
    except Exception:
        a.out.unlink(missing_ok=True);raise
    print(f"Decoded {count} entries to local study ZIP: {a.out}")
if __name__=="__main__":main()

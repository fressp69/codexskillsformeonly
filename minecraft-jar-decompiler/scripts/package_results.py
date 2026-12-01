#!/usr/bin/env python3
import argparse,zipfile
from pathlib import Path
p=argparse.ArgumentParser(description='Package an analysis directory as ZIP; does not publish.'); p.add_argument('source',type=Path); p.add_argument('zipfile',type=Path); a=p.parse_args()
src=a.source.resolve(); dest=a.zipfile.resolve()
if not src.is_dir(): raise SystemExit('source must be a directory')
dest.parent.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
    for f in src.rglob('*'):
        if f.is_file() and f.resolve()!=dest: z.write(f,f.relative_to(src))
print(f'Packaged {src} into {dest}')

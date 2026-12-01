#!/usr/bin/env python3
"""Copy a completed result into the reference repository layout. No commit or push."""
import argparse,json,shutil
from pathlib import Path
from common import manifest_info
p=argparse.ArgumentParser(description='Stage completed results in a local reference repo; never commits or pushes.')
p.add_argument('jar',type=Path); p.add_argument('results',type=Path); p.add_argument('repository',type=Path); a=p.parse_args()
m=manifest_info(a.jar); slug=''.join(c.lower() if c.isalnum() else '-' for c in (m['name'] or a.jar.stem)).strip('-') or 'unknown-plugin'
version=''.join(c.lower() if c.isalnum() or c in '._-' else '-' for c in (m['version'] or 'unknown'))
base=a.repository.resolve(); tag=m['sha256'][:12]
payloads=[]
for item in sorted(a.results.iterdir()):
    if item.name.lower().startswith('decompiled'): category='decompiled-source'
    elif item.name.lower().startswith(('resource','extracted')): category='extracted-resources'
    elif 'index' in item.name.lower(): category='class-indexes'
    elif 'metadata' in item.name.lower(): category='source-metadata'
    else: category='technical-analysis'
    payloads.append((item,base/category/slug/version/tag/item.name))
targets=[base/'original-jars'/slug/version/f'{tag}-{a.jar.name}']+[target for _,target in payloads]
collision=next((t for t in targets if t.exists()),None)
if collision: raise SystemExit(f'Refusing to overwrite existing destination: {collision}')
try:
    for target in targets: target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(a.jar,targets[0])
    for item,target in payloads:
        if item.is_dir(): shutil.copytree(item,target)
        elif item.is_file(): shutil.copy2(item,target)
except Exception:
    for target in reversed(targets):
        if target.is_dir(): shutil.rmtree(target,ignore_errors=True)
        elif target.exists(): target.unlink()
    raise
print(json.dumps({'staged_paths':[str(t) for t in targets],'sha256':m['sha256'],'next_step':'Review staged files, then use the authenticated GitHub workflow only after explicit authorization. No commit or upload was performed.'},indent=2))

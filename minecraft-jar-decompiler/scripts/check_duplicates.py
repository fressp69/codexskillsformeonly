#!/usr/bin/env python3
import argparse,json
from pathlib import Path
from common import sha256
p=argparse.ArgumentParser(description='Find an exact JAR hash in local metadata records.'); p.add_argument('jar',type=Path); p.add_argument('reference_root',type=Path); a=p.parse_args()
h=sha256(a.jar); matches=[]
for f in a.reference_root.rglob('metadata.json'):
    try:
        d=json.loads(f.read_text(encoding='utf-8'))
        if d.get('sha256')==h: matches.append(str(f))
    except (OSError,json.JSONDecodeError): continue
print(json.dumps({'sha256':h,'matches':matches,'duplicate':bool(matches)},indent=2))

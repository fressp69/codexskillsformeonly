#!/usr/bin/env python3
import argparse,json,re
from pathlib import Path
from common import write_json
p=argparse.ArgumentParser(description='Index decompiled .java sources without loading classes.'); p.add_argument('source',type=Path); p.add_argument('--output',type=Path,default=Path('class-index.json')); a=p.parse_args()
classes=[]
for f in a.source.rglob('*.java'):
    try: s=f.read_text(encoding='utf-8',errors='replace')
    except OSError: continue
    pkg=(re.search(r'(?m)^\s*package\s+([\w.]+)\s*;',s) or [None,''])[1]
    imports=re.findall(r'(?m)^\s*import\s+(?:static\s+)?([\w.*]+)\s*;',s)
    types=re.findall(r'(?m)\b(class|interface|enum|record)\s+(\w+)',s)
    methods=re.findall(r'(?m)^\s*(?:public|protected|private|static|final|abstract|synchronized|native|default|\s)+[\w<>?,.\[\] ]+\s+(\w+)\s*\(([^;{}]*)\)\s*(?:throws\s+[\w., ]+)?\s*\{',s)
    events=sorted(set(re.findall(r'@(?:EventHandler|SubscribeEvent)',s)))
    classes.append({'path':str(f),'package':pkg,'types':[{'kind':x,'name':n} for x,n in types],'imports':imports,'methods':[{'name':n,'parameters':q.strip()} for n,q in methods],'event_annotations':events,'commands':re.findall(r'(?m)@(?:Command|Subcommand)\s*\([^\n]*',s)})
write_json(a.output,{'source_root':str(a.source.resolve()),'java_files':len(classes),'classes':classes})
print(f'Indexed {len(classes)} Java files into {a.output}')

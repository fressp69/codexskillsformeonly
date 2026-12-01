#!/usr/bin/env python3
import argparse,json
from pathlib import Path
from common import manifest_info
p=argparse.ArgumentParser(description='Inspect safe metadata and entries in a JAR; never loads classes.')
p.add_argument('jar',type=Path); p.add_argument('--output',type=Path)
a=p.parse_args(); data=manifest_info(a.jar)
text=json.dumps(data,indent=2,ensure_ascii=False)
if a.output: a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(text+'\n',encoding='utf-8')
print(text)

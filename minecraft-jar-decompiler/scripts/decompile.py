#!/usr/bin/env python3
import argparse,os,shutil
from pathlib import Path
from common import run
p=argparse.ArgumentParser(description='Decompile JAR with a trusted local engine; never execute target classes.')
p.add_argument('jar',type=Path); p.add_argument('destination',type=Path); p.add_argument('--engine',choices=['auto','vineflower','cfr','javap'],default='auto'); p.add_argument('--timeout',type=int,default=900); a=p.parse_args()
jar=a.jar.resolve(); out=a.destination.resolve(); out.mkdir(parents=True,exist_ok=True)
vf=os.environ.get('VINEFLOWER_JAR'); cfr=os.environ.get('CFR_JAR')
engine=a.engine
if engine=='auto': engine='vineflower' if vf and shutil.which('java') else ('cfr' if cfr and shutil.which('java') else ('javap' if shutil.which('javap') else ''))
if engine=='vineflower' and vf and shutil.which('java'): cmd=['java','-jar',vf,str(jar),str(out)]
elif engine=='cfr' and cfr and shutil.which('java'): cmd=['java','-jar',cfr,str(jar),'--outputdir',str(out)]
elif engine=='javap' and shutil.which('javap'):
    listing=run(['jar','tf',str(jar)],a.timeout)
    if listing.returncode: raise SystemExit('Could not list class entries; install JDK jar tool or select a decompiler.')
    classes=[s[:-6].replace('/','.') for s in listing.stdout.splitlines() if s.endswith('.class') and not s.startswith('META-INF/versions/')]
    logs=[]
    for cl in classes:
        r=run(['javap','-classpath',str(jar),'-p','-c','-s',cl],min(a.timeout,120)); logs.append(r.stdout)
    (out/'javap-bytecode.txt').write_text('\n\n'.join(logs),encoding='utf-8')
    print(f'Bytecode inspection saved for {len(classes)} classes. This is not Java decompilation.')
    raise SystemExit(0)
else: raise SystemExit('No compatible requested decompiler found. Set VINEFLOWER_JAR or CFR_JAR to a trusted local JAR, or use --engine javap with a JDK.')
r=run(cmd,a.timeout); (out/'decompiler.log').write_text(r.stdout,encoding='utf-8')
if r.returncode: raise SystemExit(f'Decompiler exited {r.returncode}; see {out / "decompiler.log"}')
print(f'{engine} completed. Review output files and decompiler.log; verify source quality before relying on it.')

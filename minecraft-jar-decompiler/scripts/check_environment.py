#!/usr/bin/env python3
import json, shutil, subprocess
tools={}
for name in ('java','javap','vineflower','cfr','cfr-decompiler'):
    tools[name]=shutil.which(name)
for env in ('VINEFLOWER_JAR','CFR_JAR'):
    tools[env]=__import__('os').environ.get(env)
for name in ('java','javap'):
    p=tools[name]
    if p:
        try:
            r=subprocess.run([p,'-version'],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=10)
            tools[name+'_version']=r.stdout.strip().splitlines()[:2]
        except Exception as e: tools[name+'_version_error']=str(e)
print(json.dumps({'tools':tools,'ready_for_decompilation':bool(tools['java'] and (tools['VINEFLOWER_JAR'] or tools['CFR_JAR'] or tools['vineflower'] or tools['cfr'] or tools['cfr-decompiler'])),'note':'Target JARs are never executed. Supply trusted, locally obtained decompiler JARs via VINEFLOWER_JAR or CFR_JAR.'},indent=2))

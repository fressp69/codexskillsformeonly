"""Shared safe helpers for minecraft-jar-decompiler."""
from __future__ import annotations
import hashlib, json, os, re, shutil, subprocess, zipfile
from pathlib import Path, PurePosixPath

MAX_FILES = 100_000
MAX_UNPACKED = 2 * 1024**3
MAX_RATIO = 1000

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''): h.update(block)
    return h.hexdigest()

def safe_members(z: zipfile.ZipFile):
    infos = z.infolist()
    if len(infos) > MAX_FILES: raise ValueError(f'too many archive entries: {len(infos)}')
    total = 0
    for i in infos:
        p = PurePosixPath(i.filename.replace('\\', '/'))
        mode = (i.external_attr >> 16) & 0o170000
        if p.is_absolute() or '..' in p.parts or (p.parts and ':' in p.parts[0]):
            raise ValueError(f'unsafe archive path: {i.filename!r}')
        if mode == 0o120000: raise ValueError(f'symbolic link rejected: {i.filename!r}')
        total += i.file_size
        if total > MAX_UNPACKED: raise ValueError('archive exceeds 2 GiB expanded-size limit')
        if i.file_size and i.compress_size == 0: raise ValueError(f'invalid compressed size: {i.filename!r}')
        if i.compress_size and i.file_size / i.compress_size > MAX_RATIO:
            raise ValueError(f'suspicious compression ratio: {i.filename!r}')
    return infos

def extract_safe(jar: Path, dest: Path):
    dest = dest.resolve(); dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(jar) as z:
        infos = safe_members(z)
        for i in infos:
            target = (dest / PurePosixPath(i.filename.replace('\\', '/'))).resolve()
            if dest != target and dest not in target.parents: raise ValueError(f'path escapes output: {i.filename}')
            if i.is_dir(): target.mkdir(parents=True, exist_ok=True); continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with z.open(i) as src, target.open('wb') as out: shutil.copyfileobj(src, out, 1024 * 1024)
    return len(infos)

def run(cmd, timeout=600):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, check=False)

def write_json(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

def manifest_info(jar: Path):
    result = {'filename': jar.name, 'sha256': sha256(jar), 'size_bytes': jar.stat().st_size,
              'name': None, 'version': None, 'main_class': None, 'plugin_kind': None,
              'target_minecraft': None, 'dependencies': [], 'entries': []}
    with zipfile.ZipFile(jar) as z:
        safe_members(z)
        names = z.namelist(); result['entries'] = names[:200]
        def read(name):
            try: return z.read(name).decode('utf-8', 'replace')
            except KeyError: return ''
        plugin = read('plugin.yml') or read('paper-plugin.yml')
        if plugin:
            result['plugin_kind'] = 'bukkit/paper'
            for key, field in [('name','name'),('version','version'),('main','main_class'),('api-version','target_minecraft')]:
                m = re.search(rf'(?m)^\s*{re.escape(key)}\s*:\s*["\']?([^\s"\'#]+)', plugin)
                if m: result[field] = m.group(1)
            m = re.search(r'(?ms)^depend\s*:\s*\n((?:\s+-\s+[^\n]+\n?)+)', plugin)
            if m: result['dependencies'] = re.findall(r'-\s*([\w.-]+)', m.group(1))
        fabric = read('fabric.mod.json')
        if fabric:
            result['plugin_kind'] = 'fabric'
            try:
                d=json.loads(fabric); result['name']=d.get('name') or d.get('id'); result['version']=d.get('version')
                result['target_minecraft']=d.get('depends',{}).get('minecraft'); result['dependencies']=list(d.get('depends',{}))
            except Exception: pass
        neo = read('META-INF/neoforge.mods.toml') or read('META-INF/mods.toml')
        if neo:
            result['plugin_kind'] = 'neoforge/forge'
            for k,f in [('modId','name'),('version','version')]:
                m=re.search(rf'(?m)^\s*{k}\s*=\s*["\']([^"\']+)',neo)
                if m: result[f]=m.group(1)
        mf = read('META-INF/MANIFEST.MF')
        if mf and not result['version']:
            m=re.search(r'(?mi)^Implementation-Version:\s*(.+)',mf)
            if m: result['version']=m.group(1).strip()
    return result

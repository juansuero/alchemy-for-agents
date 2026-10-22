#!/usr/bin/env python3
"""Build self-contained references, then optionally create reproducible ZIPs."""
from __future__ import annotations
import argparse
import json
import shutil
import sys
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def build(root:Path=ROOT)->None:
    mapping=json.loads((root/'config/reference-map.json').read_text())
    for skill,refs in mapping.items():
        target=root/'plugins/useful-irrationality/skills'/skill/'references'
        target.mkdir(parents=True,exist_ok=True)
        expected=set(refs)|{'worked-example.md'}
        for p in target.iterdir():
            if p.name not in expected: raise ValueError(f'Unexpected generated file; inspect before rebuilding: {p}')
        for name in refs: shutil.copyfile(root/'library'/name,target/name)
        shutil.copyfile(root/'examples'/f'{skill}.md',target/'worked-example.md')
    assets=root/'plugins/useful-irrationality/assets';assets.mkdir(exist_ok=True)
    shutil.copyfile(root/'assets/logo.png',assets/'logo.png')

def write_zip(destination:Path, paths:list[tuple[Path,str]])->None:
    with zipfile.ZipFile(destination,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for source,arc in sorted(paths,key=lambda v:v[1]):
            zi=zipfile.ZipInfo(arc,date_time=(2026,10,22,0,0,0));zi.compress_type=zipfile.ZIP_DEFLATED
            zi.external_attr=0o644<<16
            z.writestr(zi,source.read_bytes())

def make_archives(root:Path=ROOT)->list[Path]:
    plugin=root/'plugins/useful-irrationality'
    version=json.loads((plugin/'plugin.json').read_text())['version']
    dist=root/'dist';dist.mkdir(exist_ok=True)
    plugin_zip=dist/f'useful-irrationality-plugin-v{version}.zip'
    repo_zip=dist/f'useful-irrationality-workspace-v{version}.zip'
    write_zip(plugin_zip,[(p,p.relative_to(plugin).as_posix()) for p in plugin.rglob('*') if p.is_file()])
    ignored={'dist','.git','__pycache__','.venv','private'}
    paths=[]
    for p in root.rglob('*'):
        if not p.is_file() or any(part in ignored for part in p.relative_to(root).parts):continue
        if p.name.startswith('.env') or p.suffix=='.pyc':continue
        paths.append((p,root.name+'/'+p.relative_to(root).as_posix()))
    write_zip(repo_zip,paths)
    return [plugin_zip,repo_zip]

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--zip',action='store_true');args=ap.parse_args()
    build()
    from validate import validate
    result=validate()
    if not result['ok']:
        for e in result['errors']: print(e,file=sys.stderr)
        return 1
    print('Built and structurally checked six self-contained skills.')
    if args.zip:
        for p in make_archives():print(p)
    return 0
if __name__=='__main__':sys.exit(main())

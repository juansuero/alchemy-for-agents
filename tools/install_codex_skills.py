#!/usr/bin/env python3
"""Install six LOCAL Codex skills, not an account/cloud plugin. Dry run by default.
No downloads, configuration edits, deletion, overwrites, or publishing.
Requires Python 3.10+. Do not also enable the plugin copy of the same skills.
"""
from __future__ import annotations
import argparse
import hashlib
import shutil
import sys
import tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def fingerprint(folder:Path)->dict[str,str]:
    if not folder.is_dir():return {}
    return {p.relative_to(folder).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.rglob('*') if p.is_file()}

def install(source:Path,target:Path,apply:bool=False)->dict[str,list[str]]:
    dirs=sorted(p for p in source.iterdir() if p.is_dir() and (p/'SKILL.md').is_file())
    if len(dirs)!=6:raise ValueError('Expected six built skill directories.')
    plan={'create':[],'unchanged':[]}
    # Check every collision before writing anything.
    for src in dirs:
        dst=target/src.name
        if dst.exists() or dst.is_symlink():
            if dst.is_dir() and not dst.is_symlink() and fingerprint(dst)==fingerprint(src):plan['unchanged'].append(src.name)
            else:raise FileExistsError(f'Existing differing path: {dst}. Nothing was written. Back it up or choose another target; no automatic overwrite is provided.')
        else:plan['create'].append(src.name)
    if not apply:return plan
    if not plan['create']:return plan
    target.mkdir(parents=True,exist_ok=True)
    created=[]
    try:
        with tempfile.TemporaryDirectory(prefix='.ui-staging-',dir=target) as temp:
            staging=Path(temp)
            for name in plan['create']:shutil.copytree(source/name,staging/name)
            for name in plan['create']:
                dst=target/name
                if dst.exists():raise FileExistsError(f'Target appeared during install: {dst}')
                (staging/name).rename(dst);created.append(dst)
    except Exception:
        # Roll back only directories that this invocation just created.
        for p in reversed(created):shutil.rmtree(p)
        raise
    return plan

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    group=ap.add_mutually_exclusive_group()
    group.add_argument('--project',type=Path,help='Existing project: install into its .agents/skills directory')
    group.add_argument('--target',type=Path,help='Explicit skills directory (advanced/testing)')
    ap.add_argument('--apply',action='store_true',help='Actually copy files; otherwise show a plan only')
    args=ap.parse_args()
    if args.project and not args.project.is_dir():ap.error('--project must be an existing directory')
    target=(args.target or (args.project/'.agents/skills' if args.project else Path.home()/'.agents/skills')).expanduser().resolve()
    from validate import validate
    result=validate()
    if not result['ok']:raise ValueError('Package validation failed; run python tools/validate.py.')
    print('APPLY' if args.apply else 'DRY RUN — no changes')
    print('Target:',target)
    result=install(ROOT/'plugins/useful-irrationality/skills',target,args.apply)
    for name in result['create']:print(('Installed: ' if args.apply else 'Would install: ')+name)
    for name in result['unchanged']:print('Already identical: '+name)
    print('This is local skill discovery only, not a plugin installation in your ChatGPT account.')
    return 0
if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError) as e:print('ERROR:',e,file=sys.stderr);sys.exit(1)

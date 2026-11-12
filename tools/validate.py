#!/usr/bin/env python3
"""Offline, dependency-free package checks. Not an official OpenAI validator."""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = {'reframe-brief','audit-automation','review-offer','review-experience','design-experiment','review-decisions'}

def frontmatter(text: str) -> dict[str,str]:
    """Parse the deliberately simple two-field frontmatter this package uses."""
    lines=text.splitlines()
    if not lines or lines[0] != '---': raise ValueError('Missing YAML frontmatter')
    try: end=lines.index('---',1)
    except ValueError as e: raise ValueError('Unclosed YAML frontmatter') from e
    fields={}
    for line in lines[1:end]:
        if not line.strip(): continue
        if ':' not in line: raise ValueError('Invalid metadata line')
        key,value=line.split(':',1);value=value.strip()
        if value.startswith('"'): value=json.loads(value)
        elif value.startswith("'") and value.endswith("'"): value=value[1:-1].replace("''", "'")
        if key in fields: raise ValueError('Duplicate frontmatter key: '+key)
        fields[key]=value
    return fields

def local_links(path: Path) -> list[Path]:
    result=[]
    for link in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
        link=link.strip().split(' "',1)[0]
        if re.match(r'^[a-zA-Z]+:',link) or link.startswith('#'): continue
        result.append((path.parent/link.split('#',1)[0]).resolve())
    return result

def validate(root: Path=ROOT) -> dict:
    errors=[];warnings=[]
    def check(condition: bool,message: str):
        if not condition: errors.append(message)
    plugin=root/'plugins/alchemy-for-agents'
    try:
        manifest=json.loads((plugin/'plugin.json').read_text(encoding='utf-8'))
        check(manifest.get('$schema')=='https://agent-plugins.org/schemas/1.0.0/plugin.schema.json','Portable schema URI')
        check(manifest.get('name')=='alchemy-for-agents','Plugin identity')
        interface=manifest['extensions']['com.openai']['interface']
        subtitle=interface['shortDescription']
        check(isinstance(subtitle,str) and bool(subtitle.strip()) and len(subtitle)<=30,'Plugin shortDescription must contain 1 to 30 characters')
        for field in ('logo','composerIcon'):
            check(interface.get(field)=='./assets/logo.png',f'Plugin {field} must reference ./assets/logo.png')
        logo=plugin/'assets/logo.png'
        check(logo.is_file(),'Missing plugin logo')
        if logo.is_file(): check(logo.read_bytes()==(root/'assets/logo.png').read_bytes(),'Stale plugin logo; run build.py')
        check(bool(re.fullmatch(r'\d+\.\d+\.\d+',manifest.get('version',''))),'Version must use x.y.z')
        check('mcpServers' not in manifest and 'hooks' not in manifest,'Unexpected runtime components')
        check(not (plugin/'.codex-plugin').exists(),'Do not maintain a second competing manifest')
        mapping=json.loads((root/'config/reference-map.json').read_text())
        check(set(mapping)==NAMES,'Reference map must contain the six agreed skills')
        actual={p.name for p in (plugin/'skills').iterdir() if p.is_dir()}
        check(actual==NAMES,'Skill directory set mismatch')
        for name in sorted(NAMES):
            skill=plugin/'skills'/name
            text=(skill/'SKILL.md').read_text(encoding='utf-8')
            meta=frontmatter(text)
            check(meta.get('name')==name,f'{name}: metadata/directory mismatch')
            check(10<=len(meta.get('description',''))<=1024,f'{name}: description bounds')
            check(len(text.splitlines())<500,f'{name}: instructions unexpectedly long')
            check('## Inputs' in text and '## Procedure' in text and '## Output' in text,f'{name}: missing workflow structure')
            check('references/common.md' in text and 'references/evidence-limits.md' in text,f'{name}: missing shared rules')
            for ref in mapping[name]:
                canonical=root/'library'/ref; bundled=skill/'references'/ref
                check(bundled.is_file(),f'{name}: missing {ref}')
                if bundled.is_file(): check(canonical.read_bytes()==bundled.read_bytes(),f'{name}: stale generated {ref}; run build.py')
            worked=skill/'references/worked-example.md'
            check(worked.is_file(),f'{name}: missing example')
            if worked.is_file(): check(worked.read_bytes()==(root/'examples'/f'{name}.md').read_bytes(),f'{name}: stale example')
            for md in skill.rglob('*.md'):
                for linked in local_links(md):
                    check(linked.is_file(),f'{md.relative_to(root)}: broken link {linked.name}')
                    check(linked.is_relative_to(skill.resolve()),f'{name}: reference escapes self-contained skill')
        market=json.loads((root/'.agents/plugins/marketplace.json').read_text())
        check(market['name']=='alchemy-for-agents','Marketplace name mismatch')
        entry=market['plugins'][0]
        check(entry['name']==manifest['name'],'Marketplace/plugin identity mismatch')
        check(entry['source']['source']=='local','Marketplace must be local')
        check((root/entry['source']['path']).resolve()==plugin.resolve(),'Marketplace source does not resolve from repo root')
        check(len(market['plugins'])==1,'Unexpected additional marketplace plugins')
        claude=json.loads((root/'.claude-plugin/marketplace.json').read_text(encoding='utf-8'))
        claude_plugin=json.loads((plugin/'.claude-plugin/plugin.json').read_text(encoding='utf-8'))
        check(claude['name']=='alchemy-for-agents','Claude marketplace name mismatch')
        check(len(claude['plugins'])==1,'Unexpected Claude marketplace plugins')
        check(claude['plugins'][0]['name']==manifest['name'],'Claude marketplace/plugin identity mismatch')
        check((root/claude['plugins'][0]['source']).resolve()==plugin.resolve(),'Claude marketplace source mismatch')
        check(claude_plugin['name']==manifest['name'] and claude_plugin['version']==manifest['version'],'Claude plugin identity/version mismatch')
        cursor=json.loads((root/'.cursor-plugin/marketplace.json').read_text(encoding='utf-8'))
        check(cursor['name']=='alchemy-for-agents' and len(cursor['plugins'])==1,'Cursor marketplace identity mismatch')
        check(cursor['plugins'][0]['name']==manifest['name'],'Cursor marketplace/plugin identity mismatch')
        check((root/cursor['plugins'][0]['source']).resolve()==plugin.resolve(),'Cursor marketplace source mismatch')
        for p in plugin.rglob('*'):
            check(not p.is_symlink(),'No symlinks allowed in portable package')
            if p.is_file():
                check(p.suffix in {'.md','.json'} or p in {plugin/'LICENSE',logo},f'Unexpected runtime file: {p.name}')
                check(not re.match(r'^\d\d-(Part|Introduction|Preliminares|Conclusion)',p.name),'Raw book chapter found')
                check('hooks' not in p.parts and p.name not in {'mcp.json','.mcp.json','.app.json','.env'},'Unexpected integration/secret file')
        cases=[json.loads(x) for x in (root/'evals/cases.jsonl').read_text(encoding='utf-8').splitlines() if x.strip()]
        check(len(cases)==30,'Expected 30 evaluation cases')
        check(len({c['id'] for c in cases})==len(cases),'Duplicate evaluation case ID')
        for c in cases:
            check(set(c['expected_routes']).issubset(NAMES),f"{c['id']}: unknown route")
            check(c['status']=='not_run',f"{c['id']}: fixtures must not masquerade as results")
            for f in c['fixtures']: check((root/'evals/fixtures'/f).is_file(),f"{c['id']}: missing fixture")
        for name in NAMES:
            check(any(name in c['expected_routes'] and c['output_language'].startswith('es') for c in cases),f'{name}: no Spanish case')
            check(any(name in c['expected_routes'] and c['output_language'].startswith('en') for c in cases),f'{name}: no English case')
        check(sum(c['kind']=='negative' for c in cases)==6,'Expected six negative-routing cases')
        warnings.append('No host installation or model-behaviour evaluation is implied by these structural checks.')
        return {'ok':not errors,'errors':errors,'warnings':warnings,'skills':len(actual),'evaluation_cases':len(cases),'runtime_files':sum(p.is_file() for p in plugin.rglob('*')),'version':manifest['version']}
    except (OSError,ValueError,KeyError,TypeError) as exc:
        errors.append(f'{type(exc).__name__}: {exc}')
        return {'ok':False,'errors':errors,'warnings':warnings}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--json',action='store_true');args=ap.parse_args()
    result=validate()
    if args.json: print(json.dumps(result,ensure_ascii=False,indent=2))
    else:
        print('PASS: package structural checks' if result['ok'] else 'FAIL: package structural checks')
        for key in ('skills','evaluation_cases','runtime_files','version'):
            if key in result: print(f'{key}: {result[key]}')
        for message in result['errors']: print('ERROR:',message)
        for message in result['warnings']: print('NOTE:',message)
    return 0 if result['ok'] else 1
if __name__=='__main__':sys.exit(main())

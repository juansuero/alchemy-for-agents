from __future__ import annotations
import json
import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from validate import validate,frontmatter,local_links,NAMES
from build import build,make_archives
from install_codex_skills import install,fingerprint

class PackageTests(unittest.TestCase):
    def test_marketplace_manifests_reject_drift(self):
        with tempfile.TemporaryDirectory() as t:
            copy=Path(t)/'workspace';shutil.copytree(ROOT,copy,ignore=shutil.ignore_patterns('dist','__pycache__'))
            claude=copy/'plugins/alchemy-for-agents/.claude-plugin/plugin.json'
            data=json.loads(claude.read_text(encoding='utf-8'));data['version']='9.9.9'
            claude.write_text(json.dumps(data),encoding='utf-8')
            self.assertIn('Claude plugin identity/version mismatch',validate(copy)['errors'])
            claude.write_bytes((ROOT/'plugins/alchemy-for-agents/.claude-plugin/plugin.json').read_bytes())
            cursor=copy/'.cursor-plugin/marketplace.json'
            data=json.loads(cursor.read_text(encoding='utf-8'));data['plugins'][0]['source']='wrong'
            cursor.write_text(json.dumps(data),encoding='utf-8')
            self.assertIn('Cursor marketplace source mismatch',validate(copy)['errors'])
    def test_01_structural_validation(self):
        result=validate(ROOT);self.assertTrue(result['ok'],result['errors'])
    def test_02_exact_six_workflows(self):
        p=ROOT/'plugins/alchemy-for-agents/skills';self.assertEqual({d.name for d in p.iterdir() if d.is_dir()},NAMES)
    def test_03_english_frontmatter(self):
        for name in NAMES:
            p=ROOT/'plugins/alchemy-for-agents/skills'/name/'SKILL.md'
            meta=frontmatter(p.read_text());self.assertEqual(meta['name'],name);self.assertLessEqual(len(meta['description']),1024)
    def test_04_every_runtime_markdown_link_is_local_and_valid(self):
        plugin=ROOT/'plugins/alchemy-for-agents'
        for p in plugin.rglob('*.md'):
            for linked in local_links(p):
                self.assertTrue(linked.is_file(),str(linked));self.assertTrue(linked.is_relative_to(plugin.resolve()))
    def test_05_shared_reference_drift(self):
        mapping=json.loads((ROOT/'config/reference-map.json').read_text())
        for name,refs in mapping.items():
            for r in refs:self.assertEqual((ROOT/'library'/r).read_bytes(),(ROOT/'plugins/alchemy-for-agents/skills'/name/'references'/r).read_bytes())
    def test_06_evaluations_are_not_claimed_as_executed(self):
        cases=[json.loads(x) for x in (ROOT/'evals/cases.jsonl').read_text().splitlines()]
        self.assertEqual(len(cases),30);self.assertTrue(all(c['status']=='not_run' for c in cases))
    def test_07_language_and_negative_coverage(self):
        cases=[json.loads(x) for x in (ROOT/'evals/cases.jsonl').read_text().splitlines()]
        for name in NAMES:
            for lang in ('en','es'):self.assertTrue(any(name in c['expected_routes'] and c['output_language'].startswith(lang) for c in cases))
        self.assertEqual(sum(c['kind']=='negative' for c in cases),6)
    def test_08_manifest_has_no_runtime_integrations(self):
        plugin=ROOT/'plugins/alchemy-for-agents'
        m=json.loads((plugin/'plugin.json').read_text());ext=m['extensions']['com.openai']
        self.assertEqual(set(ext),{'interface'});self.assertFalse((plugin/'mcp.json').exists());self.assertFalse((plugin/'hooks').exists())
    def test_09_source_index_has_all_ten_sources(self):
        inv=json.loads((ROOT/'docs/source-inventory.json').read_text());self.assertEqual(len(inv),10)
        self.assertEqual({x['source_id'] for x in inv},{'BP','BI','B01','B02','B03','B04','B05','B06','B07','BC'})
    def test_10_installer_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as t:
            dest=Path(t)/'new-skills';plan=install(ROOT/'plugins/alchemy-for-agents/skills',dest)
            self.assertEqual(len(plan['create']),6);self.assertFalse(dest.exists())
    def test_11_installer_and_idempotence(self):
        with tempfile.TemporaryDirectory() as t:
            source=ROOT/'plugins/alchemy-for-agents/skills';dest=Path(t)/'skills'
            plan=install(source,dest,True);self.assertEqual(len(plan['create']),6)
            for name in NAMES:self.assertEqual(fingerprint(source/name),fingerprint(dest/name))
            again=install(source,dest,True);self.assertEqual(len(again['unchanged']),6);self.assertEqual(again['create'],[])
    def test_12_conflict_aborts_before_writes(self):
        with tempfile.TemporaryDirectory() as t:
            dest=Path(t)/'skills';clash=dest/'review-offer';clash.mkdir(parents=True);(clash/'SKILL.md').write_text('keep my edits')
            with self.assertRaises(FileExistsError):install(ROOT/'plugins/alchemy-for-agents/skills',dest,True)
            self.assertEqual([p.name for p in dest.iterdir()],['review-offer']);self.assertEqual((clash/'SKILL.md').read_text(),'keep my edits')
    def test_13_stale_generated_file_is_detected(self):
        with tempfile.TemporaryDirectory() as t:
            copy=Path(t)/'workspace';shutil.copytree(ROOT,copy,ignore=shutil.ignore_patterns('dist','__pycache__'))
            bad=copy/'plugins/alchemy-for-agents/skills/review-offer/references/common.md';bad.write_text('stale copy')
            self.assertFalse(validate(copy)['ok']);build(copy);self.assertTrue(validate(copy)['ok'])
    def test_14_archives_have_expected_roots(self):
        with tempfile.TemporaryDirectory() as t:
            copy=Path(t)/'alchemy-for-agents';shutil.copytree(ROOT,copy,ignore=shutil.ignore_patterns('dist','__pycache__'))
            plugin,workspace=make_archives(copy)
            with zipfile.ZipFile(plugin) as z:
                self.assertIn('plugin.json',z.namelist());self.assertEqual(sum(n.endswith('/SKILL.md') for n in z.namelist()),6)
                self.assertIn('LICENSE',z.namelist())
                interface=json.loads(z.read('plugin.json'))['extensions']['com.openai']['interface']
                for field in ('logo','composerIcon'):
                    self.assertEqual(interface[field],'./assets/logo.png')
                    self.assertEqual(z.read(interface[field][2:]),(copy/'assets/logo.png').read_bytes())
                self.assertFalse(any(n.endswith('.py') or n.startswith('evals/') for n in z.namelist()))
                self.assertIsNone(z.testzip())
            with zipfile.ZipFile(workspace) as z:
                self.assertIn('alchemy-for-agents/.agents/plugins/marketplace.json',z.namelist());self.assertIsNone(z.testzip())
                self.assertFalse(any('/dist/' in n or '/__pycache__/' in n for n in z.namelist()))
    def test_15_all_docs_local_links_exist(self):
        # Documentation can use ../ references, but not point outside the repository.
        for p in ROOT.rglob('*.md'):
            if any(x in {'dist','__pycache__'} for x in p.relative_to(ROOT).parts):continue
            for linked in local_links(p):
                self.assertTrue(linked.is_file(),f'{p}: {linked}');self.assertTrue(linked.is_relative_to(ROOT.resolve()))
    def test_16_parser_rejects_bad_metadata(self):
        for invalid in ('no frontmatter','---\nname: x','---\nname: x\nname: y\n---'):
            with self.assertRaises(ValueError):frontmatter(invalid)

    def test_17_plugin_subtitle_length(self):
        with tempfile.TemporaryDirectory() as t:
            copy=Path(t)/'workspace';shutil.copytree(ROOT,copy,ignore=shutil.ignore_patterns('dist','__pycache__'))
            path=copy/'plugins/alchemy-for-agents/plugin.json'
            manifest=json.loads(path.read_text())
            for value,expected in [('x'*30,True),('x'*31,False),('',False),(' '*30,False),(42,False)]:
                manifest['extensions']['com.openai']['interface']['shortDescription']=value
                path.write_text(json.dumps(manifest))
                result=validate(copy)
                errors=[error for error in result['errors'] if 'shortDescription' in error]
                self.assertEqual(not errors,expected,result['errors'])

    def test_18_plugin_icon_validation_and_build_repair(self):
        with tempfile.TemporaryDirectory() as t:
            copy=Path(t)/'workspace';shutil.copytree(ROOT,copy,ignore=shutil.ignore_patterns('dist','__pycache__'))
            plugin=copy/'plugins/alchemy-for-agents';logo=plugin/'assets/logo.png'
            for content,error in [(None,'Missing plugin logo'),(b'stale','Stale plugin logo; run build.py')]:
                with self.subTest(content=content):
                    if content is None:logo.unlink()
                    else:logo.write_bytes(content)
                    self.assertIn(error,validate(copy)['errors'])
                    build(copy);self.assertTrue(validate(copy)['ok'])
            path=plugin/'plugin.json';manifest=json.loads(path.read_text())
            interface=manifest['extensions']['com.openai']['interface']
            for field in ('logo','composerIcon'):
                for value in (None,'../assets/logo.png','./assets/other.png'):
                    with self.subTest(field=field,value=value):
                        interface[field]=value;path.write_text(json.dumps(manifest))
                        self.assertIn(f'Plugin {field} must reference ./assets/logo.png',validate(copy)['errors'])
                interface[field]='./assets/logo.png'
            path.write_text(json.dumps(manifest))
            (plugin/'assets/extra.png').write_bytes(logo.read_bytes())
            self.assertIn('Unexpected runtime file: extra.png',validate(copy)['errors'])

if __name__=='__main__':unittest.main()

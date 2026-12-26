import unittest
import csv
import hashlib
import json
import io
import posixpath
import re
import subprocess
import tarfile
import zipfile
from collections import Counter
from pathlib import Path
from tools.validate import ROOT, validate_markdown_links, validate_references, validate_skill

class UnifiedSkillLayoutTests(unittest.TestCase):
    def test_legacy_flat_paths_point_to_existing_canonical_documents(self):
        base = ROOT / 'skills/prompt-engineering/prompt-engineering-for-vibecoders'
        names = {'playbooks': ['build-the-memory.md','craft-the-prompt.md','grill-for-intent.md','promote-the-prompt.md','repair-the-drift.md'], 'templates': ['prompt-blocks.md','starter-prompts.md']}
        for group, files in names.items():
            for name in files:
                with self.subTest(name=name):
                    flat, canonical = base / name, base / group / name
                    self.assertTrue(canonical.is_file())
                    self.assertIn(f']({group}/{name})', flat.read_text())
                    self.assertEqual(validate_markdown_links(flat, ROOT), [])

    def test_obscura_skill_is_discoverable_and_records_limits(self):
        skill = ROOT / 'skills/platforms/obscura' / 'SKILL.md'
        self.assertTrue(skill.is_file())
        content = skill.read_text()
        self.assertIn('name: obscura', content)
        self.assertIn('not independently reproduced here', content)
        self.assertIn('private-network/SSRF', content)
        self.assertIn('Chromium', content)
        self.assertIn('(skills/platforms/obscura/SKILL.md)', (ROOT / 'README.md').read_text())
        self.assertEqual(validate_markdown_links(skill, ROOT), [])

    def test_walzer_skill_is_discoverable_and_records_limits(self):
        skill = ROOT / 'skills/creative-tools/walzer' / 'SKILL.md'
        self.assertTrue(skill.is_file())
        content = skill.read_text()
        self.assertIn('name: walzer', content)
        self.assertIn('not independently reproduced', content)
        self.assertIn('Unknown sounds can fall back', content)
        self.assertIn('license', content)
        self.assertIn('(skills/creative-tools/walzer/SKILL.md)', (ROOT / 'README.md').read_text())
        self.assertEqual(validate_markdown_links(skill, ROOT), [])

    def test_game_scene_skill_links_and_source_limitations(self):
        base = ROOT / 'skills/game-development/game-scene-prototyping'
        for name in ('SKILL.md', 'PRACTICE-LENSES.md', 'SOURCE-NOTES.md'):
            with self.subTest(name=name):
                self.assertEqual(validate_markdown_links(base / name, ROOT), [])
        self.assertIn('not a security, privacy, or semantic audit', ' '.join((base / 'SOURCE-NOTES.md').read_text().split()))
        with (base / 'SKILL-INDEX.csv').open(newline='') as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 1000)
        self.assertEqual(len({row['skill_id'] for row in rows}), 1000)
        self.assertEqual(sorted(Counter(row['scenario'] for row in rows).values()), [25] * 40)
        self.assertEqual(sorted(Counter(row['task'] for row in rows).values()), [40] * 25)
        self.assertEqual(len({(row['scenario'], row['task']) for row in rows}), 1000)
        self.assertIn('same input sequence', (base / 'SKILL.md').read_text())
        self.assertEqual((base / 'SCENARIO-INDEX.md').read_text().count('| 0'), 40)
        self.assertEqual(validate_markdown_links(base / 'SCENARIO-INDEX.md', ROOT), [])
        self.assertIn('(skills/game-development/game-scene-prototyping/SKILL.md)', (ROOT / 'README.md').read_text())

    def test_realm_original_skill_package_matches_index(self):
        base = ROOT / 'skills/game-development/game-scene-prototyping'
        bundle = ROOT / 'collections/realm/realm-skills'
        with (base / 'SKILL-INDEX.csv').open(newline='') as stream:
            identifiers = {row['skill_id'] for row in csv.DictReader(stream)}
        files = list(bundle.glob('*/SKILL.md'))
        self.assertEqual(len(files), 1000)
        self.assertEqual({p.parent.name for p in files}, identifiers)
        for path in files:
            with self.subTest(skill=path.parent.name):
                self.assertEqual(validate_skill(path, ROOT), [])
        license_text = (bundle / 'LICENSE').read_text()
        self.assertIn('Copyright (c) 2026 Julian Goldie', license_text)
        self.assertIn('Permission is hereby granted', license_text)
        self.assertIn('THE SOFTWARE IS PROVIDED', license_text)
        self.assertTrue((bundle / 'README.md').is_file())
        self.assertEqual(validate_markdown_links(base / 'REALM-USAGE.md', ROOT), [])

    def test_realm_archive_matches_original_and_expanded_files(self):
        base = ROOT / 'skills/game-development/game-scene-prototyping'
        archive = ROOT / 'collections/realm/GameSkills.zip'
        self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(),
                         '944193680ec21750656068683eada16e2c190b88b39aa9b3d75ed14bf8dd7902')
        with zipfile.ZipFile(archive) as z:
            entries = [i for i in z.infolist() if not i.is_dir()]
            self.assertEqual(len(entries), 1002)
            for entry in entries:
                self.assertEqual(z.read(entry), (ROOT / 'collections/realm/realm-skills' / entry.filename).read_bytes())

    def test_cc0_manifest_preserves_inventory(self):
        path = ROOT / 'archives/drive-snapshots/packages/cc0-asset-inventory' / 'MANIFEST.csv'
        self.assertEqual(hashlib.sha256(path.read_bytes().replace(b"\n", b"\r\n")).hexdigest(),
                         '659ca0779b2c0deb9f3806be599efd3c434ec5c791a45622cbccfb009aa56c8d')
        with path.open(newline='', encoding='utf-8') as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 104)
        self.assertEqual({row['source'] for row in rows}, {'polyhaven', 'ambientcg'})

    def test_cc0_kit_archive_matches_drive(self):
        path = ROOT / 'archives/drive-snapshots/packages/cc0-asset-inventory' / '05-cc0-kit.zip'
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         'ed9c7b962d12f7133caf7d194567b052cddf65b6a5fb399c144426f687ff3fa9')
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(len(archive.infolist()), 20)
            self.assertEqual(archive.read('MANIFEST.csv').replace(b'\r\n', b'\n'),
                             (path.parent / 'MANIFEST.csv').read_bytes())

    def test_cc0_model_archive_matches_inventory_and_references(self):
        path = ROOT / 'archives/drive-snapshots/packages/cc0-asset-inventory' / '03-polyhaven-models.zip'
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         '2eeb19564f85decd88c71db8d368718d368949877fae9058c8c94e9ca75e25d7')
        with (path.parent / 'MANIFEST.csv').open(newline='', encoding='utf-8') as stream:
            expected = {row['file']: int(row['bytes']) for row in csv.DictReader(stream)
                        if row['file'].startswith('polyhaven/models/')}
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            files = {item.filename: item.file_size for item in archive.infolist()
                     if not item.is_dir()}
            self.assertEqual(files, expected)
            models = [name for name in files if name.endswith('.gltf')]
            self.assertEqual(len(models), 4)
            for name in models:
                model = json.loads(archive.read(name))
                for kind in ('buffers', 'images'):
                    for item in model.get(kind, []):
                        if 'uri' in item:
                            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), item['uri']))
                            self.assertIn(target, files)

    def test_cc0_ambientcg_archive_matches_inventory(self):
        path = ROOT / 'archives/drive-snapshots/packages/cc0-asset-inventory' / '04-ambientcg-materials.zip'
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         '38a479ff727010d29a200f44e1df251ee0c7322bda6338c473018149e0c17c8c')
        with (path.parent / 'MANIFEST.csv').open(newline='', encoding='utf-8') as stream:
            expected = {posixpath.basename(row['file']): int(row['bytes'])
                        for row in csv.DictReader(stream) if row['source'] == 'ambientcg'}
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual({item.filename: item.file_size for item in archive.infolist()}, expected)
            for name in expected:
                with zipfile.ZipFile(io.BytesIO(archive.read(name))) as nested:
                    self.assertIsNone(nested.testzip())

    def test_cc0_texture_archive_a(self):
        path = ROOT / 'archives/drive-snapshots/packages/cc0-asset-inventory' / '01-polyhaven-textures-a.zip'
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         '3f5bf55a4fb78f644c69f1295b6516d76d77d4c4e33deaf1fd432fe13cc2a9ba')
        with (path.parent / 'MANIFEST.csv').open(newline='', encoding='utf-8') as stream:
            expected = {row['file']: int(row['bytes']) for row in csv.DictReader(stream)}
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            files = [item for item in archive.infolist() if not item.is_dir()]
            self.assertEqual(len(files), 36)
            for item in files:
                self.assertEqual(expected[item.filename], item.file_size)

    def test_cc0_texture_archives_cover_inventory(self):
        base = ROOT / 'archives/drive-snapshots/packages/cc0-asset-inventory'
        second = base / '02-polyhaven-textures-b.zip'
        self.assertEqual(hashlib.sha256(second.read_bytes()).hexdigest(),
                         'fd75f4de9195882e0f8eae4798ac4f4bd6350fce3966de2f43e9aab69e1c797a')
        with (base / 'MANIFEST.csv').open(newline='', encoding='utf-8') as stream:
            expected = {row['file']: int(row['bytes']) for row in csv.DictReader(stream)
                        if row['file'].startswith('polyhaven/textures/')}
        files = {}
        for name in ('01-polyhaven-textures-a.zip', '02-polyhaven-textures-b.zip'):
            with zipfile.ZipFile(base / name) as archive:
                self.assertIsNone(archive.testzip())
                for item in archive.infolist():
                    if not item.is_dir():
                        self.assertNotIn(item.filename, files)
                        files[item.filename] = item.file_size
        self.assertEqual(len(files), 71)
        self.assertEqual(files, expected)

    def test_trellis_kit_preserves_archive(self):
        path = ROOT / 'skills/3d-and-assets/trellis-game-assets' / '02-trellis-kit.zip'
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         '02a0f7e9fe203d88c6ee7d0bf44fa419ef5e15bdcfcaffba4eed20531903c403')
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(len(archive.infolist()), 10)
            compile(archive.read('run-image-to-glb.py'), 'run-image-to-glb.py', 'exec')

    def test_trellis_source_preserves_archive(self):
        path = ROOT / 'skills/3d-and-assets/trellis-game-assets' / '01-trellis-source.zip'
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         'c4a05b4d0780b956ff15617d25277ed25807c7c28c8d0de9ce30f74e2ae621dd')
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(len(archive.infolist()), 261)
            self.assertIn('TRELLIS-main/LICENSE', archive.namelist())
            self.assertIn('TRELLIS-main/trellis/representations/mesh/flexicubes/LICENSE.txt',
                          archive.namelist())
            with zipfile.ZipFile(io.BytesIO(archive.read(
                    'TRELLIS-main/dataset_toolkits/blender_script/io_scene_usdz.zip'))) as nested:
                self.assertIsNone(nested.testzip())

    def test_sculta_drive_archives(self):
        base = ROOT / 'archives/drive-snapshots/packages/sculta' / 'drive-archive'
        hashes = {'sculta-kit.zip': '264bbd6b7b3fda4394aace6e8cd8bc6b0fc52f68a6a1b73dfc6308239fa13e75',
                  'sculta-demo-outputs.zip': 'fabea8422d16673184f497b980e297c6addc254459e5b6a2ae49c516c1a7d93a'}
        for name, digest in hashes.items():
            self.assertEqual(hashlib.sha256((base / name).read_bytes()).hexdigest(), digest)
        with zipfile.ZipFile(base / 'sculta-kit.zip') as kit, zipfile.ZipFile(base / 'sculta-demo-outputs.zip') as demo:
            self.assertIsNone(kit.testzip())
            self.assertIsNone(demo.testzip())
            files = [name for name in demo.namelist() if not name.endswith('/')]
            self.assertEqual(len(files), 6)
            for name in files:
                self.assertEqual(demo.read(name), kit.read('demo/' + posixpath.basename(name)))

    def test_godot_drive_test_project_archive(self):
        path = ROOT / 'archives/drive-snapshots/packages/godot-game-development' / 'drive-archive' / '10-test-project.zip'
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         '2becfd5588d2d0d2b0131f733a58be68705c003db2cf5e49171761eddb47fed1')
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()), {'m.gd', 'verify.sh', 'main.tscn', 'project.godot'})
            self.assertIn(b'res://m.gd', archive.read('main.tscn'))
            self.assertIn(b'res://main.tscn', archive.read('project.godot'))

    def test_sculta_platform_archives(self):
        base = ROOT / 'archives/drive-snapshots/packages/sculta' / 'drive-archive'
        linux = base / 'sculta-linux-x86_64-musl.tar.gz'
        windows = base / 'sculta-windows-x86_64.zip'
        self.assertEqual(hashlib.sha256(linux.read_bytes()).hexdigest(),
                         '21dab1a66b001a521b266c1b82877d50501f5e684f0ff15185d5ae989104d10d')
        self.assertEqual(hashlib.sha256(windows.read_bytes()).hexdigest(),
                         '34cb428eb7bfc8f0e9391e2efd12511395beeaa3183711d9cf2ead05947faf47')
        with tarfile.open(linux, 'r:gz') as archive:
            self.assertEqual({member.name for member in archive.getmembers()}, {'sculta', 'sculta-mcp'})
            for member in archive.getmembers():
                self.assertTrue(member.isfile())
                self.assertEqual(len(archive.extractfile(member).read()), member.size)
        with zipfile.ZipFile(windows) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()), {'sculta.exe', 'sculta-mcp.exe'})

    def test_godot_drive_plugin_archive(self):
        path = ROOT / 'archives/drive-snapshots/packages/godot-game-development' / 'drive-archive' / '03-godot-ai-plugin-4.6.4.zip'
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         '0998d1ce9a08113a9f2bb4c410b9a88880eaf4edcbebec222188278d745e9c44')
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(len(archive.infolist()), 347)
            self.assertIn('addons/godot_ai/LICENSE', archive.namelist())
            self.assertIn('addons/godot_ai/plugin.cfg', archive.namelist())

    def test_drive_lfs_restore_inventory_matches_git_pointers(self):
        with (ROOT / 'archives/migration/DRIVE-LFS-RESTORE-INVENTORY.csv').open(newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 54)
        self.assertEqual(len({row['repository_path'] for row in rows}), len(rows))
        for row in rows:
            path = row['repository_path']
            with self.subTest(path=path):
                self.assertIsNotNone(re.fullmatch(r'[0-9a-f]{32}', row['drive_md5_at_transfer']))
                self.assertRegex(row['github_restore_run'], r'^[0-9]+$')
                pointer = subprocess.check_output(
                    ['git', 'show', ':' + path], cwd=ROOT, text=True)
                self.assertEqual(pointer, 'version https://git-lfs.github.com/spec/v1\n'
                                 + 'oid sha256:' + row['lfs_sha256'] + '\n'
                                 + 'size ' + row['bytes'] + '\n')
                self.assertRegex(row['lfs_sha256'], r'^[0-9a-f]{64}$')
                attribute = subprocess.check_output(
                    ['git', 'check-attr', 'filter', '--', path], cwd=ROOT, text=True)
                self.assertEqual(attribute.strip(), f'{path}: filter: lfs')

    def test_drive_skill_source_snapshots_preserved(self):
        expected = {
            'archives/drive-snapshots/prompt-engineering-for-vibecoders/craft-the-prompt.md': '723c88faaba9cb9652b48873e9dd4fb36446fee18dd543ad638a8fad29e6a95f',
            'archives/drive-snapshots/prompt-engineering-for-vibecoders/prompt-blocks.md': '05a33e923f27c52eb849f7dfead71df709b5bc64a27328d7d7c7a6fab6840bf3',
            'archives/drive-snapshots/arena-agent-mode/ARENA-SKILL.md': '830dc721b58d2c734aa95a6f4debbdf77f0a9fceb3f7ca4da8a6f96d9beceb84',
        }
        for name, digest in expected.items():
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), digest)

    def test_drive_audit_evidence_preserved(self):
        expected = {
            'archives/drive-snapshots/Rage of Fight r157 Audit/QA-BASELINE-c888484-20261220.md': '3e31f23c86deb71e48224270cd7669f76a7fb951e7b93454f00fce8efa6578f0',
            'archives/drive-snapshots/Rage of Fight r157 Audit/QA-BASELINE-c888484-evidence-20261220.zip': 'a721808be782360abde6ded6fc0c1b61d22ef568d131089183be19bd990aaba0',
            'archives/drive-snapshots/Rage of Fight r157 Audit/QA-BASELINE-STATE-c888484-20261220.md': '2fa55bfcaa5fef2b6b5a2a891197750eb40485f7bdfb16f4303578042acc3ab5',
            'archives/drive-snapshots/Rage of Fight r157 Audit/Rage-Agent-Onboarding-STATE-20261220.md': '83018b1f1327fe9c79549d4d228509d018a463f6dac9e66a884eeb27deff6390',
            'archives/drive-snapshots/Resana/09-ARENA-AUDIT-FA.md': 'b73fed99e3ec420ae419cafdb219c76c7e13ac546f8bc0654e459d82428e4951',
            'archives/drive-snapshots/Resana/STATE-REPORT.md': 'dec45a9db55be2bbd8c05a014c225b7278df8cee85e1cbc157c88905acb6def1',
        }
        for name, digest in expected.items():
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), digest)
        with zipfile.ZipFile(ROOT / 'archives/drive-snapshots/Rage of Fight r157 Audit/QA-BASELINE-c888484-evidence-20261220.zip') as archive:
            self.assertIsNone(archive.testzip())

    def test_additional_drive_documents_match_downloaded_bytes(self):
        expected = {
            'archives/drive-snapshots/packages/sculta/drive-archive/README.fa.md': 'aa946062645abd68bbb3cc56af3cf3819c56df03b284666e4d00656facbbd1ec',
            'skills/game-development/game-scene-prototyping/drive-archive/README.fa.md': '7a4c66a1809170a8aabdc7c8f52b1ccb426f7b396f2dede98d31d381c1de6721',
            'skills/3d-and-assets/trellis-game-assets/README.fa.md': '1b7691e460f33debf919b737f7679b390ab5a8f0cc1600179f020a09b1411ffe',
            'archives/drive-snapshots/FVED308-Faradars-Videos/FVED308-VIDEO-08-PRESENTATION-SCRIPT-FA.html': 'c7a84aa0d2a55c6ec68de9e639e6372251c554a34f1202ecdc5b2cb8f5c6afcd',
            'archives/drive-snapshots/FVED308-Faradars-Videos/نسخه‌های پیشین/FVED308-VIDEO-08-PRESENTATION-SCRIPT-FA-before-compact-20260923.html': '1e0d6174e858dec1a6973c25ada753067bbc06df04e0c68afffeacfd9ad0a81c',
            'archives/drive-snapshots/FVED308-Faradars-Videos/نسخه‌های پیشین/FVED308-VIDEO-08-PRESENTATION-SCRIPT-FA-before-fixed-screens-20260923.html': '3d8e370237dcc160911818942d89ba3ac8cf34ea4d39229cf8681ebbedbc46a3',
        }
        for name, digest in expected.items():
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), digest)

    def test_drive_root_snapshots_preserve_original_bytes(self):
        expected = {
            'STATE.md': '896c8531da5a5ade5bded06aace267bcf9b8e4c980eda2b7ba57902c9649e092',
            'MESSAGES.md': '183d3d88177208ea2050fb789b51f6ac103f5e84de5035e228893034e8360e76',
            'checklists.md': '26e9c9f80a774d2ab858ecd67a435537af725fb18ab825aa71d4a8717e8c2001',
            'SKILL-operating-procedure.md': '541bbc01c860616e84a993c73b76b1dbf6818d0cf56b07d1ad19d95a276b945d',
            'ROOT-SKILL.md': '81e2bde456290cac73417e13e556fea0539d2dc6bb79553acbff53f66fe7ddf4',
            'START-HERE.md': '8832f0dc9b58612a6e0bb92f82270856d3bbd9af67a1b78992a29d49fc557200',
        }
        for name, digest in expected.items():
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((ROOT / 'archives/drive-snapshots/root' / name).read_bytes()).hexdigest(), digest)

    def test_rigmatik_drive_archive_integrity(self):
        path = ROOT / 'archives/drive-snapshots/packages/rigmatik/drive-archive/rigmatik-offline.zip'
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         'a9e23a57bb68bec9f66601bca0e3c2dde4d90b240ff9c0eb2943bc5e7b08aebd')
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(len(archive.infolist()), 1056)

    def test_preserved_drive_readmes(self):
        expected = {
            'archives/drive-snapshots/packages/anatomy-browser/drive-archive/README.fa.md': '955560b9c18683b232999d93605cb5f0f3cbc92a15787b5d832b83b61d6bd66b',
            'archives/drive-snapshots/packages/godot-game-development/drive-archive/README.fa.md': '63f91dd26ba1f3699841aa8ac30c1eda914ab301024bbbf12ee855b2139bca89',
            'archives/drive-snapshots/packages/pixelorama/drive-archive/README.fa.md': '63ab710b05c4342f5018502c99dad5d901ddd7caf7d0e0246b7954c1b3064250',
            'archives/drive-snapshots/packages/cc0-asset-inventory/README.fa.md': '147d1d2a422d53a183f4fd79a9bcc7113f7a0ce5a9b66bbacc099718c03bd17a',
            'archives/drive-snapshots/packages/humanoit/drive-archive/README.fa.md': '8cc86e6b9a0763fe60809a566d3f2716fb7171cf41db6628b608aa6dda43c2a2',
            'archives/drive-snapshots/packages/mazat/drive-archive/README.fa.md': '76dff7a3b1a9e30a6c2177ae2be56e0ae48143cfb2d84af57f60bc368a9cde31',
        }
        for name, digest in expected.items():
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), digest)

    def test_anatomy_drive_manifest_and_guide(self):
        base = ROOT / 'archives/drive-snapshots/packages/anatomy-browser' / 'drive-archive'
        expected = {'MANIFEST.json': '6b920a9db28b360a1b2a65663a365d1aef1ba1fbe511f7423ebda8f462089ed7',
                    'OFFLINE-START.fa.md': '8c58134090980416123ab65874e6e9f1f1e617e8cbdd0107f3258e505ab4226c'}
        for name, digest in expected.items():
            self.assertEqual(hashlib.sha256((base / name).read_bytes()).hexdigest(), digest)
        manifest = json.loads((base / 'MANIFEST.json').read_text(encoding='utf-8'))
        self.assertIn('files', manifest)

    def test_godot_skill_sources_and_limits(self):
        skill = ROOT / 'skills/game-development/godot-game-development' / 'SKILL.md'
        text = skill.read_text()
        self.assertIn('name: godot-game-development', text)
        self.assertIn('not independently reproduced', text)
        self.assertIn('not a complete security assessment', ' '.join(text.split()))
        self.assertEqual(validate_skill(skill, ROOT), [])
        self.assertEqual(validate_markdown_links(skill, ROOT), [])
        self.assertIn('(skills/game-development/godot-game-development/SKILL.md)', (ROOT / 'README.md').read_text())

    def test_sculta_skill_is_discoverable_and_reports_limits(self):
        skill = ROOT / 'skills/3d-and-assets/sculta' / 'SKILL.md'
        text = skill.read_text()
        self.assertIn('name: sculta', text)
        self.assertIn('not independent proof', text)
        self.assertIn('not a security check', text)
        self.assertIn('(skills/3d-and-assets/sculta/SKILL.md)', (ROOT / 'README.md').read_text())
        self.assertEqual(validate_markdown_links(skill, ROOT), [])

    def test_nested_companion_relative_references_are_valid(self):
        base = ROOT / 'skills/prompt-engineering/prompt-engineering-for-vibecoders'
        for path in sorted((base / 'playbooks').glob('*.md')):
            with self.subTest(path=path):
                self.assertEqual(validate_references(path, ROOT), [])

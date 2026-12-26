import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

import sync


class Portable(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / 'skills'
        self.target = self.root / 'ultron'

    def install(self, *args, ok=True):
        result = subprocess.run([sys.executable, '-B', str(sync.BASE / 'sync.py'),
                                 '--dest', str(self.root), *args], text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)

    def test_clean_install_and_repeat(self):
        self.install(ok=False)
        self.assertFalse(self.root.exists())
        self.install('--apply')
        self.install('--apply')
        self.install()
        self.assertEqual(sync.inventory(self.target), json.loads(sync.LOCK.read_text()))
        self.assertEqual(list(self.root.rglob('SKILL.md')), [self.target / 'SKILL.md'])

    def test_isolation_and_backup(self):
        sibling = self.root / 'swarm' / 'SKILL.md'
        sibling.parent.mkdir(parents=True)
        sibling.write_text('local swarm')
        self.install('--apply')
        (self.target / 'SKILL.md').write_text('local edit')
        self.install('--apply', ok=False)
        self.install('--apply', '--replace')
        self.assertEqual(sibling.read_text(), 'local swarm')
        self.assertEqual(next(self.root.parent.glob('ultron-backup-*/ultron/SKILL.md')).read_text(), 'local edit')

    def test_reject_link(self):
        self.root.mkdir()
        self.target.symlink_to(self.root, target_is_directory=True)
        self.install('--apply', '--replace', ok=False)

    def test_host_independence(self):
        for name in sync.inventory(sync.SOURCE):
            self.assertNotIn('hermes-agent', name)
            body = (sync.SOURCE / name).read_text(encoding='utf8')
            self.assertNotIn('hermes-agent', body)
            self.assertNotIn('herdr', (name + '\n' + body).casefold())
            if name.endswith('.py'):
                self.assertNotIn('get_hermes_home', body)

    def test_guides(self):
        refs = sync.SOURCE / 'references'
        routing = [sync.SOURCE / 'SKILL.md', *refs.glob('*.md')]
        guide_path = re.compile(r'`(references/guides/([a-z][a-z-]+)/guide\.md)`')
        needed = set()
        for p in routing:
            for number, line in enumerate(p.read_text(encoding='utf8').splitlines(), 1):
                explicit = guide_path.findall(line)
                needed.update(path for path, _ in explicit)
                bare = set(re.findall(r'`([a-z][a-z-]+)`', line)) - {'route', 'solo'}
                self.assertFalse(bare - {name for _, name in explicit}, f'{p.name}:{number}')
        guides = list(refs.glob('guides/*/guide.md'))
        self.assertEqual(needed, {p.relative_to(sync.SOURCE).as_posix() for p in guides})
        for p in guides:
            self.assertIn('name: ' + p.parent.name, p.read_text(encoding='utf8'))
        for p in sync.inventory(sync.SOURCE):
            self.assertIn(Path(p).suffix, {'.md', '.py'})
            self.assertNotRegex((sync.SOURCE / p).read_text(encoding='utf8'),
                                r'/Users/[^.\s]+/|BEGIN [A-Z ]*PRIVATE KEY|ghp_\w{20}|sk-\w{24}')

    def test_shareable(self):
        root = sync.SOURCE
        self.assertIn('license: MIT', (root / 'SKILL.md').read_text())
        self.assertIn('ultron-profile.md', (root / 'SKILL.md').read_text())
        self.assertFalse((root / 'references/vendor').exists())
        self.assertTrue((sync.BASE / 'LICENSE').is_file())
        self.assertTrue((sync.BASE / 'THIRD_PARTY_NOTICES.md').is_file())
        self.assertEqual(list((sync.BASE / 'profiles').glob('*.md')), [sync.BASE / 'profiles/example.md'])

    def test_helpers(self):
        self.install('--apply')
        guides = self.target / 'references/guides'
        data = self.root.parent / 'sample.txt'
        data.write_text('99 Island\n')
        cmd = [sys.executable, '-B', str(guides / 'mtg-deckbuilder/scripts/lab.py'),
               str(data), 'Island', '--trials', '10']
        self.assertEqual(json.loads(subprocess.check_output(cmd))['hits'], 10)
        data.write_text('1 Island\n')
        self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
        check = [sys.executable, '-B', str(guides / 'grounded-citations/scripts/sources.py'), str(data)]
        data.write_text(json.dumps([dict(claim='Example', source='local fixture', evidence='text')]))
        subprocess.run(check, check=True, capture_output=True)
        data.write_text('[{}]')
        self.assertNotEqual(subprocess.run(check, capture_output=True).returncode, 0)
        self.install()

    def test_profile_is_separate(self):
        profile = self.root.parent / 'ultron-profile.md'
        profile.write_text('local-only')
        self.install('--apply')
        self.assertEqual(profile.read_text(), 'local-only')
        self.assertFalse(any('local-only' in f.read_text(encoding='utf8')
                             for f in self.target.rglob('*') if f.is_file()))


if __name__ == '__main__':
    unittest.main()

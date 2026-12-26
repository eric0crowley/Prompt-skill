"""Check the non-breaking catalog navigation."""
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / 'catalog' / 'README.md'


class CatalogTests(unittest.TestCase):
    def test_local_catalog_links_resolve(self):
        links = re.findall(r'\[[^\]]+\]\(([^)]+)\)', CATALOG.read_text(encoding='utf-8'))
        self.assertGreater(len(links), 25)
        for link in links:
            with self.subTest(link=link):
                parts = urlsplit(link)
                self.assertFalse(parts.scheme or parts.netloc)
                target = (CATALOG.parent / unquote(parts.path)).resolve()
                self.assertTrue(target.is_relative_to(ROOT.resolve()))
                self.assertTrue(target.exists(), f'missing catalog target: {link}')

    def test_known_reusable_skills_are_catalogued(self):
        text = CATALOG.read_text(encoding='utf-8')
        for skill in ('skills/platforms/arena-agent-mode', 'skills/agent-workflows/multi-agent-studio', 'skills/platforms/openui',
                      'skills/prompt-engineering/prompt-engineering-for-vibecoders', 'skills/game-development/godot-game-development',
                      'skills/game-development/game-scene-prototyping', 'skills/3d-and-assets/sculta', 'skills/creative-tools/walzer', 'skills/platforms/obscura',
                      'skills/language-and-writing/farhanglex-farhanggrammar-release-maintenance'):
            with self.subTest(skill=skill):
                self.assertIn(f'../{skill}/SKILL.md', text)


if __name__ == '__main__':
    unittest.main()

"""Run from the repository root with python3 -m unittest _tools.test_reader_discovery."""
import json
import re
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from _tools.sitemap_dates import _SM, _VIDEO, sitemap_urls, write_sitemap
from _sitebuild.audio_guides import GUIDES, BOOK_LINKS, audio_guide, book_guide

BASE = 'https://upversebible.com'


def videos(path):
    ET.register_namespace("video", _VIDEO)
    return {row.findtext(_SM + "loc"): [ET.tostring(node) for node in row.findall("{" + _VIDEO + "}video")]
            for row in ET.parse(path).getroot() if row.find("{" + _VIDEO + "}video") is not None}


class Discovery(unittest.TestCase):
    def test_video_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            target = root / 'sitemap.xml'
            shutil.copyfile('sitemap.xml', target)
            old = videos(target)
            self.assertTrue(old)
            urls = sitemap_urls(d, BASE)
            example = urls[0]
            main = root / example.lstrip('/') / 'index.html'
            main.parent.mkdir(exist_ok=True, parents=True)
            main.write_text('<main>Updated</main>')
            write_sitemap(d, BASE, list(reversed(urls)), refresh=[example])
            self.assertEqual(old, videos(target))
            self.assertEqual(list(reversed(urls)), sitemap_urls(d, BASE))
            self.assertEqual(0, write_sitemap(d, BASE, urls, refresh=[example]))
            self.assertEqual(old, videos(target))
            # A separate static trailer still exists during a full generation.
            trailer = next(u for u in old if '/watch/' in u)
            static = root / trailer[len(BASE):].lstrip('/') / 'index.html'
            static.parent.mkdir(parents=True, exist_ok=True)
            static.write_text('<main>Trailer</main>')
            write_sitemap(d, BASE, [example], include_video_pages=True)
            self.assertEqual({trailer:old[trailer]}, videos(target))
            write_sitemap(d, BASE, [example])
            self.assertEqual({}, videos(target))

    def test_cues(self):
        for edition in ['bsb', 'bible']:
            for key, info in GUIDES.items():
                path = f'/{edition}/{key}/'
                page = Path('.'+path+'index.html').read_text()
                self.assertEqual(page, audio_guide(path, page))
                self.assertEqual(page.count('id="chapter-cues"'), 1)
                self.assertEqual(page.count('<audio '), 1)
                self.assertEqual(page.count('<h1'), 1)
                self.assertIn(f'rel="canonical" href="{BASE}{path}"', page)
                cue = page.split('id="chapter-cues"')[1].split('</nav>')[0]
                self.assertEqual([str(v) for v, _ in info['verses']], re.findall('href="#v([0-9]+)"', cue))
                for v, _ in info['verses']:
                    self.assertIn(f'id="v{v}" data-t=', page)
                blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
                audio, = [node for block in blocks for node in json.loads(block).get('@graph', []) if node.get('@type')=='AudioObject']
                self.assertIn('src="' + audio['contentUrl'] + '"', page)
                seconds = info['seconds']['BSB' if edition == 'bsb' else 'KJV']
                self.assertEqual(audio['duration'], 'PT%dM%dS' % divmod(seconds,60))
            for book in BOOK_LINKS:
                path = f'/{edition}/{book}/'
                page = Path('.'+path+'index.html').read_text()
                self.assertEqual(page, book_guide(path,page))
                self.assertEqual(page.count('<!--book-guide-->'),1)
                for ch, caption in BOOK_LINKS[book][1]:
                    self.assertIn(f'href="{path}{ch}/"',page)
                    self.assertIn(caption,page)
        for fn in [book_guide, audio_guide]:
            self.assertEqual(fn('/bsb/john/3/', 'untouched'), 'untouched')

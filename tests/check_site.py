from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import re, json, struct

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / 'docs'

APPROVED_EXTERNAL_HREFS = {
    'https://github.com/ethanmaxwellharris/hehe',
    'https://the-strength-guild.vercel.app/',
    'https://powerscale9000.vercel.app/',
    'https://iron-milestones.vercel.app/',
    'https://pokemon-archetype-quiz.vercel.app/',
    'https://gta-vi-daily-register-test-run-oct-29-r7la.pages.grok.bot/',
}

WORK_IMAGES = {
    'assets/img/work/stan-goblin-terminal-sample-desktop.webp': (1265, 900),
    'assets/img/work/stan-goblin-terminal-sample-phone.webp': (780, 1688),
    'assets/img/work/strength-guild-hall-sample-desktop.webp': (1600, 1414),
    'assets/img/work/powerscale-milestones-demo-desktop.webp': (1600, 1000),
    'assets/img/work/iron-milestones-codex-desktop.webp': (1600, 1000),
    'assets/img/work/pokemon-archetype-quiz-desktop.webp': (1600, 1000),
    'assets/img/work/pokemon-archetype-quiz-phone.webp': (780, 1688),
    'assets/img/work/gta-vi-daily-register-desktop.webp': (1402, 1672),
}

APPROVED_COPY = [
    '02 / Portfolio · Selected work',
    'Things we built',
    'because we wanted them.',
    'Most of what follows started as a personal itch: a lifting log that felt like a game, a guild roster, a terminal for pricing used game consoles. Some are open to anyone, some sit behind a login, and each one is labeled honestly.',
    'The Stan Goblin Terminal',
    "We don't chase the bag. We calculate its spread.",
    'Private, in use',
    'Shown with synthetic sample data. The live terminal is private.',
    'The Strength Guild',
    'Apprentice until the first meet. After that, the total decides.',
    'Private, invite-only',
    'Visit the sign-in page ↗',
    'PowerScale',
    'Turn every workout into a legendary attack.',
    'Open PowerScale ↗',
    'Iron Milestones',
    'The Codex of Iron: a grimoire of 142 achievements from the history of strength.',
    'Open Iron Milestones ↗',
    'Which Pokémon Are You?',
    'No favorite-color questions. Just real situations.',
    'Take the quiz ↗',
    'GTA VI Daily Register',
    'A daily zine of what GTA VI fans were talking about on X.',
    'Read the Register ↗',
    'These are independent projects and prototypes, not a list of commercial offerings. Screenshots marked as sample or demo data do not show real listings or real members.',
    'More to come',
    'The notebook',
    'stays open.',
    "Some of these are finished, some are still being tinkered with, and a few more are waiting their turn. That's roughly the plan.",
]


def webp_size(path):
    data = path.read_bytes()
    assert data[:4] == b'RIFF' and data[8:12] == b'WEBP', path
    offset = 12
    width = height = None
    chunks = []
    while offset + 8 <= len(data):
        tag = data[offset:offset + 4]
        size = struct.unpack('<I', data[offset + 4:offset + 8])[0]
        payload = data[offset + 8:offset + 8 + size]
        chunks.append(tag)
        if tag == b'VP8X' and len(payload) >= 10:
            width = 1 + int.from_bytes(payload[4:7], 'little')
            height = 1 + int.from_bytes(payload[7:10], 'little')
        elif tag == b'VP8 ' and len(payload) >= 10:
            width = struct.unpack('<H', payload[6:8])[0] & 0x3FFF
            height = struct.unpack('<H', payload[8:10])[0] & 0x3FFF
        elif tag == b'VP8L' and len(payload) >= 5:
            bits = struct.unpack('<I', payload[1:5])[0]
            width = (bits & 0x3FFF) + 1
            height = ((bits >> 14) & 0x3FFF) + 1
        offset += 8 + size + (size & 1)
    forbidden = {b'EXIF', b'XMP ', b'ICCP'}
    assert not (forbidden & set(chunks)), f'metadata in {path.name}: {chunks}'
    assert width and height, path
    return width, height, chunks


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.h1 = 0
        self.images = []
        self.scripts = 0
        self.nav_hrefs = []
        self._in_nav = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'h1':
            self.h1 += 1
        if tag == 'script':
            self.scripts += 1
        if tag == 'nav':
            self._in_nav = True
        if tag == 'a' and self._in_nav and 'href' in a:
            self.nav_hrefs.append(a['href'])
        if 'id' in a:
            assert a['id'] not in self.ids, 'Duplicate id'
            self.ids.add(a['id'])
        self.links.extend((tag, k, a[k]) for k in ('href', 'src') if k in a)
        if tag == 'img':
            self.images.append(a)

    def handle_endtag(self, tag):
        if tag == 'nav':
            self._in_nav = False


html = (WEB / 'index.html').read_text()
p = Page()
p.feed(html)
assert p.h1 == 1
assert p.scripts == 0, 'JavaScript is not allowed'
assert p.nav_hrefs == ['#about', '#portfolio', '#endeavors'], p.nav_hrefs
for required_id in ('about', 'portfolio', 'endeavors', 'selected-work', 'selected-work-title', 'close-title'):
    assert required_id in p.ids, required_id

for tag, attr, link in p.links:
    if (tag, attr) == ('a', 'href') and link in APPROVED_EXTERNAL_HREFS:
        continue
    u = urlsplit(link)
    assert not u.scheme and not u.netloc and not link.startswith('/'), link
    if u.path:
        assert (WEB / u.path).exists(), link
    if u.fragment:
        assert u.fragment in p.ids, link

for css in WEB.rglob('*.css'):
    for url in re.findall(r'url\([\'\"]?([^\)\'\"]+)', css.read_text()):
        assert (css.parent / url).exists(), url

assert (WEB / '.nojekyll').exists()
tokens = json.loads((ROOT / 'design-tokens.reference.json').read_text())
for key, value in tokens['colors'].items():
    assert f'--{key}: {value}' in (WEB / 'assets/css/tokens.css').read_text()

# Existing founding sections remain present.
for marker in (
    'Curiosity,<br>incorporated.',
    'Three ways of working.',
    'An open notebook.',
    'HEHE / DIGITAL EDITION 001',
    'id="work-001"',
    'id="work-005"',
):
    assert marker in html, marker

for snippet in APPROVED_COPY:
    assert snippet in html, snippet

assert 'noindex' not in html
assert 'Mockup' not in html
assert 'PORTFOLIO DRAFT' not in html
assert 'LLC' not in html
assert '<script' not in html.lower()

portfolio_at = html.index('id="portfolio"')
selected_at = html.index('id="selected-work"')
close_at = html.index('class="work-close"')
endeavors_at = html.index('id="endeavors"')
pillars_at = html.index('class="pillars"')
assert portfolio_at < pillars_at < selected_at < close_at < endeavors_at

seen = set()
total_bytes = 0
for img in p.images:
    src = img.get('src', '')
    assert src in WORK_IMAGES, src
    assert img.get('alt'), src
    assert img.get('loading') == 'lazy', src
    width, height = int(img['width']), int(img['height'])
    path = WEB / src
    assert path.exists(), src
    actual_w, actual_h, _ = webp_size(path)
    assert (width, height) == (actual_w, actual_h) == WORK_IMAGES[src], (src, width, height, actual_w, actual_h)
    seen.add(src)
    total_bytes += path.stat().st_size

assert seen == set(WORK_IMAGES), seen
assert total_bytes < 1_500_000, total_bytes
assert not list(WEB.rglob('*.png')), 'original PNG screenshots must not be committed'
assert not (ROOT / 'mockup.html').exists()
assert 'noindex' not in (WEB / 'index.html').read_text()

print('PASS: local links, approved repository and project links, anchors, one H1, asset references, palette, .nojekyll')
print(f'PASS: {len(WORK_IMAGES)} lazy-loaded work images with matching dimensions, stripped metadata, {total_bytes} bytes total')

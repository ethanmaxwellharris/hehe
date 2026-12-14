from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import re,json
ROOT=Path(__file__).resolve().parents[1]; WEB=ROOT/'docs'
class Page(HTMLParser):
    def __init__(self): super().__init__(); self.ids=set(); self.links=[]; self.h1=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='h1': self.h1+=1
        if 'id' in a:
            assert a['id'] not in self.ids, 'Duplicate id';self.ids.add(a['id'])
        self.links.extend((tag,k,a[k]) for k in ('href','src') if k in a)
p=Page();p.feed((WEB/'index.html').read_text());assert p.h1==1
for tag,attr,link in p.links:
    # The public source link is intentional; external assets are still disallowed.
    if (tag,attr,link)==('a','href','https://github.com/ethanmaxwellharris/hehe'):
        continue
    u=urlsplit(link);assert not u.scheme and not u.netloc and not link.startswith('/'),link
    if u.path: assert (WEB/u.path).exists(),link
    if u.fragment: assert u.fragment in p.ids,link
for css in WEB.rglob('*.css'):
    for url in re.findall(r'url\([\'\"]?([^\)\'\"]+)',css.read_text()):assert (css.parent/url).exists(),url
assert (WEB/'.nojekyll').exists()
tokens=json.loads((ROOT/'design-tokens.reference.json').read_text())
for key,value in tokens['colors'].items():assert f'--{key}: {value}' in (WEB/'assets/css/tokens.css').read_text()
print('PASS: local links, approved repository link, anchors, one H1, asset references, palette, .nojekyll')

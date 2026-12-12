"""Crawl the generated site offline, with no external packages or JavaScript."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, parse_qs
from xml.etree import ElementTree
import json
from pages import SITE, ROOT, VERIFY


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, name, attrs):
        self.tags.append((name, dict(attrs)))

    def values(self, name):
        return [v for k, v in self.tags if k == name]


def main():
    urls = [el.text for el in ElementTree.parse(ROOT/'sitemap.xml').iterfind('.//{*}loc')]
    unique = {key: set() for key in ('title','description','og:image','og:title')}
    reachable = {SITE}
    links = {}
    for url in urls:
        assert url.startswith(SITE) and url.endswith('/'), url
        path = ROOT/url.removeprefix(SITE)/'index.html'
        data = path.read_text(encoding="utf-8")
        doc = Document(path)
        assert len(doc.values('h1')) == 1, url
        assert [x['href'] for x in doc.values('link') if x['rel']=='canonical'] == [url]
        meta = {x.get('property',x.get('name')):x.get('content') for x in doc.values('meta')}
        meta['title'] = data.split('<title>')[1].split('</title>')[0]
        if url==SITE:
            assert meta['google-site-verification']==VERIFY
        for key, seen in unique.items():
            assert meta[key] and meta[key] not in seen, (url,key,meta[key])
            seen.add(meta[key])
        assert meta['og:url']==url and meta['og:title'].endswith('?')
        assert meta['twitter:card']=='summary_large_image'
        assert meta['og:image'].startswith(SITE) and (ROOT/meta['og:image'].removeprefix(SITE)).is_file()
        graph=json.loads(data.split('<script type="application/ld+json">')[1].split('</script>')[0])
        assert graph['@graph']
        links[url]=set()
        shares=[]
        for tag,attrs in doc.tags:
            target=attrs.get('href') or attrs.get('src')
            if not target:
                continue
            full=urljoin(url,target)
            if full.startswith('https://wa.me/'):
                shares.extend(parse_qs(urlsplit(full).query)['text'])
            if full.startswith(SITE):
                clean=full.split('?')[0].split('#')[0]
                if clean.endswith('/'):
                    assert clean in urls, (url,clean)
                    links[url].add(clean)
                else:
                    assert (ROOT/clean.removeprefix(SITE)).is_file(),(url,clean)
        assert shares==[meta['og:title']+' '+url],url
    while True:
        new=reachable.union(*(links[u] for u in reachable))
        if new==reachable:
            break
        reachable=new
    assert len(reachable)==len(urls),set(urls)-reachable
    print(f'{len(urls)} distinct pages reachable from the homepage without JS. Metadata and share links OK.')


if __name__=='__main__':
    main()

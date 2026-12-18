"""Validate the files delivered to readers, not just the dependency graph."""
from functools import lru_cache
from html.parser import HTMLParser
import posixpath
import re
from urllib.parse import urlsplit
from model import portable_name, require


class ReaderAssets(HTMLParser):
    """Check automatically loaded resources, not links to cited papers."""
    def __init__(self, entry):
        super().__init__()
        self.folder = entry.parent.resolve()
        self.assets = {p.relative_to(self.folder).as_posix() for p in (self.folder/'assets').rglob('*')
                       if p.is_file() and not p.is_symlink()}
        self.check_file(entry)

    def check_url(self, source, url):
        url = url.strip()
        if url.startswith(('#', 'data:')):
            return
        parts = urlsplit(url)
        subdir = source.resolve().relative_to(self.folder).as_posix()
        dest = posixpath.normpath(posixpath.join(subdir, parts.path))
        require(not parts.scheme and not parts.netloc and '\\' not in url
                and dest in self.assets and (self.folder/dest).resolve().is_relative_to(self.folder/'assets'),
                'Missing or nonlocal reader asset: ' + url)

    def handle_starttag(self, tag, attrs):
        require(tag != 'base', 'Use relative reader paths')
        for key, value in attrs:
            if key == 'src' or (key == 'href' and tag != 'a'):
                self.check_url(self.folder, value or '')

    def check_file(self, path):
        text = path.read_text(encoding='utf-8')
        require(not re.search(r'file:/|\bfetch\s*\(|\bXMLHttpRequest\b', text, re.I),
                'Nonportable reader: ' + path.name)
        if path.suffix == '.html':
            self.feed(text)
            self.close()
        if path.suffix in {'.css', '.html'}:
            for url in re.findall(r'''(?:url\(\s*|@import\s+)["']?([^\s"')]+)''', text, re.I):
                self.check_url(path.parent, url)


@lru_cache(None)
def heading_ids(p):
    text = p.read_text(encoding='utf-8')
    headings = {re.sub(r'[^\w -]','',s.lower()).replace(' ','-')
                for s in re.findall('^#+ (.+)$',text,re.M)}
    return headings | set(re.findall(r'^<a name="([a-z0-9-]+)"></a>$',text,re.M))


BILINGUAL = {'README.md', 'RESULTS.md', 'docs/READING-GUIDE.md',
             'docs/IDENTIFIERS-AND-DEPENDENCIES.md', 'docs/OPEN-CASES.md', 'docs/REFERENCES.md'}
CHINESE = {name.removesuffix('.md')+'.zh-CN.md' for name in BILINGUAL}


def check_files(root, allowed):
    count = 0
    heading_ids.cache_clear()
    reader = ReaderAssets(root/'reader/index.html')
    # Compare URL spellings against directory entries, not a case-insensitive
    # filesystem. A link that works locally must work in a Linux checkout too.
    files = {}
    seen = set()
    for p in root.rglob('*'):
        if any(i in ('.git','__pycache__') for i in p.relative_to(root).parts):
            continue
        rel = p.relative_to(root).as_posix()
        require(not p.is_symlink(), 'Symlink not supported '+rel)
        require(portable_name(p.name) and rel.casefold() not in seen, 'Nonportable path '+rel)
        seen.add(rel.casefold())
        if p.is_file():
            files[rel] = p
    for rel, p in files.items():
        asset = rel.startswith('reader/assets/') and p.suffix in {'.js', '.css', '.svg'}
        if asset:
            reader.check_file(p)
        require(asset or rel in allowed or rel in BILINGUAL or rel in CHINESE or rel in {
            '.gitattributes', '.gitignore', '.github/workflows/catalogue.yml',
            'tools/miri.py', 'tools/test_catalogue.py', 'tools/test_reader.cjs', 'tools/zh-CN.json',
            'tools/catalogue.py', 'tools/model.py', 'tools/msc.py', 'tools/render.py', 'tools/checks.py',
            'tools/merge_ids.py', 'tools/render_math.cjs',
            'reader/index.html',
            'LICENSE'
        },
                'Unexpected repository file '+rel)
        if p.suffix == '.pdf':
            with p.open('rb') as f:
                require(f.read(5) == b'%PDF-', 'Invalid PDF header: ' + rel)
            continue
        s = p.read_text(encoding='utf-8')
        if rel in BILINGUAL:
            switch = '[\u7b80\u4f53\u4e2d\u6587]('+p.stem+'.zh-CN.md)'
            require(switch in s, 'Missing translation link: '+rel)
            s = s.replace(switch, '[Chinese]('+p.stem+'.zh-CN.md)')
        if rel in CHINESE:
            require('[English]('+p.name.replace('.zh-CN.md', '.md')+')' in s, 'Missing English link: '+rel)
        elif rel != 'tools/zh-CN.json':
            require(not re.search(r'[\u3400-\u9fff]',s), 'Non-English content in ' + str(p))
        if p.suffix != '.md':
            continue
        s = re.sub(r'(\${1,2})[^$]*?\1','',s)
        for url in re.findall(r'\]\(([^)\s]+)\)',s):
            if url.startswith('https://'):
                continue
            path, _, frag = url.partition('#')
            target = posixpath.normpath(posixpath.join(posixpath.dirname(rel), path)) if path else rel
            require(target in files and files[target].resolve().is_relative_to(root), rel+' broken target '+url)
            q = files[target]
            if frag and q.suffix == '.md':
                require(frag in heading_ids(q), str(p)+' broken anchor '+url)
            count += 1
    return count

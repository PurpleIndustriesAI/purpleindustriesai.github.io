"""Static release checks. Use the standard library only."""
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as xml
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "docs"
files = [SITE/"index.html",ROOT/"INDEX.md"]
before = [p.read_bytes() for p in files]
subprocess.run([sys.executable,str(ROOT/"scripts/build.py")],check=True)
assert before == [p.read_bytes() for p in files], "Regenerate both indexes and review"
records = json.loads((SITE/"projects.json").read_text())
categories = {r["category"] for r in records}
assert categories == {"AI tools","Automation","Learning","Websites"}
assert all(len(r["tags"]) == 2 and re.fullmatch("PI[0-9]+",r["id"]) for r in records)
domains = {urlsplit(r["url"]).netloc for r in records} | {"purpleindustriesai.github.io"}
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.cards = set(), [], []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            assert a["id"] not in self.ids
            self.ids.add(a["id"])
        if "data-id" in a:
            self.cards.append((a["data-id"],a["href"]))
        assert all(not k.startswith("on") for k in a)
        if tag == "img":
            assert "alt" in a
        for key in ("href","src"):
            if key in a:
                self.links.append(a[key])
        if tag in {"img","script","link"} and a.get("rel") != "canonical":
            assert not urlsplit(a.get("src",a.get("href",""))).netloc
for filename in ("index.html","404.html"):
    doc = Page()
    contents = (SITE/filename).read_text()
    doc.feed(contents)
    assert "@@" not in contents
    if filename == "index.html":
        assert doc.cards == [(r["id"],r["url"]) for r in records]
    for link in doc.links:
        dest = urlsplit(link)
        if dest.netloc:
            assert dest.scheme == "https" and dest.netloc in domains
        elif dest.path and dest.path != "/":
            assert (SITE/dest.path.lstrip("/")).is_file(),link
        elif dest.fragment:
            assert dest.fragment in doc.ids or (filename == "404.html" and dest.fragment=="projects")
css = SITE/"assets/site.css"
for url in re.findall(r"url\(([^)]+)\)",css.read_text()):
    assert (css.parent/url).is_file()
xml.parse(SITE/"sitemap.xml")

assert (SITE/"index.html").read_text().count('src="assets/purple-logo-dark.png"') == 1
for filename in ["purple-logo-dark.png","favicon-32.png","apple-touch-icon.png","og-image.png"]:
    assert (SITE/"assets"/filename).read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
for file in SITE.rglob("*"):
    if not file.is_file() or file.suffix in {".png",".woff"}:
        continue
    t = file.read_text()
    assert not re.search(r"[\w.+-]+@[\w.-]+\.[a-z]{2,}|(?<![\d.])(?:\+?1[ .-]?)?\(?[2-9]\d{2}\)?[ .-]?[2-9]\d{2}[ .-]?\d{4}(?![\d.])|/Users/|/home/|linkedin\.com/in/|tel:|mailto:",t,re.I),file
print(f"PASS: {len(records)} project IDs and destinations, {len(categories)} categories, indexes, assets, links and content checks")

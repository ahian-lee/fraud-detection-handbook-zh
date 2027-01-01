"""Verify generated book pages and local links offline."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
from bs4 import BeautifulSoup
from functools import lru_cache
import re

root = Path("_build/html").resolve()
pages = [root/(s+".html") for s in re.findall(r"^(?:root:|\s*- file:)\s*(\S+)",Path("_toc.yml").read_text("utf8"),re.M)]
@lru_cache(None)
def parse(p):
    return BeautifulSoup(p.read_text("utf8"),"html.parser")

errors=set()
checked=0
assert len(pages)==40 and (root/"index.html").is_file()
for page in pages:
    doc=parse(page)
    assert doc.find("h1"),page
    for node in doc.select("a[href], img[src]"):
        link=node.get("href",node.get("src"))
        url=urlsplit(link)
        if url.netloc or url.scheme:continue
        dest=(page.parent/unquote(url.path)).resolve() if url.path else page
        if dest.is_dir():dest=dest/"index.html"
        if not dest.is_file():
            errors.add((page.name,link))
        elif dest.suffix==".html" and url.fragment and not parse(dest).find(id=unquote(url.fragment)):
            errors.add((page.name,link))
        checked+=1
for err in sorted(errors):print(err)
print(len(pages),"HTML pages,",checked,"local references,",len(errors),"unresolved")
raise SystemExit(bool(errors))

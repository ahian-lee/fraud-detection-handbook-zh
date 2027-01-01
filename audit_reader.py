"""Check rendered book links, citation labels, and source invariants."""
from collections import Counter
from pathlib import Path
from bs4 import BeautifulSoup
import json, re, sys
from verify_translation import signatures
assert signatures()==json.loads(Path("review-baseline.json").read_text("utf8"))

errors = []
review = []
toc = Path("_toc.yml").read_text("utf8")
files = lambda s: re.findall(r"^(?:root:|\s*- file:)\s*(\S+)",s,re.M)
assert len(files(toc))==40
for i,p in enumerate(files(toc)):
    f=next(Path(p+ext) for ext in [".md",".ipynb"] if Path(p+ext).exists())
    md=Path(f"reader/{i:02}.md").read_text("utf8")
    if not re.search("^# .*?[一-鿿]",md,re.M):
        review.append(f"{i} heading pending")
    html=BeautifulSoup(Path("_build/html/"+p+".html").read_text("utf8"),"html.parser")
    labels=Counter(a.get_text().strip() for a in html.select("span.bibtex-citation a"))
    seen=Counter(re.findall(r"\[([^\[\]\n]+)\]\(39.md#bib-",md))
    if labels!=seen:
        errors.append(f"{i} citation labels: {labels-seen}, {seen-labels}")
for f in [*Path(".").glob("*.md"),*Path("reader").glob("*.md"),*Path("examples").glob("*.md")]:
    text = re.sub(r'^`{3,}[^\n]*\n.*?^`{3,}\s*$',"",f.read_text("utf8"),flags=re.M|re.S)
    for link in re.findall(r'\]\(([^)\n]+)\)',text):
        if link.startswith(("http:","https:","mailto:")):continue
        file,_,anchor=link.partition("#")
        dst=f.parent/file if file else f
        if not dst.exists() or (anchor and f'name="{anchor}"' not in dst.read_text("utf8")):
            errors.append(f"{f}: broken {link}")
print("Failures",len(errors),"review items",len(review))
for line in errors+review:print(line)
sys.exit(bool(errors))


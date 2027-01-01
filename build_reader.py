"""Build GitHub Markdown from the book sources after jupyter-book build ."""
import base64
import json
import re
from pathlib import Path
from bs4 import BeautifulSoup
from pybtex.database import parse_file
import yaml

out = Path("reader")
(out / "assets").mkdir(parents=True, exist_ok=True)
toc = yaml.safe_load(Path("_toc.yml").read_text("utf8"))
paths = [toc["root"]] + [p["file"].strip() for part in toc["parts"] for p in part["chapters"]]
assert len(paths) == len(set(paths)) == 40
pages, titles, anchors, refs = [], {}, {}, {}
join = lambda x: "".join(x)
label = r"(?m)^\s*\(([\w.-]+)\)=\s*$"
for i, path in enumerate(paths):
    src = next(Path(path+s) for s in (".md", ".ipynb") if Path(path+s).exists())
    raw = src.read_text("utf8")
    cells = json.loads(raw)["cells"] if src.suffix == ".ipynb" else [dict(cell_type="markdown",source=raw)]
    body = "\n".join(join(c["source"]) for c in cells if c["cell_type"]=="markdown")
    titles[i] = re.search(r"^#\s+(.+)", body, re.M)[1].strip()
    for key in re.findall(label,body):
        anchors[key.lower()] = f"{i:02}.md#{key.lower()}"
    pages.append((src,cells))

# Sphinx assigns numeric IDs in BibTeX order. The heading language changes the first ID.
keys = list(parse_file("references.bib").entries)
html = Path("_build/html/Chapter_References/bibliography.html").read_text("utf8")
bib = []
entries = BeautifulSoup(html,"html.parser").select("div.citation")
cited = {k.strip().lower() for _, cells in pages for c in cells if c["cell_type"]=="markdown"
         for group in re.findall(r"\{cite\}`([^`]+)`",join(c["source"])) for k in group.split(",")}
positions = {i for i,key in enumerate(keys) if key.lower() in cited}
ids = {int(e["id"][2:]) for e in entries}
offset = min(ids)-min(positions)
assert {i-offset for i in ids}==positions, "rebuild the HTML bibliography before exporting"
for tag in entries:
    key = keys[int(tag["id"][2:])-offset]
    name = tag.select_one(".label").get_text().strip("[]")
    refs[key.lower()] = f"[{name}](39.md#bib-{key.lower()})"
    for a in tag.p.select('a[href]'):
        a.replace_with("["+a.get_text()+"]("+a["href"]+")")
    bib.append(f'<a name="bib-{key.lower()}"></a>\n\n**[{name}]** '+tag.p.get_text()+f'  \n`{key}`')
def cite(m):
    return "〔"+"，".join(refs[k.strip().lower()] for k in m[1].split(","))+"〕"
def prose(s,src):
    s = re.sub(r"\[([^\]]+)\]\(IR=0.05/0.95 *\)",r"\1 ($IR=0.05/0.95$)",s)
    s = re.sub(label,lambda m:f'\n\n<a name="{m[1].lower()}"></a>\n\n',s)
    s = re.sub(r"\{cite\}`([^`]+)`",cite,s)
    s = re.sub(r"\{ref\}`([^`]+)`",lambda m:f'[{titles[int(anchors[m[1].lower()][:2])]}]({anchors[m[1].lower()]})',s)
    def link(m):
        key = m[1]
        if re.match(r"\d\d\.md#",key) or key.startswith(("http:", "https:", "#", "mailto:")):
            return m[0]
        if key.startswith("IR="):
            return "](#ir)"
        if key.lower() in anchors:
            return "]("+anchors[key.lower()]+")"
        img = src.parent/key
        assert img.exists(), img
        return "](../"+img.as_posix()+")"
    s = re.sub(r"\]\(([^)\n]*)\)",link,s)
    s = re.sub(r'```\{bibliography\}\s*```',lambda m:"\n\n".join(bib),s)
    s = re.sub(r'```\{(note|warning|div)\}[^\n]*\n(.*?)```',lambda m:{"note":"**说明**","warning":"**注意**","div":""}[m[1]]+'\n\n'+m[2],s,flags=re.S)
    s = re.sub(r'</?div[^>]*>',"",s)
    return s.strip()

def fence(s,lang=""):
    edge = "`"*max([3]+[len(a)+1 for a in re.findall("`+",s)])
    return edge+lang+"\n"+s.rstrip("\n")+"\n"+edge

def output(o,stem):
    d = o.get("data",{})
    for typ,ext in [("image/png","png"),("image/svg+xml","svg")]:
        if typ in d:
            pic = out/"assets"/(stem+"."+ext)
            data = join(d[typ])
            pic.write_bytes(base64.b64decode(data) if ext=="png" else data.encode())
            return f"![原书图表 {stem}]({pic.relative_to(out).as_posix()})"
    t = join(d.get("text/plain",o.get("text",o.get("traceback",[]))))
    if t.strip():
        return "<details>\n<summary>查看原始输出</summary>\n\n"+fence(t)+"\n\n</details>"

def nav(i):
    return f"[{titles[i]}]({i:02}.md)"
for i,(src,cells) in enumerate(pages):
    links = ["[全书目录](README.md)",f"[{'Notebook' if src.suffix=='.ipynb' else 'MyST'} 源文件](../{src.as_posix()})"]
    if i: links.insert(0,"上一节 "+nav(i-1))
    if i+1<len(pages): links.append("下一节 "+nav(i+1))
    menu = " · ".join(links)
    blocks = [menu]
    for j,c in enumerate(cells):
        s = join(c["source"])
        if c["cell_type"]=="markdown":
            blocks.append(prose(s,src))
        else:
            if s.strip(): blocks.append(fence(s,"python"))
            for k,o in enumerate(c.get("outputs",[])):
                blocks.append(output(o,f"{i:02}-{j}-{k}"))
    blocks.append(menu)
    (out/f"{i:02}.md").write_text("\n\n".join(filter(None,blocks))+"\n","utf8")
index = ["# 信用卡欺诈检测中的可复现机器学习","[项目说明与许可](../README.md) · "+nav(0)]
i=0
for part in toc["parts"]:
    index.append("## "+part["caption"])
    for p in part["chapters"]:
        i+=1
        index.append("- "+nav(i))
index.extend(["## 译者补充","[现代风控扩展篇 A　交易图](../examples/graph.md) · [现代风控扩展篇 B　研判助手](../examples/llm.md)"])
(out/"README.md").write_text("\n\n".join(index)+"\n","utf8")
print(len(pages),"pages,",len(refs),"references,",len(anchors),"anchors")



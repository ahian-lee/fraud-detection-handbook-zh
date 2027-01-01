"""Verify the standalone review snapshot without needing upstream Git history."""
from pathlib import Path
from hashlib import sha256
import json, re

ROOT=Path(__file__).resolve().parent

def source_text(value):
    return "".join(value)

def files():
    for stem in re.findall(r"^(?:root:|\s*- file:)\s*(\S+)",(ROOT/"_toc.yml").read_text("utf8"),re.M):
        yield next(ROOT/(stem+ext) for ext in [".md",".ipynb"] if (ROOT/(stem+ext)).exists())

def digest(obj):
    return sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def signatures():
    records={}
    for p in files():
        raw=p.read_text("utf8")
        if p.suffix==".ipynb":
            obj=json.loads(raw)
            md=["".join(c.pop("source")) for c in obj["cells"] if c["cell_type"]=="markdown"]
        else:
            obj,md=None,[raw]
        records[p.relative_to(ROOT).as_posix()]=[digest(obj),digest(md)]
    return records

if __name__=="__main__":
    baseline=json.loads((ROOT/"review-baseline.json").read_text("utf8"))
    now=signatures()
    assert len(now)==40 and list(now)==list(baseline)
    for name,values in now.items():
        assert values==baseline[name],name
    print("40 source pages match the reviewed release snapshot.")

"""Validate wire identifiers and generate bilingual reference pages."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs"
LEVELS = {"unknown", "hypothesis", "observed", "verified", "confirmed"}
REPO = "https://github.com/ShioUmiusi/WRPL-Protocol"


def validate(path):
    d = json.loads(path.read_text(encoding="utf8"))
    key = d["id"]
    if key != path.stem or not re.fullmatch(r"(mpi[.]0x[A-F0-9]{4}|ecs[.]event[.]0x[A-F0-9]{8})", key):
        raise ValueError(path)
    if set(d) != set("id name title layout semantics scope envelope fields notes sources".split()):
        raise ValueError(f"Unexpected definition keys in {key}")
    if {d["layout"], d["semantics"]} - LEVELS or not d["sources"]:
        raise ValueError(key)
    if not d["fields"] or len({f[0] for f in d["fields"]}) != len(d["fields"]):
        raise ValueError(f"Missing or duplicate fields in {key}")
    if key.startswith("ecs.event.") and d["name"]:
        h = 2166136261
        for b in d["name"].encode():
            h = (h ^ b) * 16777619 & 0xffffffff
        if h != int(key.split(".")[-1], 16):
            raise ValueError(f"Event name mismatch in {key}")
    return d


def render(wiki=False):
    pages = {}
    index = ["# WRPL Protocol Reference / 回放协议参考", "",
             f"[Repository / 主仓库]({REPO}) · [Contribute / 贡献]({REPO}/blob/main/CONTRIBUTING.md)", "",
             "Layout and semantics are rated independently. / 结构与功能分别评级。", "",
             "| ID | Definition / 定义 | Layout / 结构 | Meaning / 语义 |", "|---|---|---|---|"]
    for path in sorted((ROOT / "definitions").glob("*.json")):
        d = validate(path)
        k = d["id"]
        link = k if wiki else k + ".md"
        index.append(f"| [{k}]({link}) | {d['title']} | {d['layout']} | {d['semantics']} |")
        lines = [f"# {k} · {d['title']}", "", d["name"] or "Unknown / 未知", "",
                 d["envelope"], "", d["scope"], "",
                 f"Layout / 结构 **{d['layout']}** · Meaning / 语义 **{d['semantics']}**", "",
                 "| Field / 字段 | Encoding / 编码 | Meaning / 含义 |", "|---|---|---|"]
        for name, encoding, note in d["fields"]:
            lines.append(f"| {name} | {encoding} | {note} |")
        lines += ["", *d["notes"], "", "## Sources / 来源", ""]
        lines += [f"- [{url.split('/')[-1]}]({url})" for url in d["sources"]]
        pages[k] = lines
    if not pages:
        raise ValueError("Empty catalog")
    pages["Home"] = index
    return {k + ".md": "\n".join(v) + "\n" for k, v in pages.items()}


if __name__ == "__main__":
    pages = render("--wiki" in sys.argv)
    folder = ROOT / "wiki-out" if "--wiki" in sys.argv else OUTPUT
    if "--check" in sys.argv:
        if {p.name: p.read_text(encoding="utf8") for p in folder.glob("*.md")} != pages:
            sys.exit("Stale pages")
    else:
        folder.mkdir(exist_ok=True)
        for name, body in pages.items():
            (folder / name).write_text(body, encoding="utf8")
    print(f"{len(pages)} pages OK")

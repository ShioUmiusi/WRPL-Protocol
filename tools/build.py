"""Validate wire identifiers and generate bilingual reference pages."""
import json
import re
import sys
from catalog import catalog
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "src/content/docs"
LEVELS = {"unknown", "hypothesis", "observed", "verified", "confirmed"}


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

def render(entry, locale):
    zh = locale == "zh-cn"

    def translate(value):
        parts = value.split(" / ", 1)
        return parts[-1] if zh else parts[0]

    code = entry["id"].split(".")[-1]
    title = f"{code} · {translate(entry['title'])}"
    lines = ["---", "title: " + json.dumps(title, ensure_ascii=False), "---", ""]
    if entry["name"]:
        lines += [f"`{entry['name']}`", ""]
    lines += [translate(entry["envelope"]), "",
              ("结构 / 语义" if zh else "Layout / semantics") +
              f" · **{entry['layout']}** / **{entry['semantics']}**", "",
              "## 字段" if zh else "## Fields", "",
              "| 字段 | 编码 | 含义 |" if zh else "| Field | Encoding | Meaning |",
              "|---|---|---|"]
    for name, encoding, note in entry["fields"]:
        lines.append(f"| `{name}` | `{encoding}` | {translate(note)} |")
    lines += ["", "## 读取说明" if zh else "## Decoding notes", ""]
    for note in entry["notes"]:
        lines += [translate(note), ""]
    lines += ["## 来源" if zh else "## Sources", ""]
    for url in entry["sources"]:
        if url.startswith("https://"):
            lines.append(f"- [{url.split('/')[-1]}]({url})")
        else:
            lines.append(f"- {url}")
    return "\n".join(lines) + "\n"


def build():
    entries = [validate(p) for p in sorted((ROOT / "definitions").glob("*.0x*.json"))]
    if not entries:
        raise ValueError("Empty catalog")
    for locale in ("en", "zh-cn"):
        folder = OUTPUT / locale / "reference"
        pages = {d["id"].lower().replace(".", "-") + ".md": render(d, locale)
                 for d in entries}
        pages.update(catalog(ROOT, locale))
        current = {p.name: p.read_text(encoding="utf8") for p in folder.glob("*.md")}
        if "--check" in sys.argv:
            if current != pages:
                sys.exit(f"Stale pages in {locale}")
            continue
        folder.mkdir(exist_ok=True, parents=True)
        for name in current.keys() - pages.keys():
            if re.fullmatch(r"(ecs-event|mpi)-0x[a-f0-9]+[.]md", name):
                (folder / name).unlink()
        for name, content in pages.items():
            if current.get(name) != content:
                (folder / name).write_text(content, encoding="utf8")
    print(f"{len(entries)} definitions validated")


if __name__ == "__main__":
    build()

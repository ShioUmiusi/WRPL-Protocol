from pathlib import Path
import json
import re

GROUPS = {
    "combat": ("Combat", "战斗与命中"),
    "damage": ("Damage", "毁伤"),
    "unit": ("Unit state", "单位状态"),
    "logistics": ("Logistics", "装填与后勤"),
    "mission": ("Mission", "任务与结算"),
    "replay": ("Replay", "回放与复制"),
    "unknown": ("Unresolved messages", "功能待核"),
}
STATUS = {"associated": ("Associated", "已关联"), "hypothesis": ("Hypothesis", "推测"),
          "unknown": ("Unknown", "未知")}


def catalog(root, locale):
    folder = root / "definitions"
    entries = json.loads((folder / "mpi-index.json").read_text(encoding="utf-8-sig"))
    meanings = json.loads((folder / "mpi-consumers.json").read_text(encoding="utf-8"))
    arguments = json.loads((folder / "mpi-arguments.json").read_text(encoding="utf-8"))
    members = json.loads((folder / "mpi-members.json").read_text(encoding="utf-8"))
    if members.keys() & (arguments.keys() | meanings.keys()):
        raise ValueError("Conflicting MPI member evidence")
    meanings.update(members)
    if meanings.keys() & arguments.keys():
        raise ValueError("Conflicting MPI overlays")
    meanings.update(arguments)
    entries = [{**e, **meanings.get(e["code"], {})} for e in entries]
    layouts = json.loads((folder / "mpi-layouts.json").read_text())
    codes = {e["code"] for e in entries}
    if len(codes) != len(entries) or layouts.keys() - codes:
        raise ValueError("Duplicate or orphan MPI identifiers")
    zh = locale == "zh-cn"

    def tr(en, cn):
        return cn if zh else en

    def page(title):
        return ["---", f"title: {title}", "---", ""]

    index = page(tr("MPI index", "MPI 编号索引"))
    index += [tr("Select an opcode for its layout. Aliases are community labels. Status describes the association. Audit shows whether the function passed review.",
                 "点击编号查看布局。英文别名沿用社区称呼。状态表示功能关联的证据等级，功能审计列表示该解释是否已通过复核。"),
              "", tr("| Opcode | Alias | Group | Status | Audit |", "| 编号 | 别名 | 分类 | 状态 | 功能审计 |"),
              "|---|---|---|---|---|"]
    sections = {}
    for group, titles in GROUPS.items():
        sections[group] = page(tr(*titles)) + [
            tr("Field numbers are mask bit positions. Widths are in bits. Alternatives describe observed layouts. Read the mask and width table for each record.",
               "字段号对应掩码位号。宽度以位为单位，列出已核对的布局。解码时按每条消息的掩码和位宽表读取。"),
            "", tr("[All opcodes](../mpi-index/) · [Encoding](../../mpi/encoding/)", "[全部编号](../mpi-index/) · [编码规则](../../mpi/encoding/)"), ""]
    for entry in sorted(entries, key=lambda e: e["code"]):
        code = entry["code"]
        if not re.fullmatch("[DF][A-F0-9]{3}", code) or type(entry["audited"]) is not bool:
            raise ValueError(code)
        group = entry["group"]
        status = tr(*STATUS[entry["status"]])
        alias = entry["alias"] or "—"
        audit = tr("Yes", "是") if entry["audited"] else tr("Pending", "待核")
        index.append(f"| [0x{code}](../mpi-{group}/#0x{code.lower()}) | {alias} | {tr(*GROUPS[group])} | {status} | {audit} |")
        lines = sections[group]
        lines += [f"## 0x{code}", "", f"**{status}** · {alias}", "", entry["zh" if zh else "en"], ""]
        layout = layouts.get(code, {})
        if code in meanings:
            page_id = "arguments" if code in arguments else "consumers"
            if code in members:
                page_id = "members"
            lines += [entry["detailZh" if zh else "detailEn"], "",
                      tr(f"[Consumer evidence](../../mpi/{page_id}/)", f"[业务消费者证据](../../mpi/{page_id}/)"), ""]
        if layout.get("kind") == "table":
            widths = []
            for field in layout["fields"]:
                values = field["widths"]
                value = tr("variable", "变长") if values == "variable" else "/".join(map(str, values))
                optional = "?" if field["optional"] else ""
                widths.append(f"{field['field']}{optional} → {value}")
            lines += [tr("Field → bits", "字段 → 位宽") + " · " + " · ".join(f"`{w}`" for w in widths), ""]
            if any(f["optional"] for f in layout["fields"]):
                lines += [tr("? marks conditional fields.", "? 表示字段按掩码出现。"), ""]
        elif layout.get("kind") == "counted":
            formula = f"{layout['prefixBytes']} + {layout['strideBytes']} × ({layout['count']})"
            lines += [tr("Body bytes", "正文字节数") + f" · `{formula}`", ""]
        elif layout.get("kind") in {"reflection", "bitstream", "creation"}:
            lines += [tr("[Body framing](../../framing/)", "[正文分帧规则](../../framing/)"), ""]
        if layout.get("version") == 101431:
            lines += [tr("[Version 101431 · decoding](../../versions/)", "[版本 101431 · 解码规则](../../versions/)"), ""]
        if layout.get("kind") == "physics":
            lengths = " / ".join(map(str, layout["validBits"]))
            lines += [tr("[Physics layout](../../reconstruction/objects/)", "[物理状态布局](../../reconstruction/objects/)") + f" · {lengths} bit", ""]
        elif layout.get("kind") == "empty":
            lines += [tr("Empty payload after the opcode.", "编号后正文为空。"), ""]
        elif not layout:
            lines += [tr("Use the message-specific format. The generic width table check fails.", "通用位宽表校验未通过，按专用格式处理。"), ""]
        if code == "F117":
            lines += [tr("[Field offsets](../mpi-0xf117/)", "[逐字段偏移](../mpi-0xf117/)"), ""]
        if code == "F0DB":
            lines += [tr("[Position decoder](../../weapons/)", "[位置解码](../../weapons/)"), ""]
        if code in ("D047", "D048", "F09A", "F126"):
            lines += [tr("[Evidence and limits](../../research/)", "[验证规则与反例](../../research/)"), ""]
    pages = {"mpi-index.md": index}
    for group, lines in sections.items():
        pages["mpi-" + group + ".md"] = lines
    return {name: "\n".join(lines) + "\n" for name, lines in pages.items()}

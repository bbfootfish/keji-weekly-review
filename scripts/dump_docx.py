#!/usr/bin/env python3
"""机务周报审核：把 Word(.docx) 周报解析成结构化文本，供逐条比对。

用法：
    python3 dump_docx.py 文件1.docx [文件2.docx ...]

设计要点：
- 不依赖 python-docx：直接解压 docx（本质是 zip）读 word/document.xml。
- 保留段落顺序与表格结构：正文段落原样输出，表格按行输出、单元格以 " | " 分隔，
  这样"课题进度""本周工作计划/本周工作动态/完成情况/下周工作计划"等表格内容不会丢。
- 输出稳定、可 grep，便于把"上周下周计划"对齐后逐条核对。
"""

import sys
import zipfile
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def _para_text(p):
    parts = []
    for node in p.iter():
        if node.tag == W + "t":
            parts.append(node.text or "")
        elif node.tag == W + "tab":
            parts.append("\t")
        elif node.tag == W + "br":
            parts.append(" ")
    return "".join(parts)


def _cell_text(tc):
    # 单元格可能含多个段落，用换行连接后压掉多余空白
    text = "\n".join(_para_text(p).strip() for p in tc.findall(W + "p"))
    return " ".join(text.split())


def dump(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml")
    root = ET.fromstring(xml)
    body = root.find(W + "body")
    out = []
    for child in body:
        if child.tag == W + "p":
            text = _para_text(child).strip()
            if text:
                out.append(text)
        elif child.tag == W + "tbl":
            out.append("=== TABLE START ===")
            for tr in child.findall(W + "tr"):
                cells = [_cell_text(tc) for tc in tr.findall(W + "tc")]
                out.append(" | ".join(cells))
            out.append("=== TABLE END ===")
    return out


def main(argv):
    if not argv:
        print(__doc__, file=sys.stderr)
        return 2
    for path in argv:
        try:
            lines = dump(path)
        except FileNotFoundError:
            print("找不到文件：%s" % path, file=sys.stderr)
            return 1
        except KeyError:
            print("不是有效的 .docx（缺少 word/document.xml）：%s" % path, file=sys.stderr)
            return 1
        print("##### FILE: %s" % path)
        print("\n".join(lines))
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
import os, re, glob
from docx import Document

SRC = os.path.expanduser("~/workspace/novels/赫菲斯托斯-万物词条熔炉/正文")
OUT = os.path.expanduser("~/workspace/novels/赫菲斯托斯-万物词条熔炉/发布文件")
os.makedirs(OUT, exist_ok=True)

files = sorted(glob.glob(os.path.join(SRC, "*.md")))
assert len(files) == 900, len(files)

chapters = []  # (num, title, [paras])
mismatch = []
total_chars = 0
for i, path in enumerate(files, 1):
    base = os.path.basename(path)
    m = re.match(r"第(\d+)章_(.+)\.md$", base)
    assert m, base
    fnum, ftitle = int(m.group(1)), m.group(2)
    assert fnum == i, (fnum, i, base)
    text = open(path, encoding="utf-8").read()
    lines = [l.rstrip() for l in text.splitlines()]
    # first non-empty line is title
    first = next(l for l in lines if l.strip())
    tm = re.match(r"第(\d+)章\s+(.+)$", first.strip())
    assert tm, (base, first)
    tnum, ttitle = int(tm.group(1)), tm.group(2).strip()
    if tnum != fnum or ttitle != ftitle:
        mismatch.append((base, first.strip()))
    paras = []
    seen_title = False
    for l in lines:
        s = l.strip()
        if not seen_title:
            if s:
                seen_title = True
            continue
        if not s:
            continue
        # strip markdown markers defensively
        s = re.sub(r"^#{1,6}\s+", "", s)
        s = re.sub(r"^>\s?", "", s)
        s = s.replace("**", "").replace("__", "")
        s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
        paras.append(s)
    total_chars += sum(len(re.sub(r"\s", "", p)) for p in paras)
    chapters.append((fnum, ttitle, paras))

print("chapters:", len(chapters), "mismatch:", mismatch)
print("body chars (no whitespace, excl titles):", total_chars)

volumes = [
    ("被扔下奥林匹斯后我造神_第一卷_第1-90章.docx", 1, 90),
    ("被扔下奥林匹斯后我造神_第二卷_第91-320章.docx", 91, 320),
    ("被扔下奥林匹斯后我造神_第三卷_第321-640章.docx", 321, 640),
    ("被扔下奥林匹斯后我造神_第四卷_第641-900章.docx", 641, 900),
    ("被扔下奥林匹斯后我造神_全本_第1-900章.docx", 1, 900),
]

for name, lo, hi in volumes:
    doc = Document()
    for num, title, paras in chapters[lo-1:hi]:
        doc.add_heading(f"第{num}章 {title}", level=1)
        for p in paras:
            doc.add_paragraph(p)
    path = os.path.join(OUT, name)
    doc.save(path)
    print(name, os.path.getsize(path))

# verify readback heading counts
for name, lo, hi in volumes:
    doc = Document(os.path.join(OUT, name))
    heads = [p.text for p in doc.paragraphs if p.style.name == "Heading 1"]
    print("verify", name, "headings", len(heads), "expected", hi-lo+1,
          "first", heads[0], "last", heads[-1])

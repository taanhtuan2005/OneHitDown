# -*- coding: utf-8 -*-
"""Xoa cac GameObject InnerBrick (o vuong tim) khoi Level_05.unity.

Tach file .unity thanh cac document YAML roi nhau ("--- !u!<class> &<id>").
Xoa document GameObject + toan bo component cua no, va go fileID transform khoi
danh sach m_Children cua transform cha. Dry-run mac dinh; --apply de ghi file.
"""
import os
import re
import sys
import shutil
import datetime

SCENE = r"D:\TKGame\OneHitDown\Assets\Scenes\Level_05.unity"
APPLY = "--apply" in sys.argv
NAME_PREFIX = "InnerBrick"

text = open(SCENE, "rb").read().decode("utf-8")
header_re = re.compile(r"^--- !u!(\d+) &(-?\d+)( stripped)?[^\r\n]*\r?\n", re.M)

matches = list(header_re.finditer(text))
print(f"documents: {len(matches)}")

docs = []
for i, m in enumerate(matches):
    start = m.start()
    end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
    docs.append({"start": start, "end": end, "cls": m.group(1), "id": m.group(2),
                 "text": text[start:end]})

by_id = {d["id"]: d for d in docs}


def field(seg, name):
    m = re.search(r"^  " + re.escape(name) + r": (.*?)\r?\n", seg, re.M)
    return m.group(1).strip() if m else None


def component_ids(seg):
    block = re.search(r"^  m_Component:\r?\n((?:  - .*\r?\n)+)", seg, re.M)
    return re.findall(r"fileID: (-?\d+)", block.group(1)) if block else []


def children_section(seg):
    return re.search(r"^  m_Children:\r?\n((?:  - \{fileID: -?\d+\}\r?\n)*)", seg, re.M)


# 1. GameObject dich
targets = [d for d in docs if d["cls"] == "1"
           and (field(d["text"], "m_Name") or "").startswith(NAME_PREFIX)]
print(f"target GameObjects: {len(targets)}")
if len(targets) != 55:
    print("  (canh bao: so luong khac 55)")

remove_ids = set()
for d in targets:
    remove_ids.add(d["id"])
    comps = component_ids(d["text"])
    for cid in comps:
        if cid in by_id:
            remove_ids.add(cid)
        else:
            print(f"  !! missing component doc {cid}")
    print(f"  {field(d['text'], 'm_Name')}: go={d['id']} comps={comps}")

# 2. Transform cha va cac con can go bo
child_updates = {}
for d in targets:
    for cid in component_ids(d["text"]):
        cd = by_id.get(cid)
        if cd and cd["cls"] == "4":
            father = field(cd["text"], "m_Father") or ""
            fm = re.search(r"fileID: (-?\d+)", father)
            if fm and fm.group(1) != "0":
                child_updates.setdefault(fm.group(1), set()).add(cid)
print(f"parents to update: {len(child_updates)}")

patched = {}
for pid, cids in sorted(child_updates.items()):
    pd = by_id.get(pid)
    if pd is None:
        print(f"  !! parent transform {pid} not found")
        continue
    seg = pd["text"]
    block = children_section(seg)
    if not block:
        print(f"  !! parent {pid} has no m_Children block")
        continue
    body = block.group(1)
    lines = body.splitlines(True)
    kept = [ln for ln in lines
            if not (re.search(r"fileID: (-?\d+)", ln) and re.search(r"fileID: (-?\d+)", ln).group(1) in cids)]
    name = field(by_id[pid]["text"], "m_GameObject") or ""
    print(f"  parent {pid} ({name}): children {len(lines)} -> {len(kept)}")
    new_body = "".join(kept)
    # Giữ CRLF: danh sách rỗng phải là "m_Children: []" (null rỗng làm Unity báo hỏng file)
    head = "  m_Children: []\r\n" if not new_body else "  m_Children:\r\n" + new_body
    patched[pid] = seg[:block.start()] + head + seg[block.end():]

# 3. Ghep lai file (giu nguyen phan prologue %YAML / %TAG truoc document dau tien)
prologue = text[:docs[0]["start"]]
out_parts = [patched.get(d["id"], d["text"]) for d in docs if d["id"] not in remove_ids]
new_text = prologue + "".join(out_parts)
print(f"removed documents: {len(remove_ids)}  bytes: {len(text)} -> {len(new_text)}")

# 4. Kiem tra tham chieu mo coi trong scene (chi xet id tung ton tai trong file)
old_ids = set(by_id)
orphans = []
for m in re.finditer(r"fileID: (-?\d+)", new_text):
    fid = m.group(1)
    if fid in old_ids and fid not in {d["id"] for d in docs if d["id"] not in remove_ids}:
        orphans.append(fid)
print("dangling refs to removed ids:", len(orphans))
if orphans:
    print(sorted(set(orphans)))

# 5. Kiem tra can bang document / header con lai
new_headers = re.findall(r"^--- !u!\d+ &-?\d+", new_text, re.M)
print("headers after:", len(new_headers), "expected:", len(docs) - len(remove_ids))

if APPLY:
    import tempfile
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = os.path.join(tempfile.gettempdir(), f"Level_05_backup_{stamp}.unity")
    shutil.copy2(SCENE, backup)
    open(SCENE, "wb").write(new_text.encode("utf-8"))
    print("APPLIED. backup:", backup)
else:
    print("DRY RUN (use --apply)")

# -*- coding: utf-8 -*-
"""Chuẩn hóa 10 transform cha vừa gỡ hết con: "m_Children:" (null, LF) -> "m_Children: []" (CRLF).
Chỉ tác động đúng các fileID cha đã biết; không sửa gì khác trong scene.
"""
import os
import sys

SCENE = r"D:\TKGame\OneHitDown\Assets\Scenes\Level_05.unity"

# 10 transform bệ đá vừa bị gỡ InnerBrick
PARENT_IDS = [
    338414865, 756610700, 1186563701, 1648358025, 1136149989,
    1769524941, 48346739, 1998234603, 978909828, 1376244582,
]

APPLY = "--apply" in sys.argv

data = open(SCENE, "rb").read()
orig_len = len(data)

fixed = 0
for pid in PARENT_IDS:
    header = ("--- !u!4 &%d\r\n" % pid).encode("utf-8")
    start = data.find(header)
    if start < 0:
        print("MISSING transform %d" % pid)
        continue
    end = data.find(b"--- !u!", start + 1)
    if end < 0:
        end = len(data)
    seg = data[start:end]

    bad = b"  m_Children:\n"
    good = b"  m_Children: []\r\n"
    idx = seg.find(bad)
    if idx < 0:
        # đã chuẩn hoặc chưa từng bị sửa
        if b"  m_Children: []\r\n" in seg:
            print("OK   %d (already [])" % pid)
        else:
            print("CHECK %d (unexpected m_Children form)" % pid)
        continue
    # sau 'm_Children:' phải không có phần tử con nào
    after = seg[idx + len(bad):idx + len(bad) + 4]
    if after.startswith(b"  -") or after.startswith(b"- {"):
        print("SKIP %d (still has children)" % pid)
        continue
    new_seg = seg[:idx] + good + seg[idx + len(bad):]
    data = data[:start] + new_seg + data[end:]
    fixed += 1
    print("FIX  %d" % pid)

# Kiểm tra không còn dòng LF đơn lẻ nào
lf_only = data.count(b"\r\n")
solo_lf = data.count(b"\n") - lf_only
print("CRLF lines: %d | lone LF: %d" % (lf_only, solo_lf))
print("fixed: %d | bytes %d -> %d" % (fixed, orig_len, len(data)))

if APPLY:
    open(SCENE, "wb").write(data)
    print("APPLIED")
else:
    print("DRY-RUN (thêm --apply để ghi)")

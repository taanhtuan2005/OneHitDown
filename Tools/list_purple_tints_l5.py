# -*- coding: utf-8 -*-
"""Liệt kê các SpriteRenderer còn tint hồng tím (0.95, 0.42) trong Level_05 để rà soát."""
import re

SCENE = r"D:\TKGame\OneHitDown\Assets\Scenes\Level_05.unity"
txt = open(SCENE, "rb").read().decode("utf-8")

docs = re.split(r"(?m)^(?=--- !u!)", txt)
go_name = {}
go_trans = {}

for d in docs:
    if d.startswith("--- !u!1 &"):
        gid = re.match(r"--- !u!1 &(\d+)", d).group(1)
        m = re.search(r"m_Name: (.*)", d)
        go_name[gid] = m.group(1).strip() if m else "?"
    elif d.startswith("--- !u!4 &") or d.startswith("--- !u!4 &"):
        pass

# Transform -> (go, (x, y))
for d in docs:
    if d.startswith("--- !u!4 &"):
        g = re.search(r"m_GameObject: \{fileID: (\d+)\}", d)
        gid = re.match(r"--- !u!4 &(\d+)", d).group(1)
        p = re.search(r"m_LocalPosition: \{x: ([-\d.]+), y: ([-\d.]+), z: ([-\d.]+)\}", d)
        if g and p:
            go_trans.setdefault(g.group(1), []).append((float(p.group(1)), float(p.group(2)), gid))

print("Cac SpriteRenderer con tint (0.95, 0.42):")
cnt = 0
for d in docs:
    if not d.startswith("--- !u!212 &"):
        continue
    if not re.search(r"r: 0\.95, g: 0\.42", d):
        continue
    cnt += 1
    gid = re.search(r"m_GameObject: \{fileID: (\d+)\}", d).group(1)
    spr = re.search(r"m_Sprite: \{fileID: (-?\d+)", d)
    sz = re.search(r"m_Size: \{x: ([-\d.]+), y: ([-\d.]+)\}", d)
    order = re.search(r"m_SortingOrder: (-?\d+)", d)
    name = go_name.get(gid, "?")
    pos = go_trans.get(gid, [("?", "?", "?")])[0]
    print("  %-28s pos=(%s,%s) sprite=%s size=%s order=%s" % (
        name, pos[0], pos[1], spr.group(1) if spr else "-",
        (sz.group(1) + "x" + sz.group(2)) if sz else "-",
        order.group(1) if order else "-"))

print("tong:", cnt)

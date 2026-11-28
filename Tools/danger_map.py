# -*- coding: utf-8 -*-
"""Ban do NGUY HIEM theo tung vi tri X cua Hanh Lang Con Lac.

Cau hoi dung: tai moi vi tri X, qua cau o do cao dau nguoi (Y < 6.35) bao nhieu
phan tram thoi gian? => Vung nao phai CHO, vung nao chay qua duoc.
"""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

PIVOT_Y = 15.0
ARM = 9.5
MAXANG = 55.0
SPEED = 2.4
PLAYER_TOP = 5.55
BALL_R = 0.8
HEAD_LIMIT = PLAYER_TOP + BALL_R      # 6.35
RUN = 8.0

PIVOTS = [(47.0, 0.0), (57.0, math.pi / 2)]
PERIOD = 2 * math.pi / SPEED
N = 4000


def ball_x(px, ph, t):
    ang = math.sin(t * SPEED + ph) * math.radians(MAXANG)
    return px + ARM * math.sin(ang), PIVOT_Y - ARM * math.cos(ang)


print("=" * 76)
print("A. BAN DO NGUY HIEM THEO X  (Hanh Lang B: pivot 47 va 57)")
print(f"   arm={ARM} maxAngle={MAXANG} speed={SPEED} chu ky={PERIOD:.2f}s")
print(f"   Dau nguoi tren san Y={PLAYER_TOP}, cau ban kinh {BALL_R} "
      f"-> nguy hiem khi tam cau Y < {HEAD_LIMIT}")
print()
print(f"   {'X':>6} {'%thoi gian nguy hiem':>22}  {'trang thai'}")
rows = []
for x10 in range(360, 641, 5):
    x = x10 / 10.0
    danger = 0
    for i in range(N):
        t = i * PERIOD / N
        for px, ph in PIVOTS:
            bx, by = ball_x(px, ph, t)
            if by - BALL_R < HEAD_LIMIT and abs(bx - x) < BALL_R + 0.425:
                danger += 1
                break
    pct = 100.0 * danger / N
    rows.append((x, pct))
    bar = "#" * int(pct / 4)
    state = "AN TOAN" if pct < 5 else ("cho duoc" if pct < 45 else "PHAI CHO")
    print(f"   {x:6.1f} {pct:21.0f}%  {bar:<26} {state}")

print()
print("=" * 76)
print("B. VUNG AN TOAN (chay qua duoc ngay)")
safe = [x for x, p in rows if p < 8]
groups = []
for x in safe:
    if groups and abs(x - groups[-1][-1]) < 0.55:
        groups[-1].append(x)
    else:
        groups.append([x])
for g in groups:
    print(f"   X {g[0]:.1f} -> {g[-1]:.1f}  (rong {g[-1]-g[0]+0.5:.1f} unit, "
          f"chay het {max(0,(g[-1]-g[0])/RUN):.2f}s)")

print()
print("=" * 76)
print("C. KICH BAN CHAY (dung vung an toan lam diem nghi)")
print("   Nguoi choi dung o vung an toan, doi cau di qua, roi lao sang vung ke tiep.")
segs = [(41.5, 47.0), (47.0, 52.5), (52.5, 57.0), (57.0, 62.5)]
for x0, x1 in segs:
    need = abs(x1 - x0) / RUN
    print(f"   chang {x0:5.1f} -> {x1:5.1f} : can {need:.2f}s chay")

print()
print("=" * 76)
print("D. SO DO VUNG NGUY HIEM / AN TOAN")
line = ""
for x10 in range(360, 646, 5):
    x = x10 / 10.0
    p = dict(rows).get(x, 0)
    line += "#" if p >= 45 else ("+" if p >= 8 else ".")
print("   X 360                                        X 645")
print("   " + line)
print("   # = phai cho (qua cau quet qua dau)   + = nguy hiem vua   . = an toan")

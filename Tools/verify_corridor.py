# -*- coding: utf-8 -*-
"""Do cua so an toan theo HANH LANG (dung thuoc do dung cho Man 5).

Nguoi choi cao 1.55 unit (BoxCollider2D 0.85 x 1.55, offset y 0.775).
Dung tren mat san Y = 4 -> dau o Y = 5.55.
Qua cau ban kinh 0.8. Neu tam cau thap hon 5.55 + 0.8 = 6.35 thi VAO DAU.
=> Hanh lang nguy hiem la dai Y tu 4.0 den 6.35.
"""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

PLAYER_TOP = 4.0 + 1.55          # 5.55
BALL_R = 0.8
HEAD_LIMIT = PLAYER_TOP + BALL_R  # 6.35
SPEED_RUN = 8.0


def ball(px, py, arm, mx, sp, ph, t):
    ang = math.sin(t * sp + ph) * math.radians(mx)
    return (px + arm * math.sin(ang), py - arm * math.cos(ang))


def corridor_clear(pivots, x0, x1, t):
    """Hanh lang [x0,x1] o do cao dau nguoi co sach khong?"""
    for (px, py), arm, mx, sp, ph in pivots:
        bx, by = ball(px, py, arm, mx, sp, ph, t)
        if by - BALL_R < HEAD_LIMIT and x0 - BALL_R <= bx <= x1 + BALL_R:
            return False
    return True


def windows(pivots, x0, x1, speed):
    period = 2 * math.pi / pivots[0][3]
    n = 8000
    res = []
    for i in range(n):
        t = i * period / n
        res.append((t, corridor_clear(pivots, x0, x1, t)))
    runs, s = [], None
    for t, g in res:
        if g and s is None:
            s = t
        elif not g and s is not None:
            runs.append((s, t))
            s = None
    if s is not None:
        runs.append((s, period))
    return period, runs


CONFIGS = [
    # ten, pivotA, pivotB, arm, maxAngle, speed, phaseB, corridor
    ("A — hoc (1 con lac, cham)",
     [(21.0, 15.0)], 10.0, 32.0, 1.2, 0.0, (17.5, 24.5)),
    ("B — 2 con lac nguoc pha",
     [(47.0, 15.0), (59.0, 15.0)], 9.5, 55.0, 2.4, math.pi / 2, (44.0, 62.0)),
    ("E — 2 con lac lech pha 0.6pi",
     [(120.0, 15.0), (128.0, 15.0)], 9.5, 58.0, 2.8, math.pi * 0.6, (117.0, 131.0)),
]

for name, pivots, arm, mx, sp, ph, (x0, x1) in CONFIGS:
    pv = [(p, arm, mx, sp, (ph if i else 0.0)) for i, p in enumerate(pivots)]
    period, runs = windows(pv, x0, x1, sp)
    width = x1 - x0
    need = width / SPEED_RUN
    total = sum(b - a for a, b in runs)
    print("=" * 78)
    print(f"{name}")
    print(f"  Hanh lang X {x0} -> {x1} (rong {width:.1f} unit) | "
          f"chay het can {need:.2f}s o 8 unit/s")
    print(f"  Chu ky con lac = {period:.2f}s")
    print(f"  Tong thoi gian sach / chu ky = {total:.2f}s ({100*total/period:.0f}%)")
    ok = [(a, b) for a, b in runs if (b - a) >= need]
    print(f"  Cua so DU DAI de chay qua ({need:.2f}s): {len(ok)}")
    for a, b in runs:
        mark = "  <-- CHAY QUA DUOC" if (b - a) >= need else ""
        print(f"    {a:5.2f}s -> {b:5.2f}s  ({b-a:4.2f}s){mark}")
    if ok:
        best = max(ok, key=lambda r: r[1] - r[0])
        print(f"  => Cua so tot nhat: {best[1]-best[0]:.2f}s (bien an toan "
              f"{(best[1]-best[0])-need:+.2f}s)")
    print()

print("=" * 78)
print("KIEM TRA: qua cau co THAT SU vap vao dau nguoi dung tren san khong?")
for name, pivots, arm, mx, sp, ph, _ in CONFIGS:
    lowest = 15.0 - arm
    print(f"  {name[:28]:30s} day cau thap nhat Y={lowest:.2f} | "
          f"dau nguoi Y={PLAYER_TOP:.2f} -> "
          f"{'NGUY HIEM (vap dau)' if lowest < HEAD_LIMIT else 'an toan'}")

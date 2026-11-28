# -*- coding: utf-8 -*-
"""Tim bo cuc Hanh Lang Con Lac sao cho TUNG DOAN deu chay qua duoc.

Nguyen tac: chia hanh lang thanh cac doan ngan, moi doan co 1 ho moc an toan
(ngoai tam quet cua moi con lac). Do dai doan phai <= van toc * cua so dai nhat.
"""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

PLAYER_TOP = 4.0 + 1.55
BALL_R = 0.8
HEAD_LIMIT = PLAYER_TOP + BALL_R
RUN = 8.0
PIVOT_Y = 15.0


def ball(px, arm, mx, sp, ph, t):
    ang = math.sin(t * sp + ph) * math.radians(mx)
    return (px + arm * math.sin(ang), PIVOT_Y - arm * math.cos(ang))


def clear(pivots, x0, x1, t):
    for (px, arm, mx, sp, ph) in pivots:
        bx, by = ball(px, arm, mx, sp, ph, t)
        if by - BALL_R < HEAD_LIMIT and x0 - BALL_R <= bx <= x1 + BALL_R:
            return False
    return True


def longest_window(pivots, x0, x1, samples=9000):
    period = 2 * math.pi / pivots[0][3]
    res = [(i * period / samples, clear(pivots, x0, x1, i * period / samples))
           for i in range(samples)]
    runs, s = [], None
    for t, g in res:
        if g and s is None:
            s = t
        elif not g and s is not None:
            runs.append((s, t)); s = None
    if s is not None:
        runs.append((s, period))
    # noi vong: khoang cuoi + khoang dau
    if runs and runs[0][0] < 1e-9 and runs[-1][1] >= period - 1e-9:
        a, b = runs[-1][0], runs[0][1] + period
        runs = runs[1:-1] + [(a, b)]
    best = max(runs, key=lambda r: r[1] - r[0]) if runs else (0, 0)
    return period, best, sum(b - a for a, b in runs)


def sweep_range(px, arm, mx):
    half = arm * math.sin(math.radians(mx))
    return px - half, px + half


print("=" * 80)
print("BUOC 1 — Tim cap pivot cho 2 con lac o Hanh Lang B")
best_cfg = None
for gap in [8, 9, 10, 11, 12]:
    for arm in [9.0, 9.5, 10.0]:
        for mx in [50, 55, 60]:
            for sp in [2.0, 2.4, 2.8]:
                pxA = 47.0
                pxB = pxA + gap
                pivots = [(pxA, arm, mx, sp, 0.0),
                          (pxB, arm, mx, sp, math.pi / 2)]
                aL, aR = sweep_range(pxA, arm, mx)
                bL, bR = sweep_range(pxB, arm, mx)
                # ho moc phai nam ngoai CA HAI tam quet
                alc_left = aL - 1.2
                alc_right = bR + 1.2
                # doan 1: tu alc_left den alc giua? khong co -> doan tu
                # alc_left toi alc_right phai chia nho. Thu doan 8 unit.
                seg = 8.0
                per, (s0, s1), tot = longest_window(pivots, aL, aL + seg)
                if s1 - s0 <= 0:
                    continue
                maxseg = (s1 - s0) * RUN
                score = maxseg
                if best_cfg is None or score > best_cfg[0]:
                    best_cfg = (score, gap, arm, mx, sp, pxA, pxB, per,
                                s1 - s0, aL, aR, bL, bR)
print("  (xem BUOC 2)")

print()
print("=" * 80)
print("BUOC 2 — Cau hinh chon: pivot cach 10 unit, arm 9.5, goc 55, speed 2.4")
CFG = [(47.0, 9.5, 55.0, 2.4, 0.0), (57.0, 9.5, 55.0, 2.4, math.pi / 2)]
for p in CFG:
    l, r = sweep_range(p[0], p[1], p[2])
    print(f"  pivot X={p[0]:5.1f}  quet X {l:6.2f} -> {r:6.2f}")
period = 2 * math.pi / CFG[0][3]
print(f"  Chu ky = {period:.3f}s")

# ho moc: ngoai tam quet 2 dau
alcL = 47.0 - 9.5 * math.sin(math.radians(55)) - 1.4
alcR = 57.0 + 9.5 * math.sin(math.radians(55)) + 1.4
print(f"  Ho moc an toan: X < {alcL:.2f}  va  X > {alcR:.2f}")

print()
print("  Chia hanh lang thanh cac doan va do cua so:")
segments = [(36.0, 47.0), (47.0, 57.0), (57.0, 64.0)]
for x0, x1 in segments:
    per, (s0, s1), tot = longest_window(CFG, x0, x1)
    need = (x1 - x0) / RUN
    dur = s1 - s0
    print(f"    doan X {x0:5.1f}->{x1:5.1f} (rong {x1-x0:4.1f}, can {need:4.2f}s) "
          f"| cua so tot nhat {dur:4.2f}s | {100*tot/per:3.0f}% sach | "
          f"{'QUA DUOC' if dur >= need else 'KHONG QUA DUOC'}")

print()
print("=" * 80)
print("BUOC 3 — Chot so do cho tai lieu")
pivA = (47.0, 15.0)
pivB = (57.0, 15.0)
arm, mx, sp = 9.5, 55.0, 2.4
print(f"  SpikedBall_1: pivot ({pivA[0]}, {pivA[1]}) arm {arm} maxAngle {mx} "
      f"speed {sp} phaseOffset 0")
print(f"  SpikedBall_2: pivot ({pivB[0]}, {pivB[1]}) arm {arm} maxAngle {mx} "
      f"speed {sp} phaseOffset {math.pi/2:.4f} (pi/2 = lech 1/4 chu ky)")
print(f"  Diem thap nhat qua cau: Y = {PIVOT_Y - arm:.2f}  (dau nguoi tren san = {PLAYER_TOP:.2f})")
print(f"  -> cau vap vao dau khi dung yen trong hanh lang: CO (hieu luc)")
print()
print("  Quy dao qua cau A moi 0.15s:")
for k in range(int(period / 0.15) + 1):
    t = k * 0.15
    ax, ay = ball(pivA[0], arm, mx, sp, 0.0, t)
    bx, by = ball(pivB[0], arm, mx, sp, math.pi / 2, t)
    print(f"    t={t:4.2f}s  A=({ax:6.2f},{ay:5.2f})  B=({bx:6.2f},{by:5.2f})")

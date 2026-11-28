# -*- coding: utf-8 -*-
"""Tim cau hinh 2 con lac cho cua so an toan ~0.5-0.9s (do kho 5/5)."""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

ARM = 9.5
PIVOT_Y = 15.0


def ball(px, py, arm, mx, sp, ph, t):
    ang = math.sin(t * sp + ph) * math.radians(mx)
    return (px + arm * math.sin(ang), py - arm * math.cos(ang))


def analyse(pivots, relic, rad, samples=6000):
    period = 2 * math.pi / pivots[0][3]
    ok = []
    for i in range(samples):
        t = i * period / samples
        good = True
        for (px, py), arm, mx, sp, ph in pivots:
            q = ball(px, py, arm, mx, sp, ph, t)
            if math.hypot(q[0] - relic[0], q[1] - relic[1]) <= rad:
                good = False
                break
        ok.append((t, good))
    runs, s = [], None
    for t, g in ok:
        if g and s is None:
            s = t
        elif not g and s is not None:
            runs.append((s, t))
            s = None
    if s is not None:
        runs.append((s, period))
    return period, runs


def y_on_arc(px, x, arm=ARM, py=PIVOT_Y):
    dx = abs(x - px)
    if dx > arm:
        return None
    return py - math.sqrt(arm * arm - dx * dx)


cands = []
for pxA, pxB in [(47.0, 59.0), (48.0, 58.0), (49.0, 57.0), (50.0, 56.0)]:
    for xr in [52.0, 52.5, 53.0, 53.5, 54.0]:
        for maxang in [50.0, 55.0, 60.0]:
            for speed in [2.4, 2.6]:
                for phB in [math.pi / 2, math.pi * 0.6, math.pi * 0.75]:
                    yA = y_on_arc(pxA, xr)
                    yB = y_on_arc(pxB, xr)
                    if yA is None or yB is None:
                        continue
                    yr = min(yA, yB)
                    piv = [((pxA, PIVOT_Y), ARM, maxang, speed, 0.0),
                           ((pxB, PIVOT_Y), ARM, maxang, speed, phB)]
                    per, runs = analyse(piv, (xr, yr), 1.35, samples=2000)
                    best = max(runs, key=lambda r: r[1] - r[0]) if runs else (0, 0)
                    total = sum(b - a for a, b in runs)
                    cands.append((total / per, pxA, pxB, xr, yr, maxang, speed,
                                  math.degrees(phB), per, best))

cands.sort(key=lambda c: c[0])
print(f"{'safe%':>6} {'pivA':>6} {'pivB':>6} {'Xrelic':>7} {'Yrelic':>7} "
      f"{'ang':>5} {'spd':>4} {'phB':>6} {'period':>7} {'cua so dai':>11}")
shown = 0
for c in cands:
    pct, pxA, pxB, xr, yr, ma, sp, phd, per, best = c
    if 0.10 <= pct <= 0.55 and shown < 40:
        print(f"{pct*100:5.0f}% {pxA:6.1f} {pxB:6.1f} {xr:7.1f} {yr:7.2f} "
              f"{ma:5.0f} {sp:4.1f} {phd:6.0f} {per:7.2f} {best[1]-best[0]:11.2f}")
        shown += 1
print()
print("Phan bo safe%:", f"min={cands[0][0]*100:.0f}% max={cands[-1][0]*100:.0f}% n={len(cands)}")
for lo, hi in [(0, 0.05), (0.05, 0.10), (0.10, 0.15), (0.15, 0.20),
               (0.20, 0.30), (0.30, 0.50), (0.50, 1.01)]:
    n = sum(1 for c in cands if lo <= c[0] < hi)
    print(f"  {lo*100:3.0f}-{hi*100:3.0f}% : {n}")

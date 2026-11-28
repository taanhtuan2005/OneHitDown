# -*- coding: utf-8 -*-
"""Kiem chung cua so an toan cua 2 con lac o Chang B (Man 5)."""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

ARM = 9.5
MAX_ANGLE = 65.0
SPEED = 2.5          # rad/s (tham so swingSpeed cua SpikedBallPendulum)
PIVOT_A = (42.0, 15.0)
PIVOT_B = (50.0, 15.0)
PHASE_A = 0.0
PHASE_B = math.pi / 2.0     # lech 1/4 chu ky
RELIC = (46.0, 15.0 - math.sqrt(ARM * ARM - 4.0 * 4.0))
BALL_R = 0.8
SAFE = 1.6          # ban kinh an toan quanh di vat (ban kinh cau + than nguoi)

print(f"Giao diem 2 cung tron = ({RELIC[0]:.2f}, {RELIC[1]:.2f})")
period = 2.0 * math.pi / SPEED
print(f"Chu ky 1 con lac = {period:.3f} s | lech pha pi/2 = {period/4:.3f} s")
print()

def ball_pos(t, pivot, phase):
    ang = math.sin(t * SPEED + phase) * math.radians(MAX_ANGLE)
    return (pivot[0] + ARM * math.sin(ang), pivot[1] - ARM * math.cos(ang))

def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])

STEP = 0.005
N = int(round(period / STEP))
safe = []
for i in range(N):
    t = i * STEP
    da = dist(ball_pos(t, PIVOT_A, PHASE_A), RELIC)
    db = dist(ball_pos(t, PIVOT_B, PHASE_B), RELIC)
    ok = (da > BALL_R + SAFE) and (db > BALL_R + SAFE)
    safe.append((t, ok))

# gom thanh khoang
runs = []
start = None
for t, ok in safe:
    if ok and start is None:
        start = t
    elif not ok and start is not None:
        runs.append((start, t))
        start = None
if start is not None:
    runs.append((start, period))

print("CUA SO AN TOAN trong 1 chu ky (tinh tu t=0):")
for a, b in runs:
    print(f"  t = {a:5.2f}s -> {b:5.2f}s   (dai {b-a:.2f}s)")

print()
print("Kiem tra: co bao nhieu lan 2 qua cau cung o gan di vat?")
both = sum(1 for t, _ in safe
           if dist(ball_pos(t, PIVOT_A, PHASE_A), RELIC) <= BALL_R + 1.0
           and dist(ball_pos(t, PIVOT_B, PHASE_B), RELIC) <= BALL_R + 1.0)
print(f"  so mau ca 2 cau deu trong ban kinh 1.0 quanh di vat = {both}")

print()
print("Quy dao qua cau A (moi 0.1s):")
for k in range(0, int(period / 0.1) + 1):
    t = k * 0.1
    pa = ball_pos(t, PIVOT_A, PHASE_A)
    pb = ball_pos(t, PIVOT_B, PHASE_B)
    print(f"  t={t:4.2f}  A=({pa[0]:6.2f},{pa[1]:6.2f}) dA={dist(pa, RELIC):5.2f}   "
          f"B=({pb[0]:6.2f},{pb[1]:6.2f}) dB={dist(pb, RELIC):5.2f}")

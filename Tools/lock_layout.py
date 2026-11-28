# -*- coding: utf-8 -*-
"""Chot bo cuc Man 5 va kiem chung toan bo so lieu truoc khi viet tai lieu."""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

G = 3.5 * 9.81
JUMP, DJ, RUN = 15.5, 13.5, 8.0
H1 = JUMP ** 2 / (2 * G)
H2 = H1 + DJ ** 2 / (2 * G)
T1 = 2 * JUMP / G
R1 = RUN * T1
PLAYER_H = 1.55
BALL_R = 0.8
HEAD = 4.0 + PLAYER_H          # 5.55 tren mat san Y=4

print("=" * 78)
print("TAM NHay")
print(f"  Nhay don : cao {H1:.2f} | xa {R1:.2f} | thoi gian {T1:.2f}s")
print(f"  Nhay doi : cao {H2:.2f}")

# ---------------------------------------------------------------- bo cuc
LEDGES = [
    # ten, x0, x1, ytop
    ("L5_A_StartLedge", 0.0, 14.0, 4.0),
    ("L5_A_LedgeB", 16.0, 36.0, 4.0),
    ("L5_B_EntryLedge", 36.0, 42.0, 4.0),
    ("L5_B_Island", 48.0, 52.0, 4.0),
    ("L5_B_ExitLedge", 58.0, 64.0, 4.0),
    ("L5_C_EntryLedge", 64.0, 70.0, 4.0),
    ("L5_C_Landing", 90.0, 100.0, 4.0),
    ("L5_D_Floor", 100.0, 130.0, 4.0),
    ("L5_E_Edge", 130.0, 134.0, 4.0),
    ("L5_F_GateLedge", 182.0, 200.0, 6.0),
]
PITS = [
    ("L5_A_Pit", 14.0, 16.0),
    ("L5_B_PitLeft", 42.0, 48.0),
    ("L5_B_PitRight", 52.0, 58.0),
    ("L5_C_Pit", 70.0, 90.0),
    ("L5_E_Pit", 134.0, 182.0),
    ("L5_F_Pit", 176.0, 182.0),
]
PENDULUMS = [
    # ten, pivot, arm, maxAngle, speed, phase
    ("L5_Pendulum_01", (21.0, 15.0), 10.0, 32.0, 1.2, 0.0),
    ("L5_Pendulum_02", (45.0, 15.0), 9.5, 55.0, 2.4, 0.0),
    ("L5_Pendulum_03", (55.0, 15.0), 9.5, 55.0, 2.4, math.pi / 2),
]
FALLING_C = [72.5, 76.1, 79.7, 83.3, 87.0]
FALLING_E = [135.0 + 3.7 * i for i in range(12)]   # 135.0 .. 175.7
ONEWAY = [("L5_E_OneWay", 172.0, 176.0, 5.4)]

print()
print("=" * 78)
print("1. KHOANG TRONG — moi khoang phai <= tam nhay don")
checks = []
for name, x0, x1 in PITS:
    # tim mep that hai ben
    left = max([l for l in LEDGES if l[2] <= x0 + 1e-6], key=lambda l: l[2],
               default=None)
    right = min([l for l in LEDGES if l[1] >= x1 - 1e-6], key=lambda l: l[1],
                default=None)
    w = x1 - x0
    yl = left[3] if left else 4.0
    yr = right[3] if right else 4.0
    ok = w <= R1 and (yr - yl) <= H2
    checks.append(ok)
    print(f"  {name:16s} X {x0:6.1f} -> {x1:6.1f}  rong {w:5.2f}  "
          f"cao {yr-yl:+5.2f}  {'OK' if ok else '!!! VUOT'}")

print()
print("=" * 78)
print("2. CON LAC — co giet duoc nguoi DUNG YEN tren san khong?")
for name, (px, py), arm, mx, sp, ph in PENDULUMS:
    low_ball = py - arm - BALL_R
    half = arm * math.sin(math.radians(mx))
    period = 2 * math.pi / sp
    lethal = low_ball < HEAD
    print(f"  {name}: pivot ({px},{py}) arm {arm} goc {mx} speed {sp} phase {ph:.3f}")
    print(f"     day cau thap nhat Y={low_ball:.2f} | dau nguoi Y={HEAD:.2f} -> "
          f"{'GIET (dung yen la chet)' if lethal else 'KHONG giet (%+.2f)' % (low_ball-HEAD)}")
    print(f"     quet ngang X {px-half:.2f} -> {px+half:.2f} | chu ky {period:.2f}s")


def ball_at(px, py, arm, mx, sp, ph, t):
    ang = math.sin(t * sp + ph) * math.radians(mx)
    return (px + arm * math.sin(ang), py - arm * math.cos(ang))


def hits_standing(px, py, arm, mx, sp, ph, t, x_player):
    bx, by = ball_at(px, py, arm, mx, sp, ph, t)
    if by - BALL_R >= HEAD:
        return False
    return abs(bx - x_player) < BALL_R + 0.425


print()
print("=" * 78)
print("3. CUA SO DI BO QUA VUNG QUET (nguoi choi di bo, khong nhay)")
for label, pends, xa, xb in [
        ("Chang B: dao nghi 48..52 (4 unit)",
         [PENDULUMS[1], PENDULUMS[2]], 48.0, 52.0),
        ("Chang B: ca hanh lang 42..58 (16 unit)",
         [PENDULUMS[1], PENDULUMS[2]], 42.0, 58.0),
]:
    sp = pends[0][4]
    period = 2 * math.pi / sp
    N = 6000
    good = []
    for i in range(N):
        t = i * period / N
        ok = True
        for xp in [xa + (xb - xa) * k / 12.0 for k in range(13)]:
            for _, piv, arm, mx, _, ph in pends:
                if hits_standing(piv[0], piv[1], arm, mx, sp, ph, t, xp):
                    ok = False
                    break
            if not ok:
                break
        good.append((t, ok))
    runs, s = [], None
    for t, ok in good:
        if ok and s is None:
            s = t
        elif not ok and s is not None:
            runs.append((s, t)); s = None
    if s is not None:
        runs.append((s, period))
    if runs and runs[0][0] < 1e-9 and runs[-1][1] > period - 1e-9:
        a, b = runs[-1][0], runs[0][1] + period
        runs = runs[1:-1] + [(a, b)]
    need = (xb - xa) / RUN
    print(f"  {label}")
    print(f"     can {need:.2f}s de di bo het | chu ky {period:.2f}s")
    ok_runs = [r for r in runs if r[1] - r[0] >= need]
    print(f"     so cua so du dai: {len(ok_runs)}")
    for a, b in runs:
        tag = "  <-- DI DUOC" if b - a >= need else ""
        print(f"       {a:5.2f} -> {b:5.2f}  ({b-a:4.2f}s){tag}")

print()
print("=" * 78)
print("4. BE SUP — khoang cach va thoi gian")
for label, xs, y in [("Chang C", FALLING_C, 4.75), ("Chang E", FALLING_E, 4.0)]:
    top = y + 0.3125
    print(f"  {label}: {len(xs)} be, mat tren Y={top:.3f}")
    for i in range(len(xs) - 1):
        d = xs[i + 1] - xs[i]
        print(f"    be {i+1:2d} -> {i+2:2d}: X {xs[i]:6.2f} -> {xs[i+1]:6.2f} "
              f"= {d:4.2f} unit  ({'OK' if d <= R1 else 'VUOT'})")
    if label == "Chang E":
        print(f"    tu mep D (X=134) -> be 1 (X={xs[0]}): {xs[0]-134:.2f}")
        print(f"    be cuoi (X={xs[-1]}) -> One-Way (X=172): {172-xs[-1]:.2f}")

print()
print("=" * 78)
print("5. DI VAT — kiem tra lay duoc")
print("  Di Vat 1 (21.0, 6.2): trong vung quet con lac 01")
p = PENDULUMS[0]
bx, by = ball_at(p[1][0], p[1][1], p[2], p[3], p[4], p[5], 0.0)
print(f"    day cau tai t=0: ({bx:.2f},{by:.2f}) — quet qua dung vi tri di vat")
print(f"    nguoi choi nhay tu san Y=4 len Y=7.5 -> cham duoc Y=6.2 OK")
print("  Di Vat 2 (76.1, 6.8): tren be sup P2, mat be Y=5.06")
print(f"    nhay tu mat be len {6.8-5.06:.2f} unit -> OK (nhay don cao {H1:.2f})")
print("  Di Vat 3 (179.5, 8.6): lo lung tren ho, ngoai tam nhay thuong tu mep (182,6.0)")
t = (182.0 - 179.5) / RUN
y = 6.0 + JUMP * t - 0.5 * G * t * t
print(f"    nhay tu (182,6.0) sang trai: tai X=179.5 (t={t:.3f}s) Y={y:.2f}")
print(f"    di vat o Y=8.6 -> {'CHAM DUOC' if abs(y-8.6) < 1.2 else 'KHONG CHAM'}")

print()
print("=" * 78)
print("6. DU DAY — khoang cach khi lay Di Vat 3")
ANCHOR = (182.0, 6.0)
d = math.hypot(ANCHOR[0] - 179.5, ANCHOR[1] - 8.6)
print(f"  P2 tru tai {ANCHOR} | P1 cham di vat (179.5, 8.6)")
print(f"  khoang cach = {d:.2f} unit | day toi da 4.00 -> {'OK' if d <= 4.0 else 'VUOT'}")
print(f"  nguong vang cam 3.00 | nguong do 3.75 -> day o muc "
      f"{'DO' if d >= 3.75 else ('vang cam' if d >= 3.0 else 'xanh')}")

print()
print("=" * 78)
print("7. TONG KET")
print(f"  Tat ca khoang trong hop le: {all(checks)}")
print(f"  So vat the: {len(LEDGES)} them + {len(PITS)} ho + {len(PENDULUMS)} con lac "
      f"+ {len(FALLING_C)+len(FALLING_E)} be sup")
print(f"  Chieu dai man: X 0 -> 200 = 200 unit")

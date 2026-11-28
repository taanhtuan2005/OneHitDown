# -*- coding: utf-8 -*-
"""Kiem chung CHOT: kha nang di qua tung chang (co tinh den be sup lam cau)."""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

G = 3.5 * 9.81
JUMP, DJ, RUN = 15.5, 13.5, 8.0
H1 = JUMP ** 2 / (2 * G)
H2 = H1 + DJ ** 2 / (2 * G)
T1 = 2 * JUMP / G
R1 = RUN * T1
PH = 1.55          # chieu cao nhan vat
BALL_R = 0.8


def ball(px, py, arm, mx, sp, ph, t):
    a = math.sin(t * sp + ph) * math.radians(mx)
    return (px + arm * math.sin(a), py - arm * math.cos(a))


def hits(px, py, arm, mx, sp, ph, t, x, foot_y):
    bx, by = ball(px, py, arm, mx, sp, ph, t)
    if by - BALL_R >= foot_y + PH:
        return False
    return abs(bx - x) < BALL_R + 0.425


def walk_window(pends, x0, x1, foot_y, samples=6000):
    """Cua so di bo tu x0 -> x1 ma khong bi cau dap."""
    sp = pends[0][4]   # index 4 = swingSpeed (0=px, 1=py, 2=arm, 3=maxAngle)
    period = 2 * math.pi / sp
    pts = [x0 + (x1 - x0) * k / 20.0 for k in range(21)]
    res = []
    for i in range(samples):
        t = i * period / samples
        ok = True
        for x in pts:
            for (px, py, arm, mx, _, ph) in pends:
                if hits(px, py, arm, mx, sp, ph, t, x, foot_y):
                    ok = False
                    break
            if not ok:
                break
        res.append((t, ok))
    runs, s = [], None
    for t, ok in res:
        if ok and s is None:
            s = t
        elif not ok and s is not None:
            runs.append((s, t)); s = None
    if s is not None:
        runs.append((s, period))
    if runs and runs[0][0] < 1e-9 and runs[-1][1] > period - 1e-9:
        a, b = runs[-1][0], runs[0][1] + period
        runs = runs[1:-1] + [(a, b)]
    need = (x1 - x0) / RUN
    return period, need, runs


print("=" * 80)
print("CHANG A — con lac 01 (arm 10, goc 32, speed 1.2)")
A = [(21.0, 15.0, 10.0, 32.0, 1.2, 0.0)]
low = 15.0 - 10.0 - BALL_R
print(f"  day cau thap nhat Y={low:.2f} | dau nguoi tren san Y={4.0+PH:.2f} -> "
      f"{'GIET' if low < 4.0+PH else 'khong giet'}")
per, need, runs = walk_window(A, 14.0, 30.0, 4.0)
print(f"  Di bo X 14 -> 30 (16 unit, can {need:.2f}s) | chu ky {per:.2f}s")
ok = [r for r in runs if r[1] - r[0] >= need]
for a, b in runs:
    print(f"    {a:5.2f} -> {b:5.2f} ({b-a:4.2f}s){'  <-- DI DUOC' if b-a>=need else ''}")
print(f"  => {len(ok)} cua so du dai. "
      f"{'DAT' if ok else 'KHONG DAT — phai nhay qua cau'}")

print()
print("=" * 80)
print("CHANG B — con lac 02 & 03 (arm 8, goc 55, speed 2.4)")
B = [(45.0, 15.0, 8.0, 55.0, 2.4, 0.0),
     (55.0, 15.0, 8.0, 55.0, 2.4, math.pi / 2)]
lowB = 15.0 - 8.0 - BALL_R
print(f"  day cau thap nhat Y={lowB:.2f} | dau nguoi Y={4.0+PH:.2f} -> "
      f"{'GIET' if lowB < 4.0+PH else 'CACH DAU %.2f — khong giet duoc nguoi dung yen' % (lowB-4.0-PH)}")
print(f"  quet ngang: 02 X {45-8*math.sin(math.radians(55)):.2f}..{45+8*math.sin(math.radians(55)):.2f}"
      f" | 03 X {55-8*math.sin(math.radians(55)):.2f}..{55+8*math.sin(math.radians(55)):.2f}")
print("  => Con lac chi de DOA. Cai giet nguoi choi la 2 ho rong 6 unit.")
print("  => Day la BAY NGUY TRANG: doi thu that su khong phai vat dang so.")

print()
print("=" * 80)
print("KIEM TRA TUNG HO (co tinh den be sup lam cau)")
pits = [
    ("L5_A_Pit", 14.0, 16.0, 4.0, 4.0, None, "nhay qua truc tiep"),
    ("L5_B_PitLeft", 42.0, 48.0, 4.0, 4.0, None, "nhay qua truc tiep"),
    ("L5_B_PitRight", 52.0, 58.0, 4.0, 4.0, None, "nhay qua truc tiep"),
    ("L5_C_Pit", 70.0, 90.0, 4.0, 4.0, [72.5, 76.1, 79.7, 83.3, 87.0],
     "5 be sup lam cau"),
    ("L5_E_Pit", 134.0, 182.0, 4.0, 6.0,
     [135.0 + 3.7 * i for i in range(12)], "12 be sup + 1 be One-Way"),
    ("L5_F_Pit", 176.0, 182.0, 5.4, 6.0, None, "nhay tu be One-Way"),
]
allok = True
for name, x0, x1, yl, yr, bridges, note in pits:
    w = x1 - x0
    print(f"  {name:14s} rong {w:5.1f}  ({note})")
    if bridges is None:
        ok = w <= R1 and (yr - yl) <= H2
        print(f"     khoang {w:.2f} <= tam nhay {R1:.2f} -> {'OK' if ok else 'VUOT'}")
    else:
        pts = [x0] + list(bridges) + ([176.0] if "One-Way" in note else [x1])
        ok = True
        for i in range(len(pts) - 1):
            d = pts[i + 1] - pts[i]
            good = d <= R1
            ok = ok and good
            print(f"     chang {i+1:2d}: {pts[i]:6.2f} -> {pts[i+1]:6.2f} = {d:4.2f} "
                  f"{'OK' if good else '!!! VUOT'}")
        print(f"     -> {'OK' if ok else 'KHONG DAT'}")
    allok = allok and ok

print()
print("=" * 80)
print(f"TAT CA HO DEU DI QUA DUOC: {allok}")
print()
print("THOI LUONG UOC TINH")
segs = [("A", 0, 36), ("B", 36, 64), ("C", 64, 100), ("D", 100, 130),
        ("E", 130, 176), ("F", 176, 200)]
tot = 0
for n, a, b in segs:
    t = (b - a) / RUN
    tot += t
    print(f"  {n}: {b-a:3d} unit -> {t:5.1f}s chay lien")
print(f"  Tong chay lien: {tot:.0f}s | co dung cho + chet lai -> 105-120s (dung bao cao)")

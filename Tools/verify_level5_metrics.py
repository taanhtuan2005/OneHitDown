# -*- coding: utf-8 -*-
"""Kiem chung so lieu Man 5: khoang trong, cua so an toan con lac, tam nhay."""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

# ---- Thong so vat ly lay tu PlayerController.cs ----
MOVE_SPEED = 8.0
JUMP_FORCE = 15.5
DOUBLE_JUMP_FORCE = 13.5
GRAVITY = 3.5 * 9.81          # 34.335
PPU = 16.0

H_SINGLE = JUMP_FORCE ** 2 / (2 * GRAVITY)
H_DOUBLE = H_SINGLE + DOUBLE_JUMP_FORCE ** 2 / (2 * GRAVITY)
T_SINGLE = 2 * JUMP_FORCE / GRAVITY
RANGE_SINGLE = MOVE_SPEED * T_SINGLE

print("=" * 74)
print("A. TAM NHAY (tinh tu cong thuc PlayerController)")
print(f"   Cao nhay don      = {H_SINGLE:.2f} unit")
print(f"   Cao nhay doi      = {H_DOUBLE:.2f} unit")
print(f"   Thoi gian 1 cu nhay = {T_SINGLE:.2f} s")
print(f"   Xa nhay don (co da) = {RANGE_SINGLE:.2f} unit")
print(f"   Gioi han ho cho phep (theo bao cao) = 3.00 unit")

# ---- Kiem tra tung khoang trong ----
gaps = [
    ("A", "Pit_A", 14.0, 16.0, 4.0, 4.0, "Nhay don"),
    ("B", "B1 -> OneWay_B", 40.0, 41.0, 4.0, 6.2, "Nhay don"),
    ("B", "OneWay_B -> B2", 45.0, 46.0, 6.2, 4.0, "Roi xuong"),
    ("C", "C1 -> P_C1", 70.0, 71.5, 4.0, 5.2, "Nhay don"),
    ("C", "P_C1 -> P_C2", 73.5, 75.0, 5.2, 5.2, "Nhay don"),
    ("C", "P_C2 -> P_C3", 77.0, 78.5, 5.2, 5.2, "Nhay don"),
    ("C", "P_C3 -> P_C4", 80.5, 82.0, 5.2, 5.2, "Nhay don"),
    ("C", "P_C4 -> P_C5", 84.0, 85.5, 5.2, 5.2, "Nhay don"),
    ("C", "P_C5 -> C2", 87.5, 90.0, 5.2, 4.0, "Roi xuong"),
    ("E", "D -> P_E1", 130.0, 131.0, 4.0, 5.0, "Nhay don"),
    ("E", "P_E1 -> P_E2", 133.0, 134.5, 5.0, 5.0, "Nhay don"),
    ("E", "P_E2 -> P_E3", 136.5, 138.0, 5.0, 5.0, "Nhay don"),
    ("E", "P_E3 -> P_E4", 140.0, 141.5, 5.0, 5.0, "Nhay don"),
    ("E", "P_E4 -> P_E5", 143.5, 145.0, 5.0, 5.0, "Nhay don"),
    ("E", "P_E5 -> P_E6", 147.0, 148.5, 5.0, 5.0, "Nhay don"),
    ("E", "P_E6 -> P_E7", 150.5, 152.0, 5.0, 5.0, "Nhay don"),
    ("E", "P_E7 -> P_E8", 154.0, 155.5, 5.0, 5.0, "Nhay don"),
    ("E", "P_E8 -> P_E9", 157.5, 159.0, 5.0, 5.0, "Nhay don"),
    ("E", "P_E9 -> OneWay_G1", 161.0, 164.0, 5.0, 5.4, "Nhay don"),
    ("F", "OneWay_G1 -> G2", 168.0, 171.0, 5.4, 5.8, "Nhay don"),
]

print()
print("=" * 74)
print("B. KIEM TRA TUNG KHOANG TRONG")
print(f"{'Chang':<5}{'Vi tri':<26}{'Rong':>7}{'Cao':>7}  {'Ket luan'}")
bad = 0
for chap, name, x0, x1, y0, y1, kind in gaps:
    w = x1 - x0
    dy = y1 - y0
    limit = RANGE_SINGLE if kind == "Nhay don" else 99
    ok = w <= limit and dy <= H_DOUBLE
    if not ok:
        bad += 1
    flag = "OK" if ok else "!!! VUOT"
    print(f"{chap:<5}{name:<26}{w:>7.2f}{dy:>+7.2f}  {flag}  ({kind})")
print(f"--> {bad} khoang khong dat")

# ---- Con lac ----
def ball(pivot, arm, max_angle, speed, phase, t):
    ang = math.sin(t * speed + phase) * math.radians(max_angle)
    return (pivot[0] + arm * math.sin(ang), pivot[1] - arm * math.cos(ang))


def safe_windows(pivots, relic, radius_relic, period, samples=4000):
    res = []
    for i in range(samples):
        t = i * period / samples
        ok = True
        for (pivot, arm, mx, sp, ph) in pivots:
            p = ball(pivot, arm, mx, sp, ph, t)
            if math.hypot(p[0] - relic[0], p[1] - relic[1]) < radius_relic:
                ok = False
                break
        res.append((t, ok))
    runs, start = [], None
    for t, ok in res:
        if ok and start is None:
            start = t
        elif not ok and start is not None:
            runs.append((start, t))
            start = None
    if start is not None:
        runs.append((start, period))
    return runs


print()
print("=" * 74)
print("C. CON LAC CHANG B — cua so an toan tai Di Vat 1")
PEND_B = [
    ((47.0, 15.0), 9.5, 55.0, 2.4, 0.0),
    ((59.0, 15.0), 9.5, 55.0, 2.4, math.pi / 2.0),
]
RELIC1 = (53.0, 9.2)
period = 2 * math.pi / 2.4
print(f"   Chu ky = {period:.3f} s | lech pha pi/2 = {period/4:.3f} s")
runs = safe_windows(PEND_B, RELIC1, 1.3, period)
for a, b in runs:
    print(f"   cua so: {a:.2f}s -> {b:.2f}s  (dai {b-a:.2f}s)")
print(f"   Tong thoi gian an toan / chu ky = {sum(b-a for a,b in runs):.2f}s "
      f"({100*sum(b-a for a,b in runs)/period:.0f}%)")

print()
print("   Vi tri 2 qua cau khi o bien do lon nhat:")
for pivot, arm, mx, sp, ph in PEND_B:
    for sgn in (+1, -1):
        ang = math.radians(mx) * sgn
        p = (pivot[0] + arm * math.sin(ang), pivot[1] - arm * math.cos(ang))
        d = math.hypot(p[0] - RELIC1[0], p[1] - RELIC1[1])
        print(f"     pivot {pivot} goc {mx*sgn:+5.0f} -> ({p[0]:6.2f},{p[1]:5.2f})"
              f"  cach di vat {d:.2f}")

print()
print("=" * 74)
print("D. CON LAC CHANG A — bai hoc lam quen")
PEND_A = [((21.0, 15.0), 10.0, 32.0, 1.2, 0.0)]
periodA = 2 * math.pi / 1.2
p = ball(PEND_A[0][0], 10.0, 32.0, 1.2, 0.0, 0.0)
print(f"   Diem thap nhat cua qua cau = ({p[0]:.2f}, {p[1]:.2f})  "
      f"-> day cau = {p[1]-0.8:.2f} (mat san 4.00)")
ang = math.radians(32.0)
pl = (21.0 + 10 * math.sin(ang), 15.0 - 10 * math.cos(ang))
pr = (21.0 - 10 * math.sin(ang), 15.0 - 10 * math.cos(ang))
print(f"   Quet ngang tu X={pr[0]:.2f} den X={pl[0]:.2f}, dinh cau cao nhat Y={pl[1]:.2f}")
print(f"   Chu ky = {periodA:.2f} s (rat cham, de quan sat)")

print()
print("=" * 74)
print("E. DU DAY (SoulTether) — khoang cach P1..P2 khi lay Di Vat 3")
ANCHOR = (182.5, 6.0)
RELIC3 = (179.2, 7.9)
d = math.hypot(ANCHOR[0] - RELIC3[0], ANCHOR[1] - RELIC3[1])
print(f"   P2 tru tai gờ cổng {ANCHOR} | Di Vat 3 tai {RELIC3}")
print(f"   Khoang cach = {d:.2f} unit | day toi da 4.00 unit -> "
      f"{'OK' if d <= 4.0 else 'VUOT'}")
print(f"   Nguong canh bao vang cam = 3.00 unit | nguong do = 3.75 unit")
print(f"   -> tai Di Vat 3 day o muc {'DO (cang cung)' if d >= 3.75 else 'vang cam'}")

print()
print("=" * 74)
print("F. ARROW BOOSTER cuoi (bay vao gờ cổng)")
AB = (177.5, 6.4)
DIRV = (1.0, 0.7)
n = math.hypot(*DIRV)
v = (14.0 * DIRV[0] / n, 14.0 * DIRV[1] / n)
target_x = 182.0
t = (target_x - AB[0]) / v[0]
y = AB[1] + v[1] * t - 0.5 * GRAVITY * t * t
print(f"   Dat tai {AB}, huong (1, 0.7), luc 14 -> van toc ({v[0]:.2f}, {v[1]:.2f})")
print(f"   Tai X=182 (mep gờ cổng, mat Y=6.00): t={t:.3f}s, Y={y:.2f} -> "
      f"{'OK' if y >= 6.0 else 'THAP HON MAT GỜ'}")

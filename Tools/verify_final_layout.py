# -*- coding: utf-8 -*-
"""Kiem chung bo cuc CHOT cua Man 5 (ban 200 unit)."""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

G = 3.5 * 9.81
JUMP, DJUMP, RUN = 15.5, 13.5, 8.0
H1 = JUMP ** 2 / (2 * G)
H2 = H1 + DJUMP ** 2 / (2 * G)
T1 = 2 * JUMP / G
R1 = RUN * T1
print(f"Tam nhay don: cao {H1:.2f}, xa {R1:.2f}, thoi gian {T1:.2f}s")
print(f"Tam nhay doi: cao {H2:.2f}")
print()

print("=" * 76)
print("1. CAC KHOANG TRONG")
gaps = [
    ("A", "StartLedge -> LedgeB", 14.0, 16.0, 4.0, 4.0),
    ("B", "EntryLedge -> Island", 42.0, 48.0, 4.0, 4.0),
    ("B", "Island -> ExitLedge", 52.0, 58.0, 4.0, 4.0),
    ("C", "EntryLedge -> P1", 70.0, 71.5, 4.0, 5.01),
    ("C", "P5 -> Landing", 86.5, 90.0, 5.01, 4.0),
    ("E", "G1 -> G2", 131.0, 134.7, 5.01, 5.01),
    ("E", "G11 -> G12", 168.0, 171.7, 5.01, 5.01),
    ("E", "G12 -> OneWay", 172.7, 172.0, 5.01, 5.4),
    ("F", "OneWay -> GateLedge", 176.0, 182.0, 5.4, 6.0),
]
for chap, name, x0, x1, y0, y1, in gaps:
    w = abs(x1 - x0)
    dy = y1 - y0
    print(f"  {chap} {name:26s} rong {w:5.2f}  cao {dy:+5.2f}  "
          f"{'OK' if w <= R1 and dy <= H2 else '!!! VUOT'}")

print()
print("=" * 76)
print("2. CON LAC — chieu cao qua cau so voi dau nguoi")
PLAYER_TOP = 4.0 + 1.55
BALL_R = 0.8
for name, pivy, arm, mx, sp, ph in [
        ("SpikedBall_1 (Chang A)", 15.0, 10.0, 32.0, 1.2, 0.0),
        ("SpikedBall_2 (Chang B)", 15.0, 8.0, 55.0, 2.4, 0.0),
        ("SpikedBall_3 (Chang B)", 15.0, 8.0, 55.0, 2.4, math.pi / 2)]:
    low = pivy - arm - BALL_R
    period = 2 * math.pi / sp
    half = arm * math.sin(math.radians(mx))
    print(f"  {name}")
    print(f"    day cau thap nhat Y={low:.2f} | dau nguoi dung tren san Y={PLAYER_TOP:.2f}"
          f" -> {'CHAM DAU' if low < PLAYER_TOP else 'CACH DAU %.2f unit' % (low-PLAYER_TOP)}")
    print(f"    chu ky {period:.2f}s | quet ngang ±{half:.2f} unit")

print()
print("=" * 76)
print("3. CHANG B — kiem tra nhay qua ho 6 unit khi cau o tren dau")
PIV = [(45.0, 0.0), (55.0, math.pi / 2)]
ARM, MX, SP = 8.0, 55.0, 2.4
PERIOD = 2 * math.pi / SP


def ball(px, ph, t):
    ang = math.sin(t * SP + ph) * math.radians(MX)
    return px + ARM * math.sin(ang), 15.0 - ARM * math.cos(ang)


# Nguoi choi nhay tu X=42 sang X=48: trong khong, dau o Y = chan+1.55
# Chan di tu 4.0 len 7.5 roi xuong. Cau nguy hiem neu |bx-x|<1.2 va by-0.8 < chan+1.55
def jump_ok(t0):
    for k in range(46):
        u = k / 45.0
        t = t0 + u * T1
        foot = 4.0 + JUMP * (u * T1) - 0.5 * G * (u * T1) ** 2
        x = 42.0 + RUN * u * T1
        for px, ph in PIV:
            bx, by = ball(px, ph, t)
            if abs(bx - x) < 1.2 and by - BALL_R < foot + 1.55:
                return False, u
    return True, 1.0


good = []
for i in range(0, 2000):
    t0 = i * PERIOD / 2000
    ok, _ = jump_ok(t0)
    if ok:
        good.append(t0)
runs, s = [], None
for t in good:
    if s is None:
        s = t
    elif t - runs[-1][-1] > PERIOD / 2000 * 1.5 if runs else False:
        runs.append([s, t]); s = t
if good:
    # gom don gian
    groups, cur = [], [good[0]]
    for t in good[1:]:
        if t - cur[-1] < PERIOD / 2000 * 2:
            cur.append(t)
        else:
            groups.append(cur); cur = [t]
    groups.append(cur)
    print(f"  Chu ky {PERIOD:.2f}s. So cua so nhay duoc: {len(groups)}")
    for g in groups:
        dur = g[-1] - g[0]
        print(f"    t={g[0]:5.2f} -> {g[-1]:5.2f}  (dai {dur:4.2f}s)  "
              f"{'DU' if dur >= 0.25 else 'hep'}")
    print(f"  Tong thoi gian nhay duoc / chu ky = "
          f"{100*sum(g[-1]-g[0] for g in groups)/PERIOD:.0f}%")
else:
    print("  !!! KHONG co cua so nao nhay duoc — can chinh lai")

print()
print("=" * 76)
print("4. DU DAY — Di Vat 3")
GATE_EDGE = (182.0, 6.0)
R3 = (178.5, 7.0)
d = math.hypot(GATE_EDGE[0] - R3[0], GATE_EDGE[1] - R3[1])
print(f"  Gờ cổng ({GATE_EDGE}) | Di Vat 3 {R3} | khoang cach {d:.2f} unit")
print(f"  Day toi da 4.00 -> {'OK' if d <= 4.0 else 'VUOT'} | "
      f"nguong do 3.75 -> {'DO' if d >= 3.75 else 'vang cam'}")

print()
print("=" * 76)
print("5. ARROW BOOSTER cuoi")
AB = (177.5, 6.4)
DIRV, FORCE = (1.0, 0.7), 14.0
n = math.hypot(*DIRV)
v = (FORCE * DIRV[0] / n, FORCE * DIRV[1] / n)
t = (182.0 - AB[0]) / v[0]
y = AB[1] + v[1] * t - 0.5 * G * t * t
print(f"  Dat {AB}, huong {DIRV}, luc {FORCE} -> v=({v[0]:.2f},{v[1]:.2f})")
print(f"  Tai X=182 (mep gờ, mat Y=6.00): t={t:.3f}s, Y={y:.2f} -> "
      f"{'OK' if y >= 6.0 else 'THAP HON MAT GỜ'}")

print()
print("=" * 76)
print("6. THOI LUONG MAN")
dist = 0.0
segs = [("A", 0, 36), ("B", 36, 64), ("C", 64, 100), ("D", 100, 130),
        ("E", 130, 176), ("F", 176, 200)]
for name, a, b in segs:
    print(f"  Chang {name}: X {a:3d} -> {b:3d}  ({b-a:3d} unit)")
print(f"  Tong 200 unit. Chay lien tuc o 8 u/s = {200/RUN:.0f}s; "
      f"thuc te co dung cho + chet lai -> 105-120s (dung bao cao)")

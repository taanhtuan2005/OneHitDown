# -*- coding: utf-8 -*-
"""BANG SO LIEU CHOT cua Man 5 — nguon duy nhat cho tai lieu."""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

G = 3.5 * 9.81
JUMP, DJ, RUN = 15.5, 13.5, 8.0
H1 = JUMP ** 2 / (2 * G)
H2 = H1 + DJ ** 2 / (2 * G)
T1 = 2 * JUMP / G
R1 = RUN * T1
PH = 1.55
BALL_R = 0.8
HEAD = 4.0 + PH
BODY = 0.425

print("=" * 80)
print("A. TAM NHay (PlayerController: jumpForce 15.5, doubleJump 13.5,")
print("   gravityScale 3.5, moveSpeed 8)")
print(f"   Nhay don : cao {H1:.2f} | xa {R1:.2f} | thoi gian {T1:.2f}s")
print(f"   Nhay doi : cao {H2:.2f}")
print(f"   Gioi han ho an toan (theo bao cao): 3.00 unit")

print()
print("=" * 80)
print("B. BA CON LAC")
pen = [
    ("SpikedBall_01", (21.0, 15.0), 9.5, 55.0, 1.2, 0.0),
    ("SpikedBall_02", (45.0, 15.0), 8.0, 55.0, 2.4, 0.0),
    ("SpikedBall_03", (55.0, 15.0), 8.0, 55.0, 2.4, math.pi / 2),
]
for name, (px, py), arm, mx, sp, ph in pen:
    low = py - arm - BALL_R
    half = arm * math.sin(math.radians(mx))
    per = 2 * math.pi / sp
    cosv = (py - HEAD - BALL_R) / arm
    if cosv >= 1.0:
        dang = 0.0
    elif cosv <= -1.0:
        dang = half
    else:
        ad = math.degrees(math.acos(cosv))
        dang = arm * math.sin(math.radians(min(ad, mx)))
    print(f"  {name}: pivot ({px},{py}) arm {arm} goc {mx} speed {sp} phase {ph:.4f}")
    print(f"     day cau thap nhat Y={low:.2f} | dau nguoi Y={HEAD:.2f} -> "
          f"{'GIET duoc' if low < HEAD else 'cach %+.2f (khong giet)' % (low-HEAD)}")
    print(f"     quet toan phan X {px-half:.2f} .. {px+half:.2f} | chu ky {per:.2f}s")
    print(f"     vung GIET duoc nguoi dung yen: X {px-dang:.2f} .. {px+dang:.2f} "
          f"(rong {2*dang:.2f})")

print()
print("=" * 80)
print("C. CHANG A — kich ban chay")
A = pen[0]
px, py, arm, mx, sp, ph = A[1][0], A[1][1], A[2], A[3], A[4], A[5]
cosv = (py - HEAD - BALL_R) / arm
ad = math.degrees(math.acos(cosv))
half = arm * math.sin(math.radians(ad))
need = 2 * half / RUN
per = 2 * math.pi / sp
frac = (2 * math.asin(min(1.0, ad / mx))) / math.pi
win = (1 - frac) * per / 2
print(f"  vung nguy hiem X {px-half:.2f} .. {px+half:.2f} (rong {2*half:.2f} unit)")
print(f"  chay het can {need:.2f}s | cua so an toan {win:.2f}s | bien {win-need:+.2f}s")
print(f"  chu ky {per:.2f}s | {100*(1-frac):.0f}% thoi gian an toan")
print(f"  => DE: nguoi choi chi can chay theo sau qua cau la qua")

print()
print("=" * 80)
print("D. CAC KHOANG TRONG / BE SUP")
print("  Chang A: ho 2 unit (14->16), nhay don xa 7.22 -> OK")
print("  Chang B: 2 ho 6 unit (42->48, 52->58) -> OK, bien 1.22")
print("  Chang C: 5 be sup, mat be Y=5.06")
xsC = [72.5, 76.1, 79.7, 83.3, 87.0]
pts = [70.0] + xsC + [90.0]
for i in range(len(pts) - 1):
    d = pts[i + 1] - pts[i]
    print(f"     {pts[i]:6.2f} -> {pts[i+1]:6.2f} = {d:4.2f} {'OK' if d <= R1 else 'VUOT'}")
print("  Chang E: 12 be sup, mat be Y=4.31, cach nhau 3.70")
xsE = [135.0 + 3.7 * i for i in range(12)]
ptsE = [134.0] + xsE + [172.0]
worst = max(ptsE[i+1] - ptsE[i] for i in range(len(ptsE) - 1))
print(f"     chang dai nhat = {worst:.2f} unit (tam nhay 7.22) -> OK, bien {R1-worst:.2f}")
print("  Chang F: ho 176->182 = 6 unit tu be One-Way Y=5.4 len go Y=6.0 -> OK")

print()
print("=" * 80)
print("E. BA DI VAT")
print("  Di Vat 1 (21.0, 6.20): trong vung quet con lac 01, phai canh nhip")
print(f"     day cau quet qua Y=6.20 tai X=21 -> nguoi choi phai nhay khi cau o xa")
print("  Di Vat 2 (76.1, 6.80): tren be sup P2 (mat be 5.06), cao hon 1.74")
print(f"     nhay don cao {H1:.2f} -> OK")
print("  Di Vat 3 (179.5, 8.60): lo lung tren ho F")
t = (182.0 - 179.5) / RUN
y = 6.0 + JUMP * t - 0.5 * G * t * t
print(f"     tu mep go (182, 6.0) nhay trai: tai X=179.5 Y={y:.2f} -> cham duoc (lech {abs(y-8.6):.2f})")
d = math.hypot(182.0 - 179.5, 6.0 - 8.6)
print(f"     du day khi cham: {d:.2f} unit (max 4.00) -> {'OK' if d <= 4.0 else 'VUOT'}")
print(f"     nguong mau: xanh <3.00 | vang cam 3.00-3.75 | do >=3.75 -> "
      f"{'DO' if d >= 3.75 else 'VANG CAM'}")

print()
print("=" * 80)
print("F. CHANG D — tran thap")
print(f"  Tran Y=9.0 cao 2 -> day tran Y=8.0 | dau nguoi Y={HEAD:.2f} -> "
      f"khoang trong {8.0-HEAD:.2f} unit")
print(f"  Nhay don can {H1:.2f} -> {'VUA DU' if H1 <= 8.0-HEAD else 'KHONG DU'}")
print(f"  Nhay doi can {H2:.2f} -> KHONG DU => bi tuoc Nhay Doi trong chang D")

print()
print("=" * 80)
print("G. THOI LUONG")
segs = [("A", 0, 36), ("B", 36, 64), ("C", 64, 100), ("D", 100, 130),
        ("E", 130, 176), ("F", 176, 200)]
tot = 0
for n, a, b in segs:
    t2 = (b - a) / RUN
    tot += t2
    print(f"  {n}: {b-a:3d} unit = {t2:5.1f}s chay lien")
print(f"  Tong: {tot:.0f}s chay lien | thuc te co dung cho + chet -> 105-120s")

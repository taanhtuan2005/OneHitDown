# -*- coding: utf-8 -*-
"""Mo hinh DUNG: nguoi choi CHAY (khong dung yen) tu x0 den x1, tim thoi diem xuat phat."""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

RUN = 8.0
PH = 1.55
BALL_R = 0.8
BODY_HALF = 0.425


def ball(px, py, arm, mx, sp, ph, t):
    a = math.sin(t * sp + ph) * math.radians(mx)
    return (px + arm * math.sin(a), py - arm * math.cos(a))


def safe_at(pends, t, x, foot_y):
    for (px, py, arm, mx, sp, ph) in pends:
        bx, by = ball(px, py, arm, mx, sp, ph, t)
        if by - BALL_R < foot_y + PH and abs(bx - x) < BALL_R + BODY_HALF:
            return False
    return True


def run_through(pends, x0, x1, foot_y, jump_at=None, samples=3000):
    """Tra ve danh sach t0 ma nguoi choi chay tu x0->x1 khong bi dap."""
    sp = pends[0][4]
    period = 2 * math.pi / sp
    dur = (x1 - x0) / RUN
    good = []
    for i in range(samples):
        t0 = i * period / samples
        ok = True
        for k in range(41):
            u = k / 40.0
            t = t0 + u * dur
            x = x0 + (x1 - x0) * u
            foot = foot_y
            if jump_at is not None and jump_at[0] <= u <= jump_at[1]:
                # dang nhay: chan di len theo quy dao parabol
                G = 3.5 * 9.81
                tj = (u - jump_at[0]) * dur
                foot = foot_y + 15.5 * tj - 0.5 * G * tj * tj
            if not safe_at(pends, t, x, foot):
                ok = False
                break
        if ok:
            good.append(t0)
    return period, dur, good


def summarize(label, period, dur, good, samples=3000):
    if not good:
        print(f"  {label}: KHONG co thoi diem nao chay qua duoc")
        return False
    # gom thanh khoang lien tuc (co tinh vong tron)
    groups, cur = [], [good[0]]
    step = period / samples
    for t in good[1:]:
        if t - cur[-1] < step * 2:
            cur.append(t)
        else:
            groups.append(cur); cur = [t]
    groups.append(cur)
    if len(groups) > 1 and groups[0][0] < step * 2 and groups[-1][-1] > period - step * 2:
        groups[0] = groups[-1] + groups[0]
        groups.pop()
    total = sum(g[-1] - g[0] for g in groups)
    print(f"  {label}: chay het {dur:.2f}s | {len(groups)} cua so | "
          f"tong {total:.2f}s / chu ky {period:.2f}s ({100*total/period:.0f}%)")
    for g in groups:
        print(f"      xuat phat t={g[0]:5.2f} -> {g[-1]:5.2f}  ({g[-1]-g[0]:4.2f}s)")
    return True


print("=" * 78)
print("CHANG A — con lac 01: arm 10, goc 32, speed 1.2")
A = [(21.0, 15.0, 10.0, 32.0, 1.2, 0.0)]
per, dur, good = run_through(A, 14.0, 30.0, 4.0)
summarize("Chay bo X 14 -> 30", per, dur, good)

print()
print("  Thu phuong an KHAC: nguoi choi dung cho o X=14 (ngoai tam quet)")
per, dur, good2 = run_through(A, 14.0, 27.5, 4.0)
summarize("Chay bo X 14 -> 27.5", per, dur, good2)

print()
print("  Phuong an 3: nguoi choi DUNG YEN o X=14 roi chay khi cau o xa nhat")
print("     cau o xa nhat ben trai tai t = 0.25*T =", f"{0.25*per:.2f}s (X=15.70)")
print("     => chay tu t=1.31s (sau khi cau bat dau di sang phai)")

print()
print("=" * 78)
print("CHANG B — con lac 02 & 03 (arm 8, goc 55, speed 2.4) — KHONG giet duoc")
B = [(45.0, 15.0, 8.0, 55.0, 2.4, 0.0),
     (55.0, 15.0, 8.0, 55.0, 2.4, math.pi / 2)]
lowB = 15.0 - 8.0 - BALL_R
print(f"  day cau thap nhat Y={lowB:.2f} | dau nguoi Y={4.0+PH:.2f} -> "
      f"CACH {lowB-(4.0+PH):.2f} unit => KHONG BAO GIO giet duoc nguoi dung tren san")
per, dur, good = run_through(B, 42.0, 48.0, 4.0)
summarize("Nhay qua ho trai 42 -> 48", per, dur, good)

print()
print("=" * 78)
print("KET LUAN CHO TAI LIEU")
print("  Chang A: con lac 01 GIET duoc nguoi dung yen (day cau Y=4.20 < dau 5.55).")
print("           Nguoi choi phai CHAY theo sau qua cau, khong duoc dung lai.")
print("  Chang B: con lac 02/03 KHONG giet duoc (day cau Y=6.20, cach dau 0.65).")
print("           => BAY NGUY TRANG. Nguy hiem that su la 2 ho rong 6 unit.")
print("  Chang C: 5 be sup, moi chang 3.6 unit, mat be Y=5.06.")
print("  Chang D: tran thap Y=8.0 -> khong nhay doi duoc.")
print("  Chang E: 12 be sup, moi chang 3.7 unit, mat be Y=4.31.")
print("  Chang F: Di Vat 3 ngoai tam nhay -> can Du Day hoac nhay doi chinh xac.")

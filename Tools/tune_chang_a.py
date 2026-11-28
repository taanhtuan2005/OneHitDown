# -*- coding: utf-8 -*-
"""Tim tham so con lac Chang A sao cho: dung yen = chet, nhung CHAY QUA duoc de dang."""
import math
import sys
sys.stdout.reconfigure(encoding='utf-8')

RUN = 8.0
PH = 1.55
BALL_R = 0.8
BODY = 0.425
HEAD = 4.0 + PH
G = 3.5 * 9.81


def sweep(px, arm, mx):
    h = arm * math.sin(math.radians(mx))
    return px - h, px + h


def analyse(px, pivy, arm, mx, sp):
    """Tra ve (dai vung nguy hiem, chu ky, so cua so chay qua)."""
    period = 2 * math.pi / sp
    danger_x = None
    # tim goc ma tai do day cau = dau nguoi
    cosv = (pivy - HEAD - BALL_R) / arm
    if cosv >= 1.0:
        return None                      # cau khong bao gio xuong toi dau
    if cosv <= -1.0:
        ang_d = 180.0
    else:
        ang_d = math.degrees(math.acos(cosv))
    if ang_d >= mx:
        danger_half = arm * math.sin(math.radians(mx))
    else:
        danger_half = arm * math.sin(math.radians(ang_d))
    danger_x = (px - danger_half, px + danger_half)
    width = danger_x[1] - danger_x[0]
    need = width / RUN
    # thoi gian cau o trong vung nguy hiem
    # angle(t) = mx * sin(sp*t); nguy hiem khi |angle| <= ang_d
    if ang_d >= mx:
        frac_danger = 1.0
    else:
        frac_danger = (2 * math.asin(ang_d / mx)) / math.pi
    safe_frac = 1.0 - frac_danger
    # so cua so / chu ky = 2, moi cua so dai safe_frac*period/2
    win = safe_frac * period / 2.0
    return dict(width=width, need=need, period=period, win=win,
                safe=safe_frac, danger=danger_x, ang_d=ang_d)


print("=" * 84)
print("TIM THAM SO CHO CON LAC CHANG A (tutorial — phai DE, khong duoc bat kha thi)")
print(f"{'arm':>5}{'goc':>6}{'speed':>7}{'vung nguy hiem':>18}{'can':>7}"
      f"{'cua so':>8}{'%an toan':>10}{'ket luan':>16}")
cands = []
for arm in [9.0, 9.5, 10.0, 10.5, 11.0]:
    for mx in [45, 50, 55, 60, 65, 70]:
        for sp in [1.0, 1.2, 1.4, 1.6, 1.8]:
            r = analyse(21.0, 15.0, arm, mx, sp)
            if r is None:
                continue
            margin = r['win'] - r['need']
            cands.append((margin, arm, mx, sp, r))
            ok = margin > 0.35
            if 0.30 <= margin <= 1.60:
                print(f"{arm:5.1f}{mx:6d}{sp:7.1f}"
                      f"{'%6.2f..%5.2f' % r['danger']:>18}"
                      f"{r['need']:7.2f}{r['win']:8.2f}{r['safe']*100:9.0f}%"
                      f"{('OK bien %+.2f' % margin):>16}")

print()
cands.sort(key=lambda c: -c[0])
print("TOP 8 bien an toan lon nhat (de nhat):")
for m, arm, mx, sp, r in cands[:8]:
    print(f"  arm={arm} goc={mx} speed={sp} | vung {r['danger'][0]:.2f}..{r['danger'][1]:.2f} "
          f"| can {r['need']:.2f}s | cua so {r['win']:.2f}s | bien {m:+.2f}s")

print()
print("=" * 84)
print("CHOT: arm=10.5, goc=55, speed=1.2  (tutorial: cham, rong, de doc)")
CH = analyse(21.0, 15.0, 10.5, 55.0, 1.2)
print(f"  vung nguy hiem X {CH['danger'][0]:.2f} .. {CH['danger'][1]:.2f} "
      f"(rong {CH['width']:.2f} unit)")
print(f"  chay het can {CH['need']:.2f}s | cua so an toan {CH['win']:.2f}s "
      f"| bien {CH['win']-CH['need']:+.2f}s")
print(f"  chu ky {CH['period']:.2f}s | % thoi gian an toan {CH['safe']*100:.0f}%")
print(f"  day cau thap nhat Y = {15.0-10.5-0.8:.2f} | dau nguoi Y = {HEAD:.2f} -> "
      f"{'GIET nguoi dung yen' if 15.0-10.5-0.8 < HEAD else 'khong giet'}")
print(f"  quet ngang X {sweep(21.0,10.5,55.0)[0]:.2f} .. {sweep(21.0,10.5,55.0)[1]:.2f}")

print()
print("=" * 84)
print("DOI CHIEU: con lac Chang B (arm 8, goc 55, speed 2.4)")
B = analyse(45.0, 15.0, 8.0, 55.0, 2.4)
lowB = 15.0 - 8.0 - 0.8
print(f"  day cau thap nhat Y = {lowB:.2f} | dau nguoi Y = {HEAD:.2f} -> "
      f"CACH {lowB-HEAD:+.2f} => KHONG giet duoc nguoi dung tren san")
print(f"  => con lac B chi de DOA. Day la BAY NGUY TRANG co chu dich.")

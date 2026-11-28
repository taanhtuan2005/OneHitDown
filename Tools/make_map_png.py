# -*- coding: utf-8 -*-
"""Ve so do man 5 bang PIL — ban do mat bang co chu giai (thay ban do ASCII)."""
import math
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

from PIL import Image, ImageDraw, ImageFont

OUT = r'C:\Users\Window 11\AppData\Local\Temp\ohd_gdd5\map_level5.png'

W, H = 2100, 900
ML, MR = 100, 70
PLOT_TOP, PLOT_BOT = 130, 620

X0, X1 = 0.0, 200.0
Y_TOP, Y_BOT = 16.0, 0.0
plot_w = W - ML - MR
plot_h = PLOT_BOT - PLOT_TOP


def px(x):
    return ML + (x - X0) / (X1 - X0) * plot_w


def py(y):
    return PLOT_TOP + (Y_TOP - y) / (Y_TOP - Y_BOT) * plot_h


def load_font(size, bold=False):
    cands = [r'C:\Windows\Fonts\segoeuib.ttf' if bold else r'C:\Windows\Fonts\segoeui.ttf',
             r'C:\Windows\Fonts\arialbd.ttf' if bold else r'C:\Windows\Fonts\arial.ttf']
    for c in cands:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


f_tiny = load_font(16)
f_small = load_font(18)
f_sec = load_font(17, True)
f_head = load_font(24, True)

img = Image.new('RGB', (W, H), (255, 249, 252))
d = ImageDraw.Draw(img)

C_STONE = (46, 134, 128)
C_STONE_E = (26, 92, 88)
C_PLAT = (176, 118, 66)
C_PLAT_E = (110, 68, 34)
C_GOLD = (230, 188, 76)
C_GOLD_E = (152, 118, 28)
C_PIT = (60, 24, 42)
C_CEIL = (74, 62, 92)
C_CEIL_E = (38, 30, 52)
C_DANGER = (198, 42, 70)
C_SAFE = (154, 146, 172)
C_SPIKE = (212, 216, 226)
C_SAW = (206, 210, 222)
C_WIND = (118, 200, 240)
C_RELIC = (250, 202, 44)

# --- khung troi ---------------------------------------------------------
d.rectangle([px(0), py(16), px(200), py(0)], fill=(252, 232, 244))

# --- tran Y 15..16 ------------------------------------------------------
for a, b in ((0, 30), (36, 58), (64, 118), (124, 162), (168, 200)):
    d.rectangle([px(a), py(16), px(b), py(15)], fill=C_CEIL, outline=C_CEIL_E)

# --- tran thap chang D Y 8..10 -----------------------------------------
d.rectangle([px(106), py(10), px(122), py(8)], fill=C_CEIL, outline=C_CEIL_E)

# --- mat san Y 0..4 -----------------------------------------------------
for a, b in ((0, 14), (16, 36), (36, 42), (48, 52), (58, 70), (90, 100),
             (100, 130), (130, 134), (182, 200)):
    d.rectangle([px(a), py(4), px(b), py(0)], fill=C_STONE, outline=C_STONE_E)

# --- be sup chang C -----------------------------------------------------
for x in (72.5, 76.1, 79.7, 83.3, 87.0):
    d.rectangle([px(x - 1.0), py(4.0), px(x + 1.0), py(3.375)], fill=C_PLAT, outline=C_PLAT_E)
# --- be sup chang E -----------------------------------------------------
for i in range(12):
    x = 135.0 + 3.7 * i
    d.rectangle([px(x - 1.0), py(4.0), px(x + 1.0), py(3.375)], fill=C_PLAT, outline=C_PLAT_E)

# --- be one-way vang Y 5.4 ---------------------------------------------
d.rectangle([px(172), py(5.4), px(176), py(5.15)], fill=C_GOLD, outline=C_GOLD_E)

# --- go cong Y 6 --------------------------------------------------------
d.rectangle([px(182), py(6), px(200), py(5.75)], fill=C_STONE, outline=C_STONE_E)

# --- vuc ----------------------------------------------------------------
for a, b in ((14, 16), (42, 48), (52, 58), (70, 90), (134, 176), (176, 182)):
    d.rectangle([px(a), py(1.3), px(b), py(0)], fill=C_PIT)
    xx = int(px(a)) + 5
    while xx < int(px(b)) - 6:
        d.line([xx, py(1.1), xx + 8, py(0.6)], fill=(186, 54, 84), width=2)
        xx += 15

# --- duong tham chieu chieu cao dau nhan vat Y = 5.55 -------------------
yy = py(5.55)
xx = px(0)
while xx < px(200):
    d.line([xx, yy, xx + 10, yy], fill=(160, 120, 140), width=1)
    xx += 18
d.text((px(0) + 4, yy - 4), 'Y = 5.55 (đầu nhân vật)', font=f_tiny,
       fill=(150, 110, 132), anchor='lb')

# --- con lac ------------------------------------------------------------
# (X truc treo, chieu dai day, goc toi da, giet duoc nguoi dung yen?)
PENDS = [(21.0, 9.5, 55, True), (45.0, 8.0, 55, False), (55.0, 8.0, 55, False)]
PIVOT_Y = 15.0
for (cx, arm, ang, lethal) in PENDS:
    col = C_DANGER if lethal else C_SAFE
    for sgn in (-1, 1):
        a = math.radians(ang * sgn)
        ex = cx + math.sin(a) * arm
        ey = PIVOT_Y - math.cos(a) * arm
        # duong dut net toi vi tri cuc dai
        steps = 14
        for s in range(steps):
            if s % 2:
                continue
            t0, t1 = s / steps, (s + 1) / steps
            d.line([px(cx + (ex - cx) * t0), py(PIVOT_Y + (ey - PIVOT_Y) * t0),
                    px(cx + (ex - cx) * t1), py(PIVOT_Y + (ey - PIVOT_Y) * t1)],
                   fill=col, width=2)
        r = 11
        d.ellipse([px(ex) - r, py(ey) - r, px(ex) + r, py(ey) + r],
                  fill=col, outline=(90, 30, 44) if lethal else (90, 84, 106))
    # day thang dung + qua cau o diem thap nhat
    bx, by = cx, PIVOT_Y - arm
    d.line([px(cx), py(PIVOT_Y), px(bx), py(by)], fill=col, width=3)
    r = 14
    d.ellipse([px(bx) - r, py(by) - r, px(bx) + r, py(by) + r],
              fill=col, outline=(90, 30, 44) if lethal else (90, 84, 106), width=2)
    for k in range(8):
        aa = k * math.pi / 4
        d.line([px(bx) + math.cos(aa) * r, py(by) + math.sin(aa) * r,
                px(bx) + math.cos(aa) * (r + 6), py(by) + math.sin(aa) * (r + 6)],
               fill=col, width=2)
    # truc treo
    d.ellipse([px(cx) - 7, py(PIVOT_Y) - 7, px(cx) + 7, py(PIVOT_Y) + 7],
              fill=C_CEIL, outline=C_CEIL_E, width=2)

# --- gai ----------------------------------------------------------------
for x0, n in ((29.0, 3), (102.0, 3), (126.0, 3), (156.0, 5)):
    for k in range(n):
        bx = x0 + k * 1.0
        d.polygon([(px(bx), py(4.0)), (px(bx + 0.5), py(5.0)), (px(bx + 1.0), py(4.0))],
                  fill=C_SPIKE, outline=(92, 96, 112))

# --- cua ----------------------------------------------------------------
for cx, cy in ((89.0, 7.5), (108.0, 5.6), (114.0, 7.2), (124.0, 5.2), (184.5, 10.2)):
    r = 14
    d.ellipse([px(cx) - r, py(cy) - r, px(cx) + r, py(cy) + r],
              fill=C_SAW, outline=(96, 100, 118), width=3)
    for k in range(10):
        aa = k * math.pi / 5
        d.line([px(cx), py(cy), px(cx) + math.cos(aa) * r, py(cy) + math.sin(aa) * r],
               fill=(96, 100, 118), width=2)

# --- bong bong day khi --------------------------------------------------
for bx, by in ((150.0, 5.8), (155.0, 6.4), (160.0, 7.0), (177.5, 6.4)):
    r = 11
    d.ellipse([px(bx) - r, py(by) - r, px(bx) + r, py(by) + r],
              fill=C_WIND, outline=(40, 120, 170), width=2)
    d.polygon([(px(bx) - 5, py(by) + 2), (px(bx), py(by) - 6), (px(bx) + 5, py(by) + 2)],
              fill=(255, 255, 255))

# --- co vat -------------------------------------------------------------
for num, rx, ry in (('1', 21.0, 6.2), ('2', 76.1, 6.8), ('3', 179.5, 8.6)):
    r = 15
    d.ellipse([px(rx) - r, py(ry) - r, px(rx) + r, py(ry) + r],
              fill=C_RELIC, outline=(150, 110, 10), width=3)
    d.text((px(rx), py(ry)), num, font=f_tiny, fill=(62, 42, 0), anchor='mm')

# --- cong than ----------------------------------------------------------
gx, gy = 194.0, 7.4
d.rectangle([px(gx) - 27, py(gy) - 27, px(gx) + 27, py(gy) + 27],
            fill=C_GOLD, outline=C_GOLD_E, width=3)
d.text((px(gx), py(gy)), 'EXIT', font=f_tiny, fill=(62, 44, 0), anchor='mm')

# --- truc X -------------------------------------------------------------
axis_y = PLOT_BOT + 18
d.line([px(0), axis_y, px(200), axis_y], fill=(126, 116, 146), width=2)
for x in range(0, 201, 10):
    h = 11 if x % 50 == 0 else 6
    d.line([px(x), axis_y, px(x), axis_y + h], fill=(126, 116, 146), width=2)
    if x % 20 == 0:
        d.text((px(x), axis_y + 15), str(x), font=f_tiny, fill=(94, 88, 110), anchor='ma')

# --- dai chang ----------------------------------------------------------
SEC = [(0, 36, 'A', 'Cổng Vào Đền'), (36, 64, 'B', 'Sảnh Con Lắc'),
       (64, 100, 'C', 'Cầu Bệ Sụp'), (100, 130, 'D', 'Hành Lang Gai & Cưa'),
       (130, 176, 'E', 'Chuỗi Sàn Sập'), (176, 200, 'F', 'Cổng Thần')]
band_y = axis_y + 52
for a, b, tag, name in SEC:
    d.line([px(a) + 3, band_y, px(b) - 3, band_y], fill=(184, 20, 95), width=4)
    d.line([px(a) + 3, band_y - 7, px(a) + 3, band_y + 7], fill=(184, 20, 95), width=3)
    d.line([px(b) - 3, band_y - 7, px(b) - 3, band_y + 7], fill=(184, 20, 95), width=3)
    d.text((px((a + b) / 2), band_y + 16), f'{tag} — {name}', font=f_sec,
           fill=(122, 14, 64), anchor='ma')

# --- tieu de ------------------------------------------------------------
d.text((ML, 40), 'SƠ ĐỒ TỔNG THỂ MÀN 5 — LÕI ĐỀN THỜ VUA CỔ ĐẠI', font=f_head,
       fill=(122, 14, 64))
d.text((ML, 74), 'Kích thước 200 × 16 unit · 1 unit = 16 px = 1 ô gạch (PPU 16) · trục X là chiều tiến',
       font=f_small, fill=(120, 108, 132))

# --- chu giai -----------------------------------------------------------
LEG = [
    (C_STONE, 'Thềm đá — mặt trên Y = 4'),
    (C_PLAT, 'Bệ sụp vĩnh viễn (FallingPlatform)'),
    (C_GOLD, 'Bệ One-Way vàng (Y = 5.4)'),
    (C_PIT, 'Vực / Hố Tử Thần (KillZone)'),
    (C_DANGER, 'Con lắc GIẾT được (đáy Y = 4.70)'),
    (C_SAFE, 'Con lắc sượt qua đầu (đáy Y = 6.20)'),
    (C_SPIKE, 'Hàng gai (Spikes)'),
    (C_SAW, 'Cưa xoay (Saw)'),
    (C_WIND, 'Mũi Tên Đẩy Khí (ArrowBooster)'),
    (C_RELIC, 'Dứa — Cổ Vật 1 / 2 / 3'),
]
col_w = 395
row_h = 30
base_y = H - 118
for i, (col, label) in enumerate(LEG):
    cxx = ML + (i % 5) * col_w
    cyy = base_y + (i // 5) * row_h
    d.rectangle([cxx, cyy - 8, cxx + 18, cyy + 8], fill=col, outline=(64, 58, 78))
    d.text((cxx + 26, cyy), label, font=f_tiny, fill=(74, 68, 90), anchor='lm')

img.save(OUT)
print('saved', OUT, img.size, os.path.getsize(OUT), 'bytes')

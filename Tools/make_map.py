# -*- coding: utf-8 -*-
"""Ban do ASCII Man 5 — 1 cot = 2 unit, 100 cot = 200 unit."""
import sys

sys.stdout.reconfigure(encoding='utf-8')

W = 100
SCALE = 2.0


def col(x):
    return max(0, min(W - 1, int(round(x / SCALE))))


def fill(row, x0, x1, ch):
    for i in range(col(x0), col(x1)):
        row[i] = ch


def mark(row, x, ch):
    row[col(x)] = ch


ceil_r = [' '] * W
wall_r = [' '] * W
trap_r = [' '] * W
floor_r = [' '] * W
pit_r = [' '] * W

# --- TRAN (Y = 15) ----------------------------------------------------------
for a, b in ((0, 30), (36, 58), (64, 118), (124, 162), (168, 200)):
    fill(ceil_r, a, b, '=')
for x in (21.0, 45.0, 55.0):
    mark(ceil_r, x, 'o')

# --- TUONG / VAT THE TREO (Y = 10..13) --------------------------------------
for x in (21.0, 45.0, 55.0):
    mark(wall_r, x, '|')
mark(wall_r, 21.0, 'H')          # con lac 01 ha thap — nguy hiem
fill(wall_r, 106, 122, 'T')      # tran thap chang D

# --- VAT THE TREN MAT SAN (Y = 5..9) ----------------------------------------
for x in (30.0, 103.0, 127.0, 158.0):
    mark(trap_r, x, '^')         # gai
for x in (89.0, 108.0, 114.0, 124.0, 184.5):
    mark(trap_r, x, '@')         # cua
for x in (150.0, 155.0, 160.0, 177.5):
    mark(trap_r, x, '>')         # bong bong day khi
mark(trap_r, 194.0, 'E')         # Cong Than
fill(trap_r, 172, 176, '=')      # be one-way vang

# --- MAT SAN (Y = 4) --------------------------------------------------------
for a, b in ((0, 14), (16, 36), (36, 42), (48, 52), (58, 70), (90, 100),
             (100, 130), (130, 134), (182, 200)):
    fill(floor_r, a, b, '#')
fill(floor_r, 70, 90, '%')       # 5 be sup chang C
fill(floor_r, 134, 176, '%')     # 12 be sup chang E

# --- VUC --------------------------------------------------------------------
for a, b in ((14, 16), (42, 48), (52, 58), (70, 90), (134, 176), (176, 182)):
    fill(pit_r, a, b, '~')

# --- CO VAT (ve sau cung de khong bi de) ------------------------------------
mark(trap_r, 21.0, '1')
mark(trap_r, 76.1, '2')
mark(trap_r, 179.5, '3')

# --- IN ---------------------------------------------------------------------
L = []
L.append('Y=15  ' + ''.join(ceil_r))
L.append('Y=11  ' + ''.join(wall_r))
L.append('Y= 6  ' + ''.join(trap_r))
L.append('Y= 4  ' + ''.join(floor_r))
L.append('Y= 1  ' + ''.join(pit_r))

axis = [' '] * W
for x in range(0, 191, 10):
    s = str(x)
    c = col(x)
    for k, ch in enumerate(s):
        if c + k < W:
            axis[c + k] = ch
L.append('      ' + ''.join(axis))

band = [' '] * W
for a, b, ch in ((0, 36, 'A'), (36, 64, 'B'), (64, 100, 'C'),
                 (100, 130, 'D'), (130, 176, 'E'), (176, 200, 'F')):
    band[col((a + b) / 2.0)] = ch
L.append('      ' + ''.join(band))

for ln in L:
    print(ln)
print()
print('WIDTH', len(L[0]))

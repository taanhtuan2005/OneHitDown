# -*- coding: utf-8 -*-
"""Sinh so do ASCII cho Man 5 tu danh sach doi tuong that."""
import sys
sys.stdout.reconfigure(encoding='utf-8')

W = 100          # 1 ky tu = 2 unit  ->  200 unit
H = 16           # Y = 15 .. 0
SCALE = 2.0

LEDGES = [
    ("A1", 0, 14, 4), ("A2", 17, 28, 4), ("B1", 28, 34, 4),
    ("B2", 40, 62, 4), ("C1", 65, 70, 4), ("C2", 90, 100, 4),
    ("D1", 100, 130, 4), ("F1", 164, 182, 8), ("F2", 187, 200, 8),
]
ONEWAY = [(34, 40, 6.0), (48, 54, 6.5)]
CEILINGS = [(0, 28, 15), (28, 65, 15), (65, 100, 15), (100, 130, 15),
            (130, 164, 15), (164, 200, 16), (106, 122, 9)]
PITS = [(14, 17), (34, 40), (62, 65), (70, 90), (130, 164), (182, 187)]
PENDULUMS = [(22, 14, 8), (45, 15, 10), (57, 15, 10)]
SAWS = [(89.0, 7.5), (108, 5.6), (114, 7.2), (124, 5.2), (184.5, 10.2)]
SPIKEROWS = [(103, 4.5, 3), (127, 4.5, 3), (71, 1.0, 5), (76, 1.0, 5),
             (81, 1.0, 5), (86, 1.0, 5)]
FALLING = [(72.5, 5.0), (76.1, 6.2), (79.7, 5.2), (83.3, 6.4), (87.0, 5.0),
           (131, 4.0), (133, 4.0), (135, 4.0), (137, 4.0), (139, 4.0),
           (141, 4.0), (143, 4.0), (145, 4.0), (147, 4.0)]
ARROWS = [(150.0, 5.8), (155.0, 6.4), (160.0, 7.0)]
RELICS = [(51.0, 8.8), (76.1, 8.2), (184.5, 11.2)]
START = (3.0, 4.1)
GATE = (194.0, 9.4)

grid = [[' '] * W for _ in range(H)]


def cx(x):
    return int(round(x / SCALE))


def cy(y):
    return H - 1 - int(round(y))


def put(x, y, ch, force=True):
    c, r = cx(x), cy(y)
    if 0 <= c < W and 0 <= r < H:
        if force or grid[r][c] == ' ':
            grid[r][c] = ch


def fill_col(x0, x1, ytop, ch='#'):
    for x in range(int(x0), int(x1) + 1):
        for y in range(0, int(ytop) + 1):
            put(x, y, ch)


def fill_row(x0, x1, y, ch):
    for x in range(int(x0), int(x1) + 1):
        put(x, y, ch)


for _name, x0, x1, ytop in LEDGES:
    fill_col(x0, x1 - 1, ytop)
for x0, x1, y in ONEWAY:
    fill_row(x0, x1 - 1, y, '=')
for x0, x1, y in CEILINGS:
    fill_row(x0, x1 - 1, y, '=')
for x0, x1 in PITS:
    fill_row(x0, x1 - 1, 1, '~')
for px, py, arm in PENDULUMS:
    put(px, py, 'o')
    put(px, py - arm * 0.35, '|')
    put(px, py - arm * 0.7, '|')
    put(px, py - arm, 'O')
for sx, sy in SAWS:
    put(sx, sy, 'x')
for sx, sy, n in SPIKEROWS:
    for i in range(n):
        put(sx + i, sy, '^')
for fx, fy in FALLING:
    put(fx, fy, '%')
for ax, ay in ARROWS:
    put(ax, ay, '>')
for rx, ry in RELICS:
    put(rx, ry, '*')
put(START[0], START[1], 'S')
put(GATE[0], GATE[1], 'G')

lines = []
for r in range(H):
    y = H - 1 - r
    lines.append(f"Y={y:>2d} |" + "".join(grid[r]) + "|")

# truc X: 1 ky tu = 2 unit
axis_top = "     |" + "".join(
    (str(int(i * SCALE // 10) % 10) if (i % 5 == 0) else ' ') for i in range(W)) + "|"
axis_bot = "     |" + "".join(
    ("|" if (i % 10 == 0) else ' ') for i in range(W)) + "|"
tens = "      " + "".join(
    (f"{int(i*SCALE):<10d}"[:10] if (i % 5 == 0) else "") for i in range(W))
# don gian hon: in moc moi 20 unit
marks = [' '] * W
for x in range(0, 201, 20):
    c = x // 2
    if c < W:
        s = str(x)
        for k, ch in enumerate(s):
            if c + k < W:
                marks[c + k] = ch

print("=" * 108)
print(axis_top)
print(axis_bot)
for ln in lines:
    print(ln)
print("     |" + "".join(marks) + "|")
print("=" * 108)
print("Do dai moi dong:", len(lines[0]))

# -*- coding: utf-8 -*-
"""Render cac trang PDF thanh PNG de kiem tra bo cuc."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

import pymupdf

pdf = r'C:\Users\Window 11\AppData\Local\Temp\ohd_gdd5\design5.pdf'
outdir = r'C:\Users\Window 11\AppData\Local\Temp\ohd_gdd5\pages'
os.makedirs(outdir, exist_ok=True)
for f in os.listdir(outdir):
    os.remove(os.path.join(outdir, f))

d = pymupdf.open(pdf)
print('pages:', d.page_count)
for i, page in enumerate(d):
    pix = page.get_pixmap(dpi=110)
    p = os.path.join(outdir, f'p{i+1:02d}.png')
    pix.save(p)
    print(p, pix.width, 'x', pix.height)
d.close()

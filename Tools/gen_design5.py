# -*- coding: utf-8 -*-
"""Driver: chay gdd_p1 -> gdd_p2 -> gdd_p3 roi luu Docs/design5.docx."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import gdd_base as G

# ba module nay tu ghi vao cung mot Document trong gdd_base
import gdd_p1  # noqa: F401
import gdd_p2  # noqa: F401
import gdd_p3  # noqa: F401

os.makedirs(os.path.dirname(G.OUT_DOCX), exist_ok=True)
G.doc.save(G.OUT_DOCX)

# dem so trang uoc luong + so paragraph
print('Saved:', G.OUT_DOCX)
print('Size  :', os.path.getsize(G.OUT_DOCX), 'bytes')
print('Paras :', len(G.doc.paragraphs))
print('Tables:', len(G.doc.tables))

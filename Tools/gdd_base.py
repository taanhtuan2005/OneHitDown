# -*- coding: utf-8 -*-
"""Sinh Docs/design5.docx roi chuyen sang .doc bang Word COM."""
import math
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT_DOCX = r"D:\TKGame\OneHitDown\Docs\design5.docx"
CONCEPT = r"C:\Users\Window 11\AppData\Local\Temp\ohd_gdd5\concept_level5.png"

INK = RGBColor(0x14, 0x14, 0x14)
PINK = RGBColor(0xB8, 0x14, 0x5F)
DEEP = RGBColor(0x7A, 0x0E, 0x40)
GREY = RGBColor(0x55, 0x55, 0x55)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.top_margin = Cm(1.45)
sec.bottom_margin = Cm(1.35)
sec.left_margin = Cm(1.9)
sec.right_margin = Cm(1.5)

st = doc.styles['Normal']
st.font.name = 'Times New Roman'
st.font.size = Pt(9.8)
st.font.color.rgb = INK
st.paragraph_format.space_after = Pt(2)
st.paragraph_format.line_spacing = 1.0
_rpr = st.element.get_or_add_rPr()
_rf = OxmlElement('w:rFonts')
_rf.set(qn('w:ascii'), 'Times New Roman')
_rf.set(qn('w:hAnsi'), 'Times New Roman')
_rf.set(qn('w:eastAsia'), 'Times New Roman')
_rpr.append(_rf)


def P(text='', size=9.8, bold=False, italic=False, color=INK, align=None,
      before=0, after=2, indent=0.0, first=None, spacing=1.0):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = spacing
    if indent:
        pf.left_indent = Cm(indent)
    if first is not None:
        pf.first_line_indent = Cm(first)
    if align is not None:
        p.alignment = align
    if text:
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.bold = bold
        r.italic = italic
        r.font.color.rgb = color
    return p


def H1(text, num=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(8)
    pf.space_after = Pt(3)
    pf.keep_with_next = True
    if num:
        r0 = p.add_run(num + '  ')
        r0.font.size = Pt(12.5)
        r0.bold = True
        r0.font.color.rgb = PINK
    r = p.add_run(text)
    r.font.size = Pt(12.5)
    r.bold = True
    r.font.color.rgb = PINK
    pr = p._p.get_or_add_pPr()
    bdr = OxmlElement('w:pBdr')
    bt = OxmlElement('w:bottom')
    bt.set(qn('w:val'), 'single')
    bt.set(qn('w:sz'), '8')
    bt.set(qn('w:space'), '1')
    bt.set(qn('w:color'), 'B8145F')
    bdr.append(bt)
    pr.append(bdr)
    return p


def H2(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(6)
    pf.space_after = Pt(2)
    pf.keep_with_next = True
    r = p.add_run(text)
    r.font.size = Pt(10.8)
    r.bold = True
    r.font.color.rgb = DEEP
    return p


def B(text, prefix=None, level=0):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.45 + 0.45 * level)
    pf.first_line_indent = Cm(-0.32)
    pf.space_after = Pt(1.5)
    pf.line_spacing = 1.0
    r = p.add_run('•  ' if level == 0 else '–  ')
    r.font.size = Pt(9.8)
    if prefix:
        rb = p.add_run(prefix)
        rb.font.size = Pt(9.8)
        rb.bold = True
    r2 = p.add_run(text)
    r2.font.size = Pt(9.8)
    return p


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear')
    sh.set(qn('w:color'), 'auto')
    sh.set(qn('w:fill'), hexcolor)
    tcPr.append(sh)


def T(headers, rows, widths, font=7.6, hfill='B8145F', zebra='FCEFF5',
      align_left_from=1):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, htxt in enumerate(headers):
        c = t.rows[0].cells[i]
        shade(c, hfill)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0.5)
        p.paragraph_format.space_after = Pt(0.5)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(htxt)
        r.font.size = Pt(font)
        r.bold = True
        r.font.color.rgb = WHITE
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for ci, val in enumerate(row):
            if ri % 2 == 1:
                shade(cells[ci], zebra)
            p = cells[ci].paragraphs[0]
            p.paragraph_format.space_before = Pt(0.5)
            p.paragraph_format.space_after = Pt(0.5)
            p.paragraph_format.line_spacing = 1.0
            if ci >= align_left_from:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(str(val))
            r.font.size = Pt(font)
    for ci, w in enumerate(widths):
        for row in t.rows:
            row.cells[ci].width = Cm(w)
    return t


def CODE(lines, size=6.8):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(2)
    pf.space_after = Pt(2)
    pf.line_spacing = 0.98
    pf.left_indent = Cm(0.15)
    pr = p._p.get_or_add_pPr()
    sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear')
    sh.set(qn('w:color'), 'auto')
    sh.set(qn('w:fill'), 'F6F2F4')
    pr.append(sh)
    for i, ln in enumerate(lines):
        r = p.add_run(ln)
        r.font.size = Pt(size)
        r.font.name = 'Consolas'
        rp = r._element.get_or_add_rPr()
        fo = OxmlElement('w:rFonts')
        fo.set(qn('w:ascii'), 'Consolas')
        fo.set(qn('w:hAnsi'), 'Consolas')
        rp.append(fo)
        if i < len(lines) - 1:
            r.add_break()
    return p


def NOTE(text, label='GHI CHÚ'):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.25)
    pf.space_before = Pt(3)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.0
    pr = p._p.get_or_add_pPr()
    bdr = OxmlElement('w:pBdr')
    lf = OxmlElement('w:left')
    lf.set(qn('w:val'), 'single')
    lf.set(qn('w:sz'), '20')
    lf.set(qn('w:space'), '5')
    lf.set(qn('w:color'), 'B8145F')
    bdr.append(lf)
    pr.append(bdr)
    sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear')
    sh.set(qn('w:color'), 'auto')
    sh.set(qn('w:fill'), 'FDF3F8')
    pr.append(sh)
    r = p.add_run(label + '  ')
    r.font.size = Pt(8.4)
    r.bold = True
    r.font.color.rgb = PINK
    r2 = p.add_run(text)
    r2.font.size = Pt(8.4)
    return p


def PB():
    doc.add_page_break()

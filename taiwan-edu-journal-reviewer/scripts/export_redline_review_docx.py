#!/usr/bin/env python3
"""Generate SSCI Q1-Q2 & TSSCI Editor-in-Chief Redline Review & Response Table Word (.docx).

Provides reusable functions and a --self-test CLI for taiwan-edu-journal-reviewer.
"""
import argparse
import os
import sys
import tempfile
import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from docx.shared import Inches, Pt, RGBColor

RED_PRIMARY = RGBColor(192, 0, 0)     # #C00000 Editor Redline
INK_DARK = RGBColor(30, 41, 59)       # #1E293B Body Ink
HEADER_HEX = "1E3A5F"                 # Academic Navy Header
RED_TINT_HEX = "FDEDEC"               # Soft Red Tint for Revision Cells


def set_cell_shading(cell, fill_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def add_redline_comparison_table(doc: docx.Document, rows_data: list[tuple[str, str, str]]):
    """Add a 3-column [Original | Redline Diagnosis | Redline Replacement] table with w:tblHeader and w:cantSplit."""
    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    headers = ["原稿段落 (Original Manuscript)", "編輯主委紅字診斷 (Ontology / Epistemology / Methodology)", "紅字可直接替換改寫示範 (Minor Revision to Accept)"]
    widths = [Inches(1.8), Inches(2.1), Inches(2.6)]

    hdr_row = table.rows[0]
    hdr_row._tr.get_or_add_trPr().append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    hdr_row._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    for idx, text in enumerate(headers):
        cell = hdr_row.cells[idx]
        cell.width = widths[idx]
        set_cell_shading(cell, HEADER_HEX)
        p = cell.paragraphs[0]
        r = p.add_run(text)
        r.font.bold = True
        r.font.size = Pt(10.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    for orig_txt, diag_txt, rev_txt in rows_data:
        row = table.add_table_row() if hasattr(table, "add_table_row") else table.add_row()
        row._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        for idx, val in enumerate((orig_txt, diag_txt, rev_txt)):
            c = row.cells[idx]
            c.width = widths[idx]
            if idx in (1, 2):
                set_cell_shading(c, RED_TINT_HEX)
            p = c.paragraphs[0]
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.15
            r = p.add_run(val)
            r.font.size = Pt(10.5)
            r.font.color.rgb = RED_PRIMARY if idx in (1, 2) else INK_DARK
            if idx == 1:
                r.font.bold = True
    return table


def run_self_test(out_docx: str = os.path.join(tempfile.gettempdir(), "redline_review_selftest.docx")) -> int:
    doc = docx.Document()
    h = doc.add_heading("SSCI Q1–Q2 & TSSCI 編輯主委紅字審閱與修訂對照表 (Self-Test)", level=1)
    for r in h.runs:
        r.font.color.rgb = RED_PRIMARY
    add_redline_comparison_table(
        doc,
        [
            (
                "本研究證明了 AI 徹底解決學障生的寫作困難。",
                "【🔴 認識論因果武斷】單一個案質性研究不可宣稱「證明」與「徹底解決」。",
                "研究結果初步顯示，在結構化語音轉文字與反向驗證鷹架支持下，研究參與者得以緩和低階轉錄負荷，並浮現修正生成內容之自主契機。",
            )
        ],
    )
    os.makedirs(os.path.dirname(os.path.abspath(out_docx)), exist_ok=True)
    doc.save(out_docx)
    print(f"PASS: export_redline_review_docx self-test saved to {out_docx}")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Export Redline Review Word Document.")
    parser.add_argument("--self-test", action="store_true", help="Run built-in self-test.")
    parser.add_argument("--out", default=os.path.join(tempfile.gettempdir(), "redline_review_selftest.docx"), help="Output path.")
    args = parser.parse_args()
    if args.self_test:
        sys.exit(run_self_test(args.out))
    print("export_redline_review_docx loaded Ready. Pass --self-test to verify.")

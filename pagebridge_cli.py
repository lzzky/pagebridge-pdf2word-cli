#!/usr/bin/env python3
"""PageBridge Open CLI (MIT) — Quick offline PDF inspection & text-to-DOCX export.

For the full Bilingual Batch Web Studio, Smart Reflow + Layout Hybrid Merger,
macOS Apple Vision / RapidOCR / Tesseract OCR, and Claude/Cursor MCP Server:
https://ylanspark40.gumroad.com/l/pagebridge-pdf2word-pro
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def inspect_pdf(pdf_path: Path) -> dict:
    import pymupdf
    doc = pymupdf.open(str(pdf_path))
    try:
        text_pages = 0
        scanned_pages = 0
        for p in doc:
            chars = sum(1 for c in (p.get_text("text") or "") if c.isalnum())
            if chars >= 20:
                text_pages += 1
            else:
                scanned_pages += 1
        meta = doc.metadata or {}
        return {
            "file": pdf_path.name,
            "pages": doc.page_count,
            "title": (meta.get("title") or "").strip() or pdf_path.stem,
            "text_pages": text_pages,
            "scanned_pages": scanned_pages,
            "needs_ocr": scanned_pages > 0,
        }
    finally:
        doc.close()


def convert_basic(pdf_path: Path, docx_path: Path) -> int:
    import pymupdf
    from docx import Document

    pdf = pymupdf.open(str(pdf_path))
    doc = Document()
    try:
        for idx, page in enumerate(pdf):
            if idx > 0:
                doc.add_page_break()
            for block in page.get_text("blocks"):
                text = str(block[4]).strip()
                if text:
                    doc.add_paragraph(text)
        docx_path.parent.mkdir(parents=True, exist_ok=True)
        doc.save(str(docx_path))
        return pdf.page_count
    finally:
        pdf.close()


def main() -> int:
    parser = argparse.ArgumentParser(description="PageBridge Open CLI — Offline PDF inspection & basic DOCX export.")
    parser.add_argument("input", help="Path to local PDF file")
    parser.add_argument("-o", "--output", help="Output .docx path (default: next to input)")
    parser.add_argument("--inspect", action="store_true", help="Inspect page counts and scanned-page detection as JSON")
    args = parser.parse_args()

    src = Path(args.input).expanduser()
    if not src.is_file():
        print(f"File not found: {src}", file=sys.stderr)
        return 2
    if args.inspect:
        print(json.dumps(inspect_pdf(src), ensure_ascii=False, indent=2))
        return 0
    out = Path(args.output).expanduser() if args.output else src.with_suffix(".docx")
    pages = convert_basic(src, out)
    print(f"Exported {pages} text page(s) to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

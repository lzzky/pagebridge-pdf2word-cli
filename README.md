# pagebridge-pdf2word-cli

Offline Python CLI for inspecting PDF files (page count, embedded text vs. image-only pages) and converting readable text layers into `.docx` files locally without sending documents to a third-party server.

## Requirements

Python 3.9+, `pymupdf`, and `python-docx`.

```bash
pip install pymupdf python-docx
```

## Usage

Check whether a PDF contains selectable text or scanned images before converting:

```bash
python3 pagebridge_cli.py contract.pdf --inspect
```

Export text layers to a `.docx` file:

```bash
python3 pagebridge_cli.py contract.pdf -o contract.docx
```

## Scope and limits

This script reads the PDF text layer directly via PyMuPDF and writes plain paragraphs (one per text block, with page breaks) to `python-docx`. It does not run OCR on image-only scans, reconstruct multi-column slides, or embed vector charts. On mixed documents where some pages are scanned images, `--inspect` reports which pages have no text layer so you know before running a conversion.

If you need local OCR (Apple Vision on macOS, RapidOCR, or Tesseract), table and image reflow, `pdf2docx` layout mode, batch queuing, or an MCP server for Claude Desktop and Cursor, those live in the separate paid build ([PageBridge PDF-to-Word Pro](https://ylanspark40.gumroad.com/l/pagebridge-pdf2word-pro), $19 one-time).

## License

MIT (`LICENSE`).

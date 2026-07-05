# PDF to Word Converter

A small CLI tool that converts PDF files into Word (`.docx`) documents by
extracting their text, built on [pypdf](https://pypi.org/project/pypdf/) and
[python-docx](https://python-docx.readthedocs.io/).

## Install

```bash
pip install -r requirements.txt
```

## Usage

Convert a single PDF:

```bash
python -m pdf2word.cli resume.pdf -o converted/
```

Batch-convert every PDF in a directory:

```bash
python -m pdf2word.cli ./pdfs -o ./docx-output
```

Skip inserting a Word page break between each original PDF page:

```bash
python -m pdf2word.cli resume.pdf --no-page-breaks
```

### Options

| Flag | Description |
| --- | --- |
| `input` | A PDF file or a directory of PDFs (positional). |
| `-o`, `--output-dir` | Output directory (default: `./converted`). |
| `--no-page-breaks` | Don't insert a page break between each PDF page in the output `.docx`. |

Files with no extractable text (e.g. scanned/image-only PDFs with no text
layer) are skipped with a warning rather than producing an empty document.

## Tests

```bash
pip install -r requirements-dev.txt
python -m unittest discover tests
```

## Status

Working: text extraction per page, `.docx` generation with page breaks,
batch directory conversion, graceful skipping of non-text (scanned) PDFs.

Next up: OCR fallback (via `pytesseract`) for scanned PDFs, and preserving
basic formatting (bold/italic/headings) instead of plain paragraphs.

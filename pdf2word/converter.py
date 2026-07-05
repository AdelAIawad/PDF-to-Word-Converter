"""Extract text from a PDF and write it into a .docx, page by page."""

from pathlib import Path
from typing import List

from docx import Document
from pypdf import PdfReader


def extract_pages(src: Path) -> List[List[str]]:
    """Return the PDF's text as a list of pages, each a list of non-empty paragraphs."""
    reader = PdfReader(str(src))
    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        paragraphs = [line.strip() for line in text.splitlines() if line.strip()]
        pages.append(paragraphs)
    return pages


def convert_pdf_to_docx(src: Path, dest_dir: Path, page_breaks: bool = True) -> Path:
    """Convert a single PDF file to a .docx with the same base name.

    Returns the path to the written .docx file. Raises ValueError if the PDF
    contains no extractable text (e.g. it's a scanned image with no text layer).
    """
    pages = extract_pages(src)
    if not any(pages):
        raise ValueError(
            f"No extractable text found in {src.name} — it may be a scanned/image-only PDF."
        )

    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_path = dest_dir / f"{src.stem}.docx"

    document = Document()
    for page_index, paragraphs in enumerate(pages):
        for paragraph in paragraphs:
            document.add_paragraph(paragraph)
        if page_breaks and page_index < len(pages) - 1:
            document.add_page_break()

    document.save(dest_path)
    return dest_path

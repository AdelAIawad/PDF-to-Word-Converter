import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from docx import Document
from fpdf import FPDF

from pdf2word.converter import convert_pdf_to_docx, extract_pages


def _make_pdf(path: Path, pages_text):
    pdf = FPDF()
    for text in pages_text:
        pdf.add_page()
        pdf.set_font("Helvetica", size=12)
        for line in text.splitlines():
            pdf.cell(0, 10, line, new_x="LMARGIN", new_y="NEXT")
    pdf.output(str(path))


class ConvertPdfTests(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = Path(__file__).resolve().parent / "_tmp"
        self.tmp_dir.mkdir(exist_ok=True)
        self.out_dir = self.tmp_dir / "out"

    def tearDown(self):
        for f in self.tmp_dir.rglob("*"):
            if f.is_file():
                f.unlink()
        for d in sorted(self.tmp_dir.rglob("*"), reverse=True):
            if d.is_dir():
                d.rmdir()
        self.tmp_dir.rmdir()

    def test_extract_pages_returns_text_per_page(self):
        src = self.tmp_dir / "two_page.pdf"
        _make_pdf(src, ["Hello World", "Second Page Line"])
        pages = extract_pages(src)
        self.assertEqual(len(pages), 2)
        self.assertIn("Hello World", pages[0])
        self.assertIn("Second Page Line", pages[1])

    def test_convert_writes_readable_docx(self):
        src = self.tmp_dir / "resume.pdf"
        _make_pdf(src, ["Adel Alawad", "Software Engineer"])
        dest = convert_pdf_to_docx(src, self.out_dir)
        self.assertTrue(dest.exists())
        document = Document(dest)
        text = "\n".join(p.text for p in document.paragraphs)
        self.assertIn("Adel Alawad", text)
        self.assertIn("Software Engineer", text)

    def test_page_breaks_can_be_disabled(self):
        src = self.tmp_dir / "one.pdf"
        _make_pdf(src, ["Only page"])
        dest = convert_pdf_to_docx(src, self.out_dir, page_breaks=False)
        self.assertTrue(dest.exists())

    def test_raises_on_empty_pdf(self):
        src = self.tmp_dir / "blank.pdf"
        pdf = FPDF()
        pdf.add_page()
        pdf.output(str(src))
        with self.assertRaises(ValueError):
            convert_pdf_to_docx(src, self.out_dir)


if __name__ == "__main__":
    unittest.main()

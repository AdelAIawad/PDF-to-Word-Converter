import argparse
import sys
from pathlib import Path

from .converter import convert_pdf_to_docx


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pdf2word",
        description="Convert PDF files to Word (.docx) documents by extracting their text.",
    )
    parser.add_argument("input", type=Path, help="A PDF file or a directory of PDF files.")
    parser.add_argument(
        "-o", "--output-dir", type=Path, default=Path("converted"),
        help="Directory to write .docx files into (default: ./converted)",
    )
    parser.add_argument(
        "--no-page-breaks", action="store_true",
        help="Don't insert a Word page break between each PDF page.",
    )
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)

    if not args.input.exists():
        print(f"error: input path does not exist: {args.input}", file=sys.stderr)
        return 1

    pdfs = [args.input] if args.input.is_file() else sorted(args.input.glob("*.pdf"))
    if not pdfs:
        print(f"error: no PDF files found at {args.input}", file=sys.stderr)
        return 1

    converted, skipped = 0, 0
    for src in pdfs:
        try:
            dest = convert_pdf_to_docx(src, args.output_dir, page_breaks=not args.no_page_breaks)
            print(f"{src} -> {dest}")
            converted += 1
        except ValueError as exc:
            print(f"skipping {src}: {exc}", file=sys.stderr)
            skipped += 1

    print(f"\nConverted {converted} file(s) into {args.output_dir}/" + (f" ({skipped} skipped)" if skipped else ""))
    return 0 if converted else 1


if __name__ == "__main__":
    sys.exit(main())

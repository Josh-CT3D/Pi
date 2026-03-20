#!/usr/bin/env python3
"""
CT3D PDF → Markdown Batch Converter
Converts all PDFs in PDF_SOURCE_DIR to markdown files in OUTPUT_DIR.
Uses pymupdf4llm for reliable table/image handling without GPU requirement.

Usage:
    pip install pymupdf4llm
    python3 convert_pdfs.py
"""

import pathlib
import sys

# ── CONFIG ─────────────────────────────────────────────────────────────────────
PDF_SOURCE_DIR = pathlib.Path("/Users/matthewhinman/Projects/Pi Technical Data")
OUTPUT_DIR     = pathlib.Path(__file__).parent / "memory" / "library"
# ───────────────────────────────────────────────────────────────────────────────

def main():
    try:
        import pymupdf4llm
    except ImportError:
        print("ERROR: pymupdf4llm not installed.")
        print("Run: pip install pymupdf4llm")
        sys.exit(1)

    if not PDF_SOURCE_DIR.exists():
        print(f"ERROR: PDF source directory not found: {PDF_SOURCE_DIR}")
        sys.exit(1)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    pdfs = sorted(PDF_SOURCE_DIR.glob("*.pdf")) + sorted(PDF_SOURCE_DIR.glob("*.PDF"))

    if not pdfs:
        print(f"No PDFs found in: {PDF_SOURCE_DIR}")
        sys.exit(1)

    print(f"Found {len(pdfs)} PDFs → converting to {OUTPUT_DIR}\n")

    success, failed = [], []

    for i, pdf_path in enumerate(pdfs, 1):
        out_file = OUTPUT_DIR / (pdf_path.stem + ".md")

        # Skip already converted
        if out_file.exists():
            print(f"[{i:>3}/{len(pdfs)}] SKIP (exists): {pdf_path.name}")
            success.append(pdf_path.name)
            continue

        print(f"[{i:>3}/{len(pdfs)}] Converting: {pdf_path.name} ...", end=" ", flush=True)

        try:
            md_text = pymupdf4llm.to_markdown(str(pdf_path))
            out_file.write_text(md_text, encoding="utf-8")
            print("✓")
            success.append(pdf_path.name)
        except Exception as e:
            print(f"✗  ({e})")
            failed.append((pdf_path.name, str(e)))

    # Summary
    print(f"\n{'─'*60}")
    print(f"  Converted: {len(success)}/{len(pdfs)}")
    if failed:
        print(f"  Failed ({len(failed)}):")
        for name, err in failed:
            print(f"    • {name}: {err}")
    print(f"  Output:    {OUTPUT_DIR}")
    print(f"{'─'*60}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
PDF Text Extractor for Academic Literature Annotation
Supports both English and Chinese academic papers.
Outputs structured JSON with section detection.
Also organizes all related files in the annotation folder.
"""

import json
import sys
import re
import shutil
from pathlib import Path
from typing import Dict, List, Optional


def extract_text_pypdf2(pdf_path: str) -> tuple[List[Dict], str]:
    """Extract text using PyPDF2 (fallback)"""
    try:
        import PyPDF2
        sections = []
        current_section = "Front Matter"
        current_content = []
        page_num = 0
        raw_text_lines = []

        with open(pdf_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                page_num += 1
                text = page.extract_text()
                raw_text_lines.append(f"--- Page {page_num} ---")
                raw_text_lines.append(text)
                lines = text.split('\n')

                # Detect section headers
                for line in lines:
                    line = line.strip()
                    if is_section_header(line):
                        if current_content:
                            sections.append({
                                "section": current_section,
                                "content": "\n".join(current_content),
                                "page": page_num
                            })
                        current_section = line
                        current_content = []
                    elif line:
                        current_content.append(line)

            # Don't forget the last section
            if current_content:
                sections.append({
                    "section": current_section,
                    "content": "\n".join(current_content),
                    "page": page_num
                })

        raw_text = "\n\n".join(raw_text_lines)
        return sections, raw_text
    except ImportError:
        return None, None


def extract_text_pdfplumber(pdf_path: str) -> tuple[List[Dict], str]:
    """Extract text using pdfplumber (preferred for better layout)"""
    try:
        import pdfplumber
        sections = []
        current_section = "Abstract"
        current_content = []
        page_num = 0
        raw_text_lines = []

        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_num += 1
                text = page.extract_text() or ""
                raw_text_lines.append(f"--- Page {page_num} ---")
                raw_text_lines.append(text)
                lines = text.split('\n')

                for line in lines:
                    line = line.strip()
                    if is_section_header(line):
                        if current_content:
                            sections.append({
                                "section": current_section,
                                "content": "\n".join(current_content),
                                "page": page_num
                            })
                        current_section = line
                        current_content = []
                    elif line:
                        current_content.append(line)

            # Last section
            if current_content:
                sections.append({
                    "section": current_section,
                    "content": "\n".join(current_content),
                    "page": page_num
                })

        raw_text = "\n\n".join(raw_text_lines)
        return sections, raw_text
    except ImportError:
        return None, None


def is_section_header(line: str) -> bool:
    """Detect if a line is a section header"""
    if not line or len(line) > 100:
        return False

    # Common section patterns (English and Chinese)
    section_patterns = [
        r'^abstract$', r'^introduction$', r'^literature review$',
        r'^methodology$', r'^methods$', r'^results$', r'^discussion$',
        r'^conclusion$', r'^conclusions$', r'^references$', r'^acknowledgments$',
        r'^摘要$', r'^引言$', r'^文献综述$', r'^研究方法$',
        r'^结果$', r'^讨论$', r'^结论$', r'^参考文献$',
        r'^\d+\.\s+[A-Z][a-z]+',  # Numbered sections like "1. Introduction"
        r'^[A-Z][A-Z\s]{5,50}$',  # All caps headers
    ]

    line_upper = line.upper()
    for pattern in section_patterns:
        if re.match(pattern, line, re.IGNORECASE):
            return True

    # Check for common academic header patterns
    # Short lines that are all title case or all caps
    if 3 <= len(line.split()) <= 8:
        words = line.split()
        if all(w[0].isupper() for w in words if w):
            return True

    return False


def extract_metadata(sections: List[Dict]) -> Dict:
    """Extract basic metadata from the paper"""
    metadata = {
        "title": "Unknown Title",
        "authors": [],
        "year": None,
        "language": "english"
    }

    # Try to extract from first section (usually contains title)
    if sections:
        first_lines = sections[0].get("content", "").split('\n')[:10]

        # Detect language
        chinese_char_count = sum(1 for line in first_lines for c in line if '\u4e00' <= c <= '\u9fff')
        if chinese_char_count > 20:
            metadata["language"] = "chinese"

        # Try to find year
        for line in first_lines:
            year_match = re.search(r'\b(19|20)\d{2}\b', line)
            if year_match:
                metadata["year"] = year_match.group()
                break

        # First line is often the title
        if first_lines:
            potential_title = first_lines[0].strip()
            if len(potential_title) > 5 and len(potential_title) < 200:
                metadata["title"] = potential_title

    return metadata


def create_output_folder(pdf_path: str, metadata: Dict) -> Path:
    """Create output folder based on paper metadata"""
    pdf_name = Path(pdf_path).stem

    # Try to create a meaningful folder name
    if metadata.get("authors"):
        first_author = metadata["authors"][0].split()[-1] if metadata["authors"] else "Author"
    else:
        # Extract from PDF name
        first_author = pdf_name.split('_')[0] if '_' in pdf_name else pdf_name[:20]

    year = metadata.get("year", "XXXX")
    short_title = re.sub(r'[^\w\s-]', '', metadata.get("title", ""))[:30]
    short_title = re.sub(r'\s+', '_', short_title)

    folder_name = f"{first_author}_{year}_{short_title}_Annotation"
    output_dir = Path.cwd() / folder_name
    output_dir.mkdir(exist_ok=True)

    return output_dir


def organize_files(pdf_path: str, output_dir: Path, raw_text: str, output_data: Dict):
    """Organize all related files in the annotation folder"""
    pdf_path_obj = Path(pdf_path)

    # Copy original PDF to annotation folder
    pdf_dest = output_dir / "original.pdf"
    try:
        shutil.copy2(pdf_path, pdf_dest)
        print(f"Copied PDF to: {pdf_dest}")
    except Exception as e:
        print(f"Warning: Could not copy PDF file: {e}")

    # Save raw extracted text for reference
    txt_path = output_dir / "extracted_content.txt"
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(raw_text)
    print(f"Saved raw text to: {txt_path}")

    # Save structured JSON for re-processing
    json_path = output_dir / "extracted_content.json"
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)
    print(f"Saved JSON to: {json_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python extract_pdf.py <pdf_path> [output_dir]")
        sys.exit(1)

    pdf_path = sys.argv[1]
    output_arg = sys.argv[2] if len(sys.argv) > 2 else None

    if not Path(pdf_path).exists():
        print(f"Error: PDF file not found: {pdf_path}")
        sys.exit(1)

    # Try different extraction methods
    sections = None
    raw_text = None

    # Try pdfplumber first (better for layout preservation)
    sections, raw_text = extract_text_pdfplumber(pdf_path)

    # Fallback to PyPDF2
    if not sections:
        sections, raw_text = extract_text_pypdf2(pdf_path)

    if not sections:
        print("Error: Could not extract PDF text. Please install pdfplumber or PyPDF2.")
        print("Install with: pip install pdfplumber")
        sys.exit(1)

    # Extract metadata
    metadata = extract_metadata(sections)

    # Create output folder
    if output_arg:
        output_dir = Path(output_arg)
        output_dir.mkdir(exist_ok=True)
    else:
        output_dir = create_output_folder(pdf_path, metadata)

    # Prepare output data
    output_data = {
        "metadata": metadata,
        "sections": sections
    }

    # Organize all files
    organize_files(pdf_path, output_dir, raw_text, output_data)

    print(f"\n{'='*60}")
    print(f"Successfully extracted and organized files!")
    print(f"{'='*60}")
    print(f"Sections: {len(sections)}")
    print(f"Title: {metadata['title']}")
    print(f"Language: {metadata['language']}")
    print(f"\nAnnotation folder: {output_dir}")
    print(f"Folder contents:")
    print(f"  - original.pdf              (Original PDF file)")
    print(f"  - extracted_content.txt     (Raw extracted text)")
    print(f"  - extracted_content.json    (Structured data for re-processing)")
    print(f"\nNext: Generate annotation.html in this folder")


if __name__ == "__main__":
    main()

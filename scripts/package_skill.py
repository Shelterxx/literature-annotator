#!/usr/bin/env python3
"""
Simple skill packager - creates a .skill file (zip archive)
"""

import sys
import zipfile
from pathlib import Path

def package_skill(skill_path: str) -> str:
    """Package a skill directory into a .skill file"""
    skill_dir = Path(skill_path)
    if not skill_dir.exists():
        print(f"Error: Skill directory not found: {skill_path}")
        sys.exit(1)

    skill_name = skill_dir.name
    output_file = skill_dir.parent / f"{skill_name}.skill"

    # Files to include in the package
    files_to_include = [
        "SKILL.md",
        "scripts/extract_pdf.py",
        "scripts/package_skill.py",
        "assets/template.html",
        "assets/template_worksheet.html",
        "evals/evals.json"
    ]

    with zipfile.ZipFile(output_file, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for file_path in files_to_include:
            full_path = skill_dir / file_path
            if full_path.exists():
                zipf.write(full_path, file_path)
                print(f"Added: {file_path}")
            else:
                print(f"Warning: {file_path} not found, skipping")

    print(f"\nSkill packaged successfully: {output_file}")
    return str(output_file)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python package_skill.py <skill_path>")
        sys.exit(1)

    package_skill(sys.argv[1])

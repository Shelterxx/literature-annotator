# Literature Annotator

A powerful academic literature annotation tool for Claude Code that creates professional dual-column HTML files with color-coded analysis for PDF papers.

## Features

- **Dual Annotation Modes**:
  - **Argument Analysis Mode**: 5-color highlighting system (Yellow=Thesis, Red=Concepts, Blue=Evidence, Green=Concession/Rebuttal, Purple=Methodology)
  - **Worksheet Q&A Mode**: Question-based color coding with custom question sets

- **Professional Output**:
  - Dual-column layout with original text and Chinese annotations
  - Sticky section navigation
  - Color-coded highlights matching annotation cards
  - Beautiful typography (Lora serif for text, IBM Plex Sans for UI)

- **Smart Organization**:
  - Auto-creates annotation folders for each paper
  - Preserves original PDF, extracted text, and structured JSON
  - HTML output with complete analysis

## Installation

1. Copy this skill to your Claude Code skills directory:
```bash
git clone https://github.com/Shelterxx/literature-annotator.git ~/.claude/skills/literature-annotator
```

2. Or manually place the `literature-annotator` folder in:
   - **Windows**: `C:\Users\[username]\.claude\skills\`
   - **Mac/Linux**: `~/.claude/skills/`

## Usage

### Basic Usage

Simply ask Claude to annotate a paper:

```
"Please annotate this paper: [path to PDF]"
```

Claude will prompt you to choose:
- **Annotation Mode**: Argument Analysis or Worksheet Q&A
- **For Worksheet mode**: List of questions to answer

### Example Prompts

**Argument Analysis Mode:**
```
"Analyze the argument structure of this paper and create a dual-column annotation"
```

**Worksheet Q&A Mode:**
```
"Create a worksheet annotation for this paper with these questions:
Q1: What is the main research question?
Q2: What methods were used?
Q3: What are the key findings?
Q4: What are the limitations?"
```

### Output Structure

Each annotation creates a new folder:
```
Author_Year_Title_Annotation/
├── annotation.html          # Main annotated HTML output
├── original.pdf            # Copy of original PDF
├── extracted_content.txt   # Raw extracted text
└── extracted_content.json  # Structured JSON for re-processing
```

## File Structure

```
literature-annotator/
├── SKILL.md               # Main skill documentation
├── README.md              # This file
├── assets/
│   ├── template.html              # Argument analysis template
│   └── template_worksheet.html    # Worksheet Q&A template
├── scripts/
│   └── extract_pdf.py     # PDF text extraction script
└── evals/
    └── evals.json        # Test cases for skill evaluation
```

## Color Legend

### Argument Analysis Mode
| Color | Meaning |
|-------|---------|
| 🟡 Yellow | Core Thesis - Main arguments and central claims |
| 🔴 Red | Key Concepts - Important terminology, definitions |
| 🔵 Blue | Evidence - Data, statistics, experimental results |
| 🟢 Green | Concession/Rebuttal - Counterarguments addressed |
| 🟣 Purple | Methodology - Research methods, experimental design |

### Worksheet Q&A Mode
| Question | Color |
|----------|-------|
| Q1 | Yellow |
| Q2 | Red |
| Q3 | Blue |
| Q4 | Green |
| Q5 | Purple |
| Q6+ | Custom colors |

## Requirements

- Python 3.6+ (for PDF extraction)
- PyPDF2 or pdfplumber (install via `pip install PyPDF2 pdfplumber`)

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This skill is provided as-is for academic and educational purposes.

## Acknowledgments

Designed for researchers, students, and academics who need detailed reading notes and argument analysis of scholarly papers.

---

**GitHub**: https://github.com/Shelterxx/literature-annotator

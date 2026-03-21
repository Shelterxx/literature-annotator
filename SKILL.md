---
name: literature-annotator
description: Academic literature annotation tool that creates dual-column HTML files with color-coded analysis. Use this skill whenever the user asks to annotate, analyze, or add comments to academic papers, PDFs, or scholarly articles. Also trigger when user wants to create reading notes, argument structure analysis, worksheet Q&A annotations, or detailed paper summaries with highlighting. The skill automatically creates a new folder for each paper and generates a professionally formatted HTML output with Chinese annotations. Supports two modes: (1) Argument Analysis with 5 dimensions, or (2) Worksheet Q&A with question-based highlighting.
---

# Literature Annotator

A tool for creating detailed, dual-column annotated HTML files from academic PDF papers. Supports two annotation modes for different use cases.

## When to Use This Skill

Trigger this skill when the user:
- Wants to annotate or add reading notes to an academic paper
- Asks for argument structure analysis of a PDF
- Needs worksheet-style annotations with question-based highlighting
- Wants to create reading materials from scholarly articles
- Mentions creating "双栏批注" (dual-column annotations), "论文批注", "阅读作业", or similar Chinese terms
- Needs to answer specific reading comprehension questions on a paper

## Mode Selection

This skill supports **two annotation modes**. **Always ask the user which mode they prefer** before proceeding:

### Mode 1: Argument Analysis (论证分析模式)
Use when analyzing paper's argument structure independently.

**Features:**
- 5-color highlighting system based on argument dimensions
- Bottom overview with logic skeleton and argument strengths/weaknesses

**Color Legend:**
- 🟡 **Yellow (核心论点)**: Main arguments and central claims
- 🔴 **Red (关键概念)**: Important terminology, definitions, frameworks
- 🔵 **Blue (实证证据)**: Data, statistics, experimental results
- 🟢 **Green (让步反驳)**: Counterarguments, limitations addressed
- 🟣 **Purple (方法论)**: Research methods, experimental design

### Mode 2: Worksheet Q&A (阅读作业模式)
Use when user has specific questions to answer about the paper.

**Features:**
- Color-coded highlighting per question (Q1, Q2, Q3...)
- Bottom worksheet answer index with detailed analysis per question
- Annotations reference which question each paragraph addresses

**Input Required:**
- List of questions (Q1, Q2, Q3...) that need to be answered
- Each question gets assigned a unique color

---

## Core Workflow (Common to Both Modes)

### 1. Gather Required Information

**Always collect from user:**
- **PDF file path** or paste paper text directly
- **Mode selection**: Argument Analysis OR Worksheet Q&A
- **For Worksheet mode**: List of questions to be answered
- **Optional**: Course/week information, title if not in PDF

### 2. Extract and Parse Paper Content

Use the Python script to extract text from PDF (if file provided):

```bash
python scripts/extract_pdf.py <path-to-pdf> <output-dir>
```

This will:
- Extract text with section structure preserved
- Detect sections (abstract, introduction, methods, results, discussion, conclusion)
- Handle both English and Chinese content
- Save structured JSON output

**OR** if user pastes text directly, parse the pasted content.

### 3. Generate HTML Output

Create the dual-column HTML file with:

#### Top Navigation Bar
- Paper title + course information
- Color legend (5 dimensions for Mode 1, or per-question colors for Mode 2)

#### Sticky Section Navigation
- Links to each major section
- Fixed position while scrolling

#### Dual-Column Layout

**Left Column - Original Paper Text:**
- Preserve original paragraph structure
- Apply color highlighting based on mode
- Use Lora serif font
- Maintain proper heading hierarchy

**Right Column - Chinese Annotations:**
For each corresponding paragraph, include:

**Mode 1 (Argument Analysis):**
1. **段落功能**: Introduce problem, provide evidence, rebut objection, summarize, etc.
2. **逻辑角色**: Position in the overall argument chain
3. **论证技巧**: Notable rhetorical strategies or potential weaknesses

**Mode 2 (Worksheet Q&A):**
1. **段落功能**: What the paragraph does
2. **论证逻辑**: How it builds the argument
3. **题目关联**: Which question(s) this paragraph addresses, at what depth level

#### Bottom Section

**Mode 1 - Argument Structure Overview:**
- Logic Skeleton: Problem → Thesis → Evidence → Rebuttal → Conclusion
- Core Claim: One-sentence summary of author's main position
- Strongest Point: Most compelling argument made
- Weakest Point: Potential vulnerability or limitation

**Mode 2 - Worksheet Answer Index:**
- Dual-column cards for each question
- Color-coded question number badges
- Detailed analysis including: core arguments, key evidence, potential counterarguments/limitations

### 4. Create Output Folder and Organize Files

**Always organize all related files together** in the annotation folder:

Automatically generate a named folder for each paper:
- Format: `<FirstAuthor>_<Year>_<ShortTitle>_Annotation`
- Example: `Dong_2025_Forecasting_Tool_Annotation`

**Folder structure should contain:**
```
AnnotationFolder/
├── annotation.html          # Main annotated HTML output
├── original.pdf            # Copy of original PDF (if applicable)
├── extracted_content.txt   # Raw extracted text from PDF
└── extracted_content.json  # Structured JSON output (for re-processing)
```

**File organization steps:**
1. Create the annotation folder with proper naming convention
2. Copy/move the original PDF file to the folder (rename as `original.pdf`)
3. Save extracted text as `extracted_content.txt` for reference
4. Save structured JSON as `extracted_content.json` for potential re-use
5. Generate the final `annotation.html` in the same folder

This ensures all materials related to one paper stay together for easy reference and re-annotation if needed.

---

## Design Specifications

**IMPORTANT: Use the refined layout style with Lora serif font and gradient highlighting**

```css
/* Fonts */
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400&display=swap');

body {
    font-family: 'IBM Plex Sans', sans-serif;
    background-color: var(--paper-bg);
}

/* Paper text uses Lora serif font */
.paper-content p, .paper-content h2, .paper-content h3 {
    font-family: 'Lora', serif;
}

/* Annotation text uses IBM Plex Sans */
.annotation-card p, .annotation-card h4 {
    font-family: 'IBM Plex Sans', sans-serif;
}

/* CSS Variables - Refined Color System */
:root {
    --navy-dark: #0a1628;
    --navy-light: #1a2744;
    --paper-bg: #f8f6f1;
    --paper-color: #2c2c2c;

    /* Semi-transparent highlight colors for gradient effect */
    --highlight-yellow: rgba(255, 235, 102, 0.5);
    --highlight-red: rgba(255, 138, 128, 0.5);
    --highlight-blue: rgba(138, 180, 248, 0.5);
    --highlight-green: rgba(150, 230, 150, 0.5);
    --highlight-purple: rgba(206, 167, 250, 0.5);

    --border-color: #e0d8c8;
    --annotation-bg: #fefefe;
}

/* GRADIENT HIGHLIGHT STYLE - Use this for highlights */
/* This creates a highlight effect on the bottom 40% of text only */
.hl-yellow { background: linear-gradient(180deg, transparent 60%, var(--highlight-yellow) 60%); }
.hl-red { background: linear-gradient(180deg, transparent 60%, var(--highlight-red) 60%); }
.hl-blue { background: linear-gradient(180deg, transparent 60%, var(--highlight-blue) 60%); }
.hl-green { background: linear-gradient(180deg, transparent 60%, var(--highlight-green) 60%); }
.hl-purple { background: linear-gradient(180deg, transparent 60%, var(--highlight-purple) 60%); }

/* For Worksheet Q&A mode - use solid background with mark tags */
mark.q1 { background: var(--highlight-yellow); padding: 2px 4px; border-radius: 3px; }
mark.q2 { background: var(--highlight-red); padding: 2px 4px; border-radius: 3px; }
mark.q3 { background: var(--highlight-blue); padding: 2px 4px; border-radius: 3px; }
mark.q4 { background: var(--highlight-green); padding: 2px 4px; border-radius: 3px; }
mark.q5 { background: var(--highlight-purple); padding: 2px 4px; border-radius: 3px; }
```

---

## Mode-Specific Templates

### Mode 1: Argument Analysis HTML Structure

**Important**: Use the `section-pair` structure for each paragraph and its annotation:

**CRITICAL LAYOUT NOTES:**
- The entire paper content is wrapped in ONE `.paper-content` container
- Each paragraph+annotation pair is a `.section-pair` with `grid-template-columns: 1fr 1fr`
- The `.section-pair` creates the 2-column layout, NOT the parent container

```html
<!-- Single .paper-content wrapper for the entire document -->
<main class="main-content">
    <div class="paper-content">
        <section id="abstract">
            <h2>Abstract</h2>

            <!-- Each paragraph gets its own section-pair grid -->
            <div class="section-pair">
                <div class="paper-section">
                    <p><span class="hl-yellow">核心论点文本</span> <span class="hl-red">关键概念文本</span> <span class="hl-blue">证据文本</span></p>
                </div>
                <div class="annotation-panel">
                    <div class="annotation-card highlight-thesis">
                        <span class="annotation-label label-function">核心论点</span>
                        <h4>标题</h4>
                        <p><strong>逻辑角色：</strong>段落作用</p>
                        <p>详细批注内容</p>
                        <p class="note">论证技巧</p>
                    </div>
                </div>
            </div>
        </section>
    </div>
</main>
```

**Annotation card types:**
- `highlight-thesis` - 核心论点
- `highlight-evidence` - 实证证据
- `highlight-rebuttal` - 让步/反驳
- `highlight-method` - 方法论
- `highlight-function` - 功能性段落
- `highlight-technique` - 论证技巧
- `highlight-weakness` - 潜在漏洞

**Highlight classes:**
- `.hl-yellow` - 核心论点
- `.hl-red` - 关键概念
- `.hl-blue` - 实证证据
- `.hl-green` - 让步/反驳
- `.hl-purple` - 方法论

### Mode 2: Worksheet Q&A HTML Structure

**CRITICAL: Follow this exact structure for each section-pair:**

```html
<div class="paper-content">
    <section id="abstract">
        <h2>Abstract</h2>

        <!-- Example 1: Single question annotation -->
        <div class="section-pair">
            <div class="paper-section">
                <p><mark class="q1">Highlighted text addressing Q1</mark> Rest of paragraph...</p>
            </div>
            <div class="annotation-panel">
                <div class="question-badges">
                    <span class="question-badge q1">Q1</span>
                </div>
                <div class="annotation-card q1">
                    <div class="annotation-label">题目关联</div>
                    <div class="annotation-content">Annotation content explaining how this paragraph addresses Q1</div>
                </div>
            </div>
        </div>

        <!-- Example 2: Multiple questions in one paragraph -->
        <div class="section-pair">
            <div class="paper-section">
                <p><mark class="q1">Text for Q1</mark> <mark class="q2">Text for Q2</mark> Rest of paragraph...</p>
            </div>
            <div class="annotation-panel">
                <div class="question-badges">
                    <span class="question-badge q1">Q1</span>
                    <span class="question-badge q2">Q2</span>
                </div>
                <div class="annotation-card q1">
                    <div class="annotation-label">题目关联</div>
                    <div class="annotation-content">Q1 annotation</div>
                </div>
                <div class="annotation-card q2">
                    <div class="annotation-label">题目关联</div>
                    <div class="annotation-content">Q2 annotation</div>
                </div>
            </div>
        </div>

        <!-- Example 3: WRONG - Do NOT do this! -->
        <!-- ❌ This has annotation card but NO highlight -->
        <div class="section-pair">
            <div class="paper-section">
                <p>Text with NO mark tags...</p>
            </div>
            <div class="annotation-panel">
                <div class="annotation-card q1">
                    <!-- WRONG! Paragraph has no <mark class="q1"> but card exists -->
                </div>
            </div>
        </div>
    </section>
</div>
```

**Full HTML template structure (Mode 1 - Argument Analysis):**

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>论文批注 - [作者] ([年份]) [论文标题]</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }

        :root {
            --navy-dark: #0a1628;
            --navy-light: #1a2744;
            --paper-bg: #f8f6f1;
            --highlight-yellow: rgba(255, 235, 102, 0.5);
            --highlight-red: rgba(255, 138, 128, 0.5);
            --highlight-blue: rgba(138, 180, 248, 0.5);
            --highlight-green: rgba(150, 230, 150, 0.5);
            --highlight-purple: rgba(206, 167, 250, 0.5);
        }

        body { font-family: 'IBM Plex Sans', sans-serif; background: var(--paper-bg); }

        .top-nav {
            background: linear-gradient(135deg, var(--navy-dark), var(--navy-light));
            color: white; padding: 1.5rem 2rem; position: sticky; top: 0; z-index: 1000;
        }

        .chapter-nav {
            background: #fff; border-bottom: 2px solid #e0d8c8;
            padding: 0.8rem 2rem; position: sticky; top: 130px; z-index: 999;
        }

        .chapter-nav ul { display: flex; list-style: none; gap: 2rem; }
        .chapter-nav a { color: var(--navy-dark); text-decoration: none; padding: 0.4rem 0.8rem; border-radius: 4px; }
        .chapter-nav a:hover { background: var(--navy-light); color: white; }

        .main-content { width: 98%; max-width: 2000px; margin: 1rem auto; padding: 0 1rem; }

        .paper-content { width: 100%; background: #fff; padding: 2rem; border-radius: 8px; }
        .paper-content h2 { font-family: 'Lora', serif; font-size: 1.5rem; color: var(--navy-dark); border-bottom: 2px solid #e0d8c8; }
        .paper-content h3 { font-family: 'Lora', serif; font-size: 1.2rem; color: var(--navy-light); }
        .paper-content p { font-family: 'Lora', serif; line-height: 1.8; margin-bottom: 1.2rem; text-align: justify; }

        /* GRADIENT HIGHLIGHTS - Use for Mode 1 */
        .hl-yellow { background: linear-gradient(180deg, transparent 60%, var(--highlight-yellow) 60%); }
        .hl-red { background: linear-gradient(180deg, transparent 60%, var(--highlight-red) 60%); }
        .hl-blue { background: linear-gradient(180deg, transparent 60%, var(--highlight-blue) 60%); }
        .hl-green { background: linear-gradient(180deg, transparent 60%, var(--highlight-green) 60%); }
        .hl-purple { background: linear-gradient(180deg, transparent 60%, var(--highlight-purple) 60%); }

        /* Section-pair creates the 2-column grid layout */
        .section-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem; margin-bottom: 1.5rem; align-items: start; }

        .paper-section { background: #fff; padding: 0; }
        .annotation-panel { height: fit-content; }

        .annotation-card {
            background: #fefefe; border-left: 4px solid var(--navy-light);
            padding: 1rem; border-radius: 0 6px 6px 0; margin-bottom: 0.8rem;
        }

        .annotation-card.highlight-thesis { border-left-color: #f57c00; }
        .annotation-card.highlight-evidence { border-left-color: #4a90d9; }
        .annotation-card.highlight-rebuttal { border-left-color: #4caf50; }
        .annotation-card.highlight-method { border-left-color: #9c27b0; }
        .annotation-card.highlight-function { border-left-color: #e6b800; }
        .annotation-card.highlight-concept { border-left-color: #e53935; }

        .annotation-label {
            font-size: 0.7rem; font-weight: 600; text-transform: uppercase;
            padding: 0.2rem 0.5rem; border-radius: 3px; margin-bottom: 0.5rem;
        }

        .label-function { background: #ffe082; color: #5a4a00; }
        .label-logic { background: #90caf9; color: #002a5a; }

        .annotation-card h4 { font-size: 0.9rem; color: var(--navy-dark); margin-bottom: 0.5rem; }
        .annotation-card p { font-family: 'IBM Plex Sans', sans-serif; font-size: 0.85rem; line-height: 1.6; }
        .annotation-card .note { font-style: italic; color: #666; padding-left: 0.8rem; border-left: 2px solid #ddd; }

        /* Bottom overview section */
        .structure-overview {
            grid-column: 1 / -1;
            background: linear-gradient(135deg, var(--navy-dark), var(--navy-light));
            color: white; padding: 2.5rem; border-radius: 12px; margin-top: 2rem;
        }

        .structure-overview h2 { color: white; border-bottom: 1px solid rgba(255,255,255,0.2); }

        .logic-flow { display: flex; flex-wrap: wrap; gap: 1rem; align-items: center; }
        .logic-step { background: rgba(255,255,255,0.1); padding: 0.8rem 1.2rem; border-radius: 6px; }
        .logic-arrow { font-size: 1.5rem; }

        .core-claim { background: rgba(255,235,102,0.2); border-left: 4px solid #ffe082; padding: 1rem; margin: 1.5rem 0; }
        .core-claim h3 { color: #ffe082; }

        .strength-weakness { display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem; }
        .strength { background: rgba(76, 175, 80, 0.2); border-left: 4px solid #4caf50; padding: 1rem; }
        .weakness { background: rgba(244, 67, 54, 0.2); border-left: 4px solid #f44336; padding: 1rem; }
        .strength h3 { color: #81c784; }
        .weakness h3 { color: #ef5350; }
    </style>
</head>
<body>
    <nav class="top-nav">
        <h1>[论文标题]</h1>
        <p class="course-info">[作者] ([年份]) | [期刊] | [课程信息]</p>
        <div class="legend">
            <div class="legend-item"><span class="legend-color legend-yellow"></span><span>核心论点</span></div>
            <div class="legend-item"><span class="legend-color legend-red"></span><span>关键概念</span></div>
            <div class="legend-item"><span class="legend-color legend-blue"></span><span>实证证据</span></div>
            <div class="legend-item"><span class="legend-color legend-green"></span><span>让步/反驳</span></div>
            <div class="legend-item"><span class="legend-color legend-purple"></span><span>方法论</span></div>
        </div>
    </nav>

    <div class="chapter-nav">
        <ul>
            <li><a href="#abstract">摘要</a></li>
            <li><a href="#introduction">引言</a></li>
            <li><a href="#methods">方法</a></li>
            <li><a href="#results">结果</a></li>
            <li><a href="#conclusion">结论</a></li>
        </ul>
    </div>

    <main class="main-content">
        <div class="paper-content">
            <section id="abstract">
                <h2>Abstract</h2>
                <!-- section-pair elements go here -->
            </section>
            <!-- More sections -->
        </div>
    </main>
</body>
</html>
```

---

## Worksheet Mode: Question Color Assignment

When using Worksheet Q&A mode, assign colors to questions:

| Question | Color | CSS Class |
|----------|-------|-----------|
| Q1 | Yellow | `q1-highlight`, `q1-badge` |
| Q2 | Red | `q2-highlight`, `q2-badge` |
| Q3 | Blue | `q3-highlight`, `q3-badge` |
| Q4 | Green | `q4-highlight`, `q4-badge` |
| Q5 | Purple | `q5-highlight`, `q5-badge` |
| Q6+ | Orange/Pink/Cyan | Assign dynamically |

---

## Error Handling

If PDF extraction fails:
1. Try alternative extraction method (pdfplumber → PyPDF2 → pypdf)
2. Inform user about the issue
3. Offer to process pasted text instead

If user doesn't specify mode:
1. Ask: "您想使用哪种批注模式？(1) 论证分析模式 - 分析论文的论证结构和逻辑 (2) 阅读作业模式 - 基于问题清单进行批注"
2. Provide brief explanation of each mode
3. Proceed based on user selection

---

## Output Examples

### Mode 1 Example (Air Quality Paper)
- 🟡 "We propose a novel forecasting tool..." (Core thesis)
- 🔴 "emission control strategies", "air quality attainment" (Key concepts)
- 🔵 "PM2.5 decreased by 15%", "Table 1 shows..." (Evidence)
- 🟢 "While previous models focused on long-term..." (Concession)
- 🟣 "We used the WRF-Chem model with..." (Methodology)

### Mode 2 Example (Reading Questions)
**Q1: What is the main research question?**
- Yellow highlights: Research question statements
- Annotations labeled 【Q1核心论点】

**Q2: What methods were used?**
- Red highlights: Method descriptions
- Annotations labeled 【Q2方法论】

---

## Tips for Quality Annotations

**For Argument Analysis Mode:**
1. **Thesis identification**: Look for claim statements in abstract and conclusion
2. **Concept tracking**: Pay attention to terms defined early and used throughout
3. **Evidence spotting**: Citations, statistics, figures, tables
4. **Concession hunting**: Words like "however", "although", "despite", "limitation"
5. **Methodology notes**: Study design, data sources, analytical methods

**For Worksheet Q&A Mode:**
1. **Question mapping**: Read all questions first, then scan paper for relevant sections
2. **Evidence linking**: Connect highlighted text directly to specific question requirements
3. **Depth levels**: Note whether a paragraph provides surface mention or deep analysis
4. **Cross-reference**: Identify when one paragraph addresses multiple questions
5. **Answer completeness**: Ensure bottom answer cards fully address each question component

---

## Critical Quality Rules (READ CAREFULLY)

### Rule 1: Highlight-Annotation Consistency

**CRITICAL: Every annotation card MUST have corresponding highlights in the paragraph, and colors MUST match.**

For each `section-pair`:
- If there is an annotation card with badge `Q1`, the paragraph MUST contain `<mark class="q1">` somewhere
- If there is an annotation card with badge `Q2`, the paragraph MUST contain `<mark class="q2">` somewhere
- If a paragraph has NO marks, it should NOT have an annotation card (or delete that section-pair entirely)

**What this means:**
- ✅ **Correct**: Paragraph has `<mark class="q2">` AND annotation card has `Q2` badge
- ❌ **Wrong**: Paragraph has NO marks BUT has annotation card with `Q2` badge
- ❌ **Wrong**: Paragraph has `<mark class="q3">` BUT annotation card has `Q2` badge

### Rule 2: Verification Steps After Generation

**ALWAYS run these checks before presenting the result to the user:**

```bash
# 1. Count highlights by question
grep -o 'class="q[1-4]"' annotation.html | sort | uniq -c

# 2. Count annotation cards by question
grep -o 'annotation-card q[1-4]' annotation.html | sort | uniq -c
```

**Expected outcome:**
- The counts should be balanced (slight difference is OK if one paragraph has multiple marks of same question)
- Each question type should have a similar number of highlights and cards

**If counts don't match:**
- More cards than highlights → Add missing `<mark class="qX">` tags to paragraphs
- More highlights than cards → Remove orphaned marks OR add missing annotation cards
- Color mismatch → Fix the `class="qX"` to match the annotation card badge

### Rule 3: Section-Pair Structure Validation

Every `section-pair` must follow this pattern:

```html
<div class="section-pair">
    <div class="paper-section">
        <p>Text <mark class="q1">highlighted text</mark> more text <mark class="q2">more highlight</mark></p>
    </div>
    <div class="annotation-panel">
        <div class="question-badges">
            <span class="question-badge q1">Q1</span>
            <span class="question-badge q2">Q2</span>
        </div>
        <div class="annotation-card q1">...</div>
        <div class="annotation-card q2">...</div>
    </div>
</div>
```

**Validation checklist:**
- [ ] If `question-badge q1` exists, paragraph must have `<mark class="q1">`
- [ ] If `question-badge q2` exists, paragraph must have `<mark class="q2">`
- [] If paragraph has no `<mark>` tags, remove the entire `section-pair`
- [] All `annotation-card qX` classes match their corresponding `<mark class="qX">`

### Rule 4: Common Mistakes to Avoid

1. **"Context-only paragraphs"**: Don't create annotation cards for paragraphs that only provide context but don't directly answer any question. Either add a mark or remove the annotation.

2. **Color confusion**: When deciding which question a paragraph addresses, be consistent. If it's primarily about methods (Q2), use q2 marks and q2 annotation card, not q3.

3. **Split annotations**: If a paragraph addresses multiple questions, use multiple marks and multiple annotation cards in the same section-pair, with all badges shown in the question-badges container.

---

## Quick Reference: Common Issues & Fixes

| Issue | How to Detect | How to Fix |
|-------|--------------|-----------|
| **Paragraph with annotation but no highlight** | See annotation card but paragraph has no `<mark>` tags | Add `<mark class="qX">` around relevant text in the paragraph |
| **Highlight color doesn't match annotation card** | Paragraph has `<mark class="q3">` but card says `<span class="question-badge q2">` | Change the mark class to match the card: `<mark class="q2">` |
| **Empty section-pair** | `<div class="section-pair">` with no meaningful content | Delete the entire section-pair block |
| **Multiple cards but only one badge shown** | Two annotation cards but only one badge in question-badges | Add all corresponding badges: `<span class="question-badge q1">Q1</span><span class="question-badge q2">Q2</span>` |

### Verification Commands Quick Reference

```bash
# Check if highlights and cards match
echo "=== Highlights ===" && grep -o 'class="q[1-4]"' annotation.html | sort | uniq -c
echo "=== Cards ===" && grep -o 'annotation-card q[1-4]"' annotation.html | sort | uniq -c
```

### Self-Check Before Delivering

- [ ] Ran verification commands
- [ ] Counts are balanced (within reason)
- [ ] Manually checked 3-5 random section-pairs
- [ ] All question badges match their corresponding mark classes
- [ ] No orphaned annotation cards (cards without marks)
- [ ] No orphaned marks (marks without corresponding cards)


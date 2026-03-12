# Literature Annotator

一个强大的学术文献批注工具，为 Claude Code 设计，可创建专业的双栏 HTML 文件，为 PDF 论文提供彩色编码分析。

A powerful academic literature annotation tool for Claude Code that creates professional dual-column HTML files with color-coded analysis for PDF papers.

## 功能特性 | Features

- **双批注模式 | Dual Annotation Modes**:
  - **论证分析模式 | Argument Analysis Mode**: 5色高亮系统（黄色=核心论点, 红色=关键概念, 蓝色=实证证据, 绿色=让步反驳, 紫色=方法论）
  - **阅读作业模式 | Worksheet Q&A Mode**: 基于问题的彩色编码，支持自定义问题集

- **专业输出 | Professional Output**:
  - 双栏布局：原文 + 中文批注
  - 固定章节导航栏
  - 彩色高亮与批注卡片颜色匹配
  - 精美排版（Lora衬线字体用于正文，IBM Plex Sans用于界面）

- **智能组织 | Smart Organization**:
  - 为每篇论文自动创建批注文件夹
  - 保留原始PDF、提取文本和结构化JSON
  - 输出完整分析的HTML文件

## 安装 | Installation

1. 将此技能复制到您的 Claude Code 技能目录：
```bash
git clone https://github.com/Shelterxx/literature-annotator.git ~/.claude/skills/literature-annotator
```

2. 或手动放置 `literature-annotator` 文件夹到：
   - **Windows**: `C:\Users\[用户名]\.claude\skills\`
   - **Mac/Linux**: `~/.claude/skills/`

## 使用方法 | Usage

### 基础用法 | Basic Usage

直接让Claude批注论文：

```
"请批注这篇论文: [PDF路径]"
```

Claude会提示您选择：
- **批注模式**：论证分析 或 阅读作业
- **阅读作业模式**：需要回答的问题清单

### 示例提示词 | Example Prompts

**论证分析模式 | Argument Analysis Mode:**
```
"分析这篇论文的论证结构并创建双栏批注"
```

**阅读作业模式 | Worksheet Q&A Mode:**
```
"为这篇论文创建阅读作业批注，回答以下问题：
Q1: 主要研究问题是什么？
Q2: 采用了哪些研究方法？
Q3: 关键发现有哪些？
Q4: 研究有哪些局限性？"
```

### 输出结构 | Output Structure

每次批注会创建一个新文件夹：
```
作者_年份_标题_Annotation/
├── annotation.html          # 主批注HTML输出
├── original.pdf            # 原始PDF副本
├── extracted_content.txt   # 提取的原始文本
└── extracted_content.json  # 结构化JSON（可用于重新处理）
```

## 文件结构 | File Structure

```
literature-annotator/
├── SKILL.md               # 主技能文档
├── README.md              # 本文件
├── assets/
│   ├── template.html              # 论证分析模板
│   └── template_worksheet.html    # 阅读作业模板
├── scripts/
│   └── extract_pdf.py     # PDF文本提取脚本
└── evals/
    └── evals.json        # 技能评估测试用例
```

## 颜色图例 | Color Legend

### 论证分析模式 | Argument Analysis Mode
| 颜色 Color | 含义 Meaning |
|-----------|-------------|
| 🟡 黄色 Yellow | 核心论点 Core Thesis - 主要论点和中心主张 |
| 🔴 红色 Red | 关键概念 Key Concepts - 重要术语、定义 |
| 🔵 蓝色 Blue | 实证证据 Evidence - 数据、统计、实验结果 |
| 🟢 绿色 Green | 让步/反驳 Concession/Rebuttal - 针对反驳的回应 |
| 🟣 紫色 Purple | 方法论 Methodology - 研究方法、实验设计 |

### 阅读作业模式 | Worksheet Q&A Mode
| 问题 Question | 颜色 Color |
|--------------|-----------|
| Q1 | 黄色 Yellow |
| Q2 | 红色 Red |
| Q3 | 蓝色 Blue |
| Q4 | 绿色 Green |
| Q5 | 紫色 Purple |
| Q6+ | 自定义颜色 Custom |

## 系统要求 | Requirements

- Python 3.6+ （用于PDF提取）
- PyPDF2 或 pdfplumber （通过 `pip install PyPDF2 pdfplumber` 安装）

## 贡献 | Contributing

欢迎贡献！请随时提交问题或拉取请求。

Contributions are welcome! Please feel free to submit issues or pull requests.

## 许可证 | License

本技能按原样提供，用于学术和教育目的。

This skill is provided as-is for academic and educational purposes.

## 致谢 | Acknowledgments

为需要详细阅读笔记和学术论文论证分析的研究人员、学生和学者而设计。

Designed for researchers, students, and academics who need detailed reading notes and argument analysis of scholarly papers.

---

**GitHub**: https://github.com/Shelterxx/literature-annotator

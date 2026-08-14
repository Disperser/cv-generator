# CV Generator

**A Copilot-powered toolkit that turns one job posting into a tailored, evidence-based CV, cover letter, and salary analysis - in minutes, not hours.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Managed with uv](https://img.shields.io/badge/managed%20with-uv-de5fe9)](https://github.com/astral-sh/uv)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)](pyproject.toml)
[![Built for GitHub Copilot](https://img.shields.io/badge/Built%20for-GitHub%20Copilot-8A2BE2)](https://github.com/features/copilot)

🌐 **[Landing page](https://disperser.github.io/cv-generator/)** ·  📖 [Quick Start](#-quick-start) · 🧭 [How it works](#-how-it-works)

---

## Table of Contents

- [✨ Features](#-features)
- [🚀 Quick Start](#-quick-start)
- [🧭 How it works](#-how-it-works)
- [📁 Project structure](#-project-structure)
- [🧰 Available prompts](#-available-prompts)
- [🔒 Privacy](#-privacy)
- [🛠️ Troubleshooting](#️-troubleshooting)
- [📄 License](#-license)

---

## ✨ Features

- **Conversational onboarding** - `/profile-setup` interviews you once and builds your profile; no forms, no spreadsheets.
- **Tailored per job** - `/job-analysis` scores your fit against a posting before you write a single word.
- **Evidence-based writing** - every CV bullet and cover-letter paragraph follows a strict Problem → Action → Result formula, no buzzwords, no filler.
- **Auto language detection** - German posting in, German CV out. English posting in, English CV out.
- **One-command export** - Markdown → polished PDF (CV) and DOCX (cover letter), no manual formatting.
- **Your data stays yours** - the template ships with zero personal data; everything you add lives only in your local clone until you push it.

---

## 🚀 Quick Start

**Prerequisites:** [uv](https://docs.astral.sh/uv/getting-started/installation/), Python 3.11+ (uv installs it for you if missing).

```powershell
# 1. Install dependencies and create the virtual environment
uv sync

# 2. Install the Chromium browser used to render CVs to PDF
uv run playwright install chromium
```

Then, in GitHub Copilot Chat:

```
/profile-setup
```

This walks you through your background once and creates `Profile/LinkedIn_Profile.md`. From there:

```
/job-analysis        → paste a job posting, get a fit score + gap analysis
/cv-optimization      → generate a tailored CV
/cover-letter         → generate a tailored cover letter
/salary-analysis      → generate a salary range for the role
```

---

## 🧭 How it works

```mermaid
flowchart LR
    A["/profile-setup"] --> P["Profile/LinkedIn_Profile.md"]
    P --> B["/job-analysis"]
    B --> C["/cv-optimization"]
    B --> D["/cover-letter"]
    B -.optional.-> S["/salary-analysis"]
    C --> E["cv_to_pdf.py"]
    D --> F["letter_to_docx.py"]
    E --> PDF["CV.pdf"]
    F --> DOCX["Cover Letter.docx"]
```

Each step reads from and writes to plain Markdown files, so everything stays inspectable, diffable,
and easy to hand-edit.

---

## 📁 Project structure

<details>
<summary>Click to expand the full folder tree</summary>

```
.
├── .github/
│   ├── instructions/
│   │   └── application-principles.instructions.md   # writing rules applied to every output
│   ├── prompts/
│   │   ├── profile-setup.prompt.md      # onboarding interview
│   │   ├── job-analysis.prompt.md       # fit analysis against a job posting
│   │   ├── cv-optimization.prompt.md    # tailored CV generation
│   │   ├── cover-letter.prompt.md       # tailored cover letter generation
│   │   └── salary-analysis.prompt.md    # salary range research
│   ├── scripts/
│   │   ├── cv_to_pdf.py       # Markdown CV -> PDF (Playwright/Chromium)
│   │   ├── letter_to_docx.py  # Markdown cover letter -> DOCX
│   │   └── setup.ps1          # convenience wrapper around uv sync + playwright install
│   └── templates/
│       └── cv_template.html   # HTML/CSS template used by cv_to_pdf.py
├── docs/
│   └── index.html             # GitHub Pages landing page
├── Profile/                    # your background (created by /profile-setup)
├── Projects/                   # detailed project write-ups referenced by CVs/letters
├── Job_Applications/            # one subfolder per job application (created automatically)
├── References/                  # your personal reference letters / certificates
├── pyproject.toml + uv.lock    # dependencies, managed with uv
└── LICENSE
```

</details>

---

## 🧰 Available prompts

<details>
<summary>Click to expand the full prompt reference</summary>

| Prompt | Purpose | Input | Output |
|---|---|---|---|
| `/profile-setup` | One-time conversational onboarding | Your answers | `Profile/LinkedIn_Profile.md` |
| `/job-analysis` | Fit analysis against a job posting | Job posting text | Keyword table, fit score, gap analysis |
| `/cv-optimization` | Tailored CV generation | Output of `/job-analysis` | `Job_Applications/[Company]/CV_*.md` |
| `/cover-letter` | Tailored cover letter generation | Output of `/job-analysis` | `Job_Applications/[Company]/Cover_Letter_*.md` |
| `/salary-analysis` | Salary range research | Output of `/job-analysis` (or raw posting) | Salary ranges + negotiation notes |

Export scripts (run after the corresponding prompt):

```powershell
uv run python .github/scripts/cv_to_pdf.py Job_Applications/[Company]/CV_[Company]_[Role].md
uv run python .github/scripts/letter_to_docx.py Job_Applications/[Company]/Cover_Letter_[Company]_[Role].md
```

</details>

---

## 🔒 Privacy

This repository ships with **zero personal data**. `Profile/`, `Job_Applications/`, `Projects/`, and
`References/` start empty (aside from `README.md`/template files). Everything you generate stays
in your local clone - nothing is sent anywhere except the web searches the prompts themselves make
(job-market research for `/salary-analysis`) and whatever you explicitly commit and push.

---

## 🛠️ Troubleshooting

<details>
<summary>Playwright / <code>uv run playwright install</code> fails with an EISDIR/UNC path error</summary>

This only affects setups where the project folder lives on a network drive rather than a local
disk - e.g. a mapped drive letter, a UNC path (`\\server\share\...`), or a synced SharePoint/
OneDrive document library folder. Node.js (which Playwright's installer uses internally) doesn't
resolve those paths correctly, even if a drive letter makes it look local. If you're on a normal
local clone (the common case), you won't hit this at all.

Fix: point the virtual environment at a genuinely local folder before running the install commands:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:LOCALAPPDATA\cv-generator-venv"
uv sync
uv run playwright install chromium
```

Set that environment variable in any new terminal session before running `uv run ...` commands
from that network-drive location.

</details>

<details>
<summary>PDF export looks unstyled or is missing the photo</summary>

Make sure `photo:` in your CV's YAML frontmatter points to a real file (e.g. `Profile/Photo.jpg`)
and that the path is relative to the repository root.

</details>

---

## 📄 License

[MIT](LICENSE) - do whatever you like with this, attribution appreciated.

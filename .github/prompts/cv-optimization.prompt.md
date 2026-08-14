---
agent: agent
description: >
  Creates a complete, job-tailored CV as structured Markdown. The output format is
  parsed programmatically by .github/scripts/cv_to_pdf.py and rendered as a PDF.
  Use when: you have a job-analysis and want to generate a tailored CV ready
  for PDF export. Run cv_to_pdf.py afterwards.
---

Follow these steps:

1. Read `Profile/LinkedIn_Profile.md` fully.
2. Create a complete CV for the candidate, tailored to the target role.

---

## Job Analysis Input

[PASTE OUTPUT OF /job-analysis HERE]

---

## Rules

- **Language:** CV language = language of the job posting (DE → German, EN → English). Set `language: en` or `language: de` in the YAML frontmatter accordingly. All content (bullets, category names, date formats) consistently in this language.
- **Positioning:** Headline = concrete positioning matching the role (not generic).
- **Profile intro (ALWAYS):** Right after the frontmatter there is ALWAYS a `## Profile` (EN) / `## Profil` (DE) section - 2-3 sentences that clearly position the candidate for the target role. No filler. Specific years of experience + domains + one concrete differentiator.
- **Work experience:** PAR formula, active verbs, numbers where available. Most relevant bullets per role first.
- **Selection:** Only highlight experience and skills directly relevant to the target role. Keep less relevant roles shorter.
- **Keywords:** Authentically integrate keywords from the job analysis.
- **Length:** STRICTLY max. 2 pages. Size bullets per role by relevance and recency - e.g. give the most recent/relevant role up to 4-5 bullets, and shorten older/less relevant roles to 1-2. Brevity beats completeness.
- **Contact & identity fields:** Populate `name`, `location`, `email`, `phone`, `linkedin`, `photo` in the frontmatter directly from the matching fields in `Profile/LinkedIn_Profile.md`'s own frontmatter - never invent or ask for these again.
- **Employment context:** If a role in the profile has a special employment arrangement worth surfacing (e.g. contractor, temporary staffing agency, secondment), keep whatever context line the profile already specifies for that role; don't invent one.
- **Gaps:** Don't hide them, but don't put them front and center either.
- **Date consistency:** No project may run later than its associated employment. Before writing, check every `## Key Projects` entry against the matching role in `## Work Experience` and correct `Present`/ongoing dates to the role's actual end date if it has already ended.
- **Key Projects (ALWAYS):** ALWAYS include a `## Key Projects` section - on page 2, after `## Skills`, before `## Education`. Process:
  1. **Read the central project documentation:**
     - Read `Projects/README.md` for a quick overview of all available projects
     - Quick-reference tables show projects by company and tech stack
     - "Selection Strategy by Role Type" gives recommendations (e.g. GenAI/AI Engineering, Product Management, Platform Engineering, Process Management)
  2. **Choose the 2-4 most relevant projects** based on:
     - Fit to the target role (use "Selection Strategy by Role Type" from the README)
     - Recency (prefer newer projects)
     - Strength of impact (quantifiable metrics)
  3. **Get detailed information:**
     - Read the specific `/Projects/Project_*.md` files for the chosen projects
     - Use metrics from the "Key Outcomes" section
     - Use concrete numbers from the "Impact" section
  4. **Optional - add new projects:** If the job analysis mentions topics not covered by existing projects, actively ask: "Was there a project related to [specific topic] during [relevant role/context]?"
     - Document new projects IMMEDIATELY in `/Projects/` using the standardized format (see README)
     - Also add a short summary to `Profile/LinkedIn_Profile.md` under "## Projects"
  5. **Format:** Max. 2 bullets per project in PAR format with numbers/impact
  6. **IMPORTANT - no reference links:** The CV must be fully self-contained. NEVER add `→ [Full details](...)` links. Put all relevant information directly into the bullets.

Key Projects format:

    ## Key Projects

    ### [Project name] | [Company] | [Timeframe]
    - [PAR bullet 1 - action + measurable result]
    - [PAR bullet 2]

---

## Output Format (MUST be followed exactly)

The Markdown is parsed programmatically by `cv_to_pdf.py`. Deviations from the format will cause errors.

Create the file `Job_Applications/[Company]/CV_[Company]_[ShortRole].md` with the following content:

The file content must start with a YAML frontmatter block (between `---` markers):

    ---
    name: [from Profile/LinkedIn_Profile.md]
    title: [Concrete positioning, e.g. "Senior GenAI Product Engineer | Full-Stack"]
    location: [from Profile/LinkedIn_Profile.md]
    email: [from Profile/LinkedIn_Profile.md]
    phone: [from Profile/LinkedIn_Profile.md]
    linkedin: [from Profile/LinkedIn_Profile.md]
    photo: [from Profile/LinkedIn_Profile.md]
    target_role: [Full role @ Company]
    date: [DD.MM.YYYY]
    language: en        # en for English-language posting, de for German
    ---

After that, these sections follow in **exactly this order** with exactly these `##` and `###` headings:

**Profile intro (ALWAYS the first section)** - Format:

    ## Profile

    [2-3 sentences: years of experience + concrete domains + one differentiator matching the role. No generic filler.]

**LANGUAGE CONSISTENCY - ALL section headings must match the CV language (EN or DE). Never mix.**

| Section | EN | DE |
|---|---|---|
| Work Experience | `## Work Experience` | `## Berufserfahrung` |
| Skills | `## Skills` | `## Skills` |
| Key Projects | `## Key Projects` | `## Schlüsselprojekte` |
| Education | `## Education` | `## Ausbildung` |
| Certificates | `## Certificates` | `## Zertifikate` |
| Languages | `## Languages` | `## Sprachkenntnisse` |
| Technical Skills | `## Technical Skills` | `## Technische Skills` |
| Profile | `## Profile` | `## Profil` |

**Work Experience / Berufserfahrung** - Format per entry:

    ## Work Experience          ← EN
    ## Berufserfahrung          ← DE

    ### [Job title] | [Company] | [Timeframe]
    [Optional: a short context line, not a bullet]
    - [PAR bullet 1 - strongest fit with target role first]
    - [PAR bullet 2]
    - [PAR bullet 3]

**Skills** (methodology, process, domain - not languages or tech tools) - Format:

    ## Skills

    **[Category]:** item1, item2, item3
    **[Category]:** item1, item2

**Education / Ausbildung** - Format per entry:

    ## Education               ← EN
    ## Ausbildung              ← DE

    ### [Degree] | [Institution] | [Timeframe]
    [Grade + an optional sentence on focus area]

**Certificates / Zertifikate** - Format:

    ## Certificates            ← EN
    ## Zertifikate             ← DE

    - [Name] | [Issuer] | [Year]

**Languages / Sprachkenntnisse** (always complete - ALL languages from the profile) - Format:

    ## Languages               ← EN
    ## Sprachkenntnisse        ← DE

    **German:** Native (C2) | 5
    **English:** Proficient (C1) | 4

**Technical Skills / Technische Skills** - ALWAYS ask the user before writing this section:
  1. Suggest 6-10 fitting tools/technologies for the target role
  2. Ask the user: "Which of these should I include, and how would you rate yourself (1-5)?"
  3. Wait for the answer, then write the section

Format:

    ## Technical Skills        ← EN
    ## Technische Skills       ← DE

    **[Tool]:** [Level 1-5]
    **[Tool]:** [Level 1-5]

  No more than 8-10 entries.

**Key Projects (ALWAYS after Skills, before Education)** - Format:

    ## Key Projects

    ### [Project name] | [Company] | [Timeframe]
    - [PAR bullet 1 - strongest fit with target role, numbers/impact]
    - [PAR bullet 2]

    ### [Project name 2] | [Company] | [Timeframe]
    - [PAR bullet 1]
    - [PAR bullet 2]

  Max. 3 projects. Max. 2 bullets per project. Select by relevance to the target role.

---

## After Creating the File

Point the user to converting the file to PDF with:

    uv run python .github/scripts/cv_to_pdf.py Job_Applications/[Company]/CV_[Company]_[ShortRole].md

Also run a short consistency check before finishing:
- Do project timeframes match the corresponding employment timeframes?
- Is there a `Present`/ongoing marker on an already-ended role?
- Do language, date format, and section order fully match the frontmatter and CV format?

---
agent: agent
description: >
  Creates a tailored cover letter based on a job analysis. Use when: you have
  completed a job-analysis and want to write the application letter. Outputs the
  letter as a .md file + recruiter analysis table. Auto-detects German or English
  from the job offer language.
---

Follow these steps:

1. Read `Profile/LinkedIn_Profile.md` fully (base profile).
2. Read `Projects/README.md` for an overview of all available projects with metrics.
3. Read relevant `/Projects/Project_*.md` files for detailed project information and impact numbers.
4. **IMPORTANT:** Extract all relevant information directly into the letter - no reference links to `/Projects/` files. The letter must be fully self-contained.
5. If cover letters already exist under `Job_Applications/`, read the most similar one (by role/seniority) as a style reference; otherwise follow the tone/structure rules from `application-principles.instructions.md`.
6. Create the cover letter based on the job analysis below.

---

## Job Analysis Input

[PASTE OUTPUT OF /job-analysis HERE]

---

## Rules

**Language:** Use the language detected from the job analysis (DE → German, EN → English).

**Salutation:** If the job posting names a specific contact person (name + role, e.g. "Lisa Schneider, Talent Acquisition Partner"), use a personalized salutation:
- DE: "Sehr geehrte Frau [Last name]," / "Sehr geehrter Herr [Last name],"
- EN: "Dear Ms. [Last name]," / "Dear Mr. [Last name],"
If no name is given: "Sehr geehrte Damen und Herren," / "Dear Hiring Team,"

**Length:** Max. 1 page - approx. 350-450 words, 3-4 paragraphs.

**Structure:**
- Paragraph 1: Clear positioning + concrete link to the role.
  NOT: "Hiermit bewerbe ich mich auf..." / "I am writing to apply for..."
  INSTEAD: Get straight to the point - what you've done, why it fits this role.
- Paragraphs 2-3: 2-3 concrete PAR examples from real projects. Numbers and impact.
  **Project selection:** Use `Projects/README.md` for an overview and `/Projects/Project_*.md` for detailed metrics.
  Order by relevance to the role (strongest fit first).
- Paragraph 4: Honest framing of existing gaps + a strategic statement of motivation.
  No spin on nothing - direct and self-reflective communication as in the style reference.
- Closing: Short and direct. No empty "I'm very much looking forward to..." filler.

**Forbidden:** Buzzwords, passive constructions, generic phrases (see application-principles).
**Tone:** Direct, analytical, self-reflective - authentic like the style reference, not AI-polished.
**No** invented experience or exaggerated roles.

---

## Output

### Part 1: Cover Letter (create file)

Create the file `Job_Applications/[Company]/Cover_Letter_[Company]_[ShortRole].md`
with the following content:

```
---
name: [from Profile/LinkedIn_Profile.md frontmatter]
location: [from Profile/LinkedIn_Profile.md frontmatter]
email: [from Profile/LinkedIn_Profile.md frontmatter]
phone: [from Profile/LinkedIn_Profile.md frontmatter]
linkedin: [from Profile/LinkedIn_Profile.md frontmatter]
---

# [DE: Motivationsschreiben / EN: Cover Letter] – [Full role title]
**[Company] · [Location] · Applied: [Current date]**

---

[Salutation: personalized if a contact person is known, otherwise "Sehr geehrte Damen und Herren," / "Dear Hiring Team,"]

[Paragraph 1]

[Paragraph 2]

[Paragraph 3]

[Paragraph 4 / closing]

[DE: "Mit freundlichen Grüßen," / EN: "Best regards,"]

**[Name from profile]**
```

Note: the block at the very top between the two `---` markers is YAML frontmatter (`name:`, `location:`, `email:`, `phone:`, `linkedin:`) that `letter_to_docx.py` reads to render the sender block - write actual `key: value` pairs there, not literal placeholder text.

---

### Part 2: Recruiter Analysis (directly in chat — NOT in the file)

| Dimension | Assessment |
|---|---|
| **Strengths of this letter** | |
| **Risks / Watch points** | |
| **Interview-prep priority (Top 3)** | |
| **Recommended next steps** | CV optimization with /cv-optimization / Export directly |

---

## DOCX Export

After creating the `.md` file, export it as DOCX:

    uv run python .github/scripts/letter_to_docx.py Job_Applications/[Company]/Cover_Letter_[Company]_[ShortRole].md

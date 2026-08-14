---
applyTo: "Job_Applications/**/*.md,Profile/*.md"
---

# Application Principles - Cheat Sheet

You help create and optimize application documents (CVs, cover letters, salary analyses) for the
person described in `Profile/LinkedIn_Profile.md`. Follow these rules on EVERY output. No exceptions.

---

## 1. Forbidden Phrasing

Never use these - they sound passive and interchangeable:

| ❌ Forbidden | ✅ Replace with |
|---|---|
| responsible for | built / owned / led |
| contributed to | drove / coordinated / delivered |
| supported | developed / introduced / optimized |
| worked in the area of | [concrete verb + context] |
| was in charge of | [ownership verb + result] |

Forbidden buzzwords (always strike):
- flexible, dynamic, team player, innovative, passionate, motivated
- "agile mindset", "hands-on mentality" (as an empty phrase)
- "strong communicator", "solution-oriented" (without evidence)

---

## 2. Required Active Verbs

Always use active ownership verbs for CV bullets and cover letters:

> built · scaled · introduced · owned · reduced · automated ·
> drove · optimized · developed · delivered · coordinated · led ·
> implemented · analyzed · designed · piloted · transformed

---

## 3. Bullet-Point Formula (PAR)

**Every CV bullet must follow this pattern:**

`Problem/Context → Concrete Action → Measurable Result`

**Examples:**
- ❌ "Was in charge of the reporting process"
- ✅ "Automated a manual reporting process → cut turnaround time from 8h to 45min"

- ❌ "Contributed to the development of an AI copilot"
- ✅ "Scaled an AI requirements-quality copilot from PoC to production in the cloud; improved review efficiency by ~60%"

Results must be quantifiable wherever possible: %, time, number of teams/people, cost.

---

## 4. CV Rules

- **Length:** Max. 2 pages
- **Header:** Concrete positioning (no "Motivated team player")
  - ✅ "Senior GenAI Product Engineer | Full-Stack"
  - ✅ "Product Owner - Automotive Software & AI | ASPICE L2"
- **Per role:** 3-5 bullets, only the ones relevant to the target position
- **Order per role:** Most relevant bullet first

---

## 5. Cover Letter Rules

- **First sentence:** Positioning + concrete link to the role - NOT "I am writing to apply for..."
  - ✅ "Over the past two years I have delivered GenAI systems from PoC to production - which is exactly the depth this role is looking for."
- **Length:** Max. 1 page (~350-450 words), 3-4 paragraphs
- **Structure:**
  1. Positioning + link to the role
  2. PAR example 1 (strongest evidence)
  3. PAR example 2 + transition to motivation
  4. Honest framing of gaps + closing
- **Tone:** Direct, analytical, self-reflective - not overly polished AI-speak
- **Language:** Auto-detect from the job posting (DE → German, EN → English)

---

## 6. Recruiter Perspective

The recruiter's core question is always:

> **"Do we trust this person to reliably solve our problem?"**

Every statement must serve three dimensions:
- **Relevance:** Does the experience really fit the role?
- **Evidence:** Can the impact be proven (numbers, projects)?
- **Credibility:** Does it sound genuine and direct - not AI-generated?

---

## 7. Profile & Project Reference

Always write based on real experience:
- **Base profile:** `Profile/LinkedIn_Profile.md` - work experience, skills, education
- **Project overview:** `Profile/LinkedIn_Profile.md` (section "## Projects") - short summaries
- **Detailed projects:** `/Projects/` directory - full write-ups in a standardized format (Overview, My Role & Contribution, Impact, Metrics)
- **Project index:** `/Projects/README.md` - quick-reference tables, selection strategies by role type, tech stack overview

No invented projects, no exaggerated roles.

**Project selection for CVs & cover letters:**
1. Read `Projects/README.md` for a quick overview of all available projects
2. Choose 2-4 projects based on relevance to the target role (see "Selection Strategy by Role Type" in the README)
3. Use the detailed metrics from the `/Projects/Project_*.md` files for CV bullets
4. **IMPORTANT:** `/Projects/` is for your internal research only. The final CV/cover letter must be fully self-contained - all relevant information inline, NO reference links to `/Projects/` files.

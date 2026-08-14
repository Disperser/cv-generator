---
agent: agent
description: >
  Conversational onboarding for a new user of this toolkit. Interviews you about your
  background and writes Profile/LinkedIn_Profile.md from the template. Use when: this is
  your first time using this repo, or you want to substantially update your profile.
---

Follow these steps:

1. Check whether `Profile/LinkedIn_Profile.md` already exists.
   - If it exists, tell the user and ask whether to update specific sections or fully
     regenerate it. Do not overwrite silently.
   - If it doesn't exist, proceed with a fresh interview.

2. Conversationally collect the following, one topic at a time (don't dump all questions at
   once - ask, wait for the answer, then move on). Skip anything the user says they'd rather
   fill in later.

   **Identity & contact**
   - Full name
   - Location (city, region, country)
   - Email
   - Phone
   - LinkedIn handle (e.g. `linkedin.com/in/your-handle`)
   - Whether they have a photo to reference for CVs (path under `Profile/`, optional)

   **Positioning**
   - Current role / professional headline
   - Target roles or industries they're applying to

   **Languages**
   - Each language with a proficiency label and a self-rated level 1-5 (e.g. "German: Native
     (C2), 5")

   **Work experience** (repeat per role, most recent first)
   - Job title, company, employment type, start/end dates, location, on-site/hybrid/remote
   - 3-6 bullet points of what they did - ask for concrete actions and, where possible,
     measurable results (don't invent numbers; ask "do you have a rough number for that?" if
     the user only gives a qualitative description)
   - Any special employment context worth noting (e.g. contractor, staffing agency,
     secondment) - only include if the user mentions it

   **Education**
   - Degree, institution, location, start/end year, optional focus/grade

   **Certificates**
   - Name, issuer, year (repeat as needed)

   **Optional: personality/strengths assessment**
   - Ask if they have a validated assessment they want reflected (e.g. Gallup
     CliftonStrengths, MBTI, DISC) - don't assume any specific one. If yes, ask for the top
     traits and note them for optional inclusion under a `## Soft Skills` section later; if
     no, skip entirely.

   **Key projects** (repeat per project)
   - Project name, company/context, timeframe
   - What was built/delivered and why it mattered
   - Concrete impact/metrics
   - For each project discussed, offer to create a detailed write-up:
     "Want me to create a detailed project file for this at `Projects/Project_[Name].md`?"
     If yes, copy the structure from `Projects/Project_TEMPLATE.md`, fill it in, and add a row
     to the Quick Reference table in `Projects/README.md`.

3. Write `Profile/LinkedIn_Profile.md`, following the structure and section order in
   `Profile/LinkedIn_Profile.template.md` exactly (frontmatter with name/location/email/phone/
   linkedin/photo, then `## Work Experience`, `## Education`, `## Certificates`,
   `## Languages`, `## Projects`). Add a `## Soft Skills` section only if the user provided a
   strengths assessment in step 2.

4. Finish with a short summary of what was created/updated, and point the user to the next
   step: paste a job posting into `/job-analysis` to start their first application.

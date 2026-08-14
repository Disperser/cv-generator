# Job Applications

Every job application gets its own subfolder here, created automatically by the prompts in
`.github/prompts/`. This directory ships empty in the template.

## Naming convention

```
Job_Applications/[Company]/
  CV_[Company]_[ShortRole].md            (from /cv-optimization)
  CV_[Company]_[ShortRole].pdf           (from uv run python .github/scripts/cv_to_pdf.py ...)
  Cover_Letter_[Company]_[ShortRole].md  (from /cover-letter)
  Cover_Letter_[Company]_[ShortRole].docx (from uv run python .github/scripts/letter_to_docx.py ...)
  Salary_Analysis_[Company]_[ShortRole].md (optional, from /salary-analysis)
```

## Typical workflow

1. Paste a job posting into `/job-analysis` → get a fit analysis and the target folder name.
2. Run `/cv-optimization` and `/cover-letter` with that analysis as input.
3. Export both to PDF/DOCX with the export scripts.
4. Optionally run `/salary-analysis` to prepare for compensation discussions.

Everything created here stays local unless you commit and push it yourself.

# Profile

Your personal source-of-truth data lives here. Nothing in this folder ships with the template -
it's created the first time you run `/profile-setup` (or fill it in by hand).

## Contents (created by you / `/profile-setup`)

- `LinkedIn_Profile.md` - your background: work experience, education, certificates, languages,
  and a short projects overview. Read by every prompt in `.github/prompts/`.
- `Photo.jpg` (optional) - headshot referenced by the CV frontmatter `photo:` field. Only added if
  you want a photo on your generated CVs.
- Any other personal master documents you want to keep alongside the repo (not required by any
  script).

## Getting started

Run `/profile-setup` in Copilot Chat. It will interview you and generate `LinkedIn_Profile.md`
from `LinkedIn_Profile.template.md`.

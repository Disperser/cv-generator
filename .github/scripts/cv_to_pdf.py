#!/usr/bin/env python3
"""
cv_to_pdf.py

Converts a structured CV .md file to a styled A4 PDF via Playwright Chromium.
The .md file must have YAML frontmatter and section headings as produced by
the /cv-optimierung Copilot prompt.

Usage (from workspace root, .venv active):
    .venv\\Scripts\\python.exe .github\\scripts\\cv_to_pdf.py <path-to-cv.md>

Output:
    Same directory as input, same filename with .pdf extension.
"""

import sys
import re
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader
from pypdf import PdfReader, PdfWriter


# ---------------------------------------------------------------------------
# Frontmatter + body parsing
# ---------------------------------------------------------------------------

def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Split YAML frontmatter from body. Returns (meta_dict, body_str)."""
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    try:
        meta = yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError:
        meta = {}
    return meta, parts[2].strip()


def split_sections(body: str) -> dict[str, str]:
    """Split body into {section_heading: content} by ## headings."""
    sections: dict[str, str] = {}
    current_key: str | None = None
    current_lines: list[str] = []

    for line in body.splitlines():
        if line.startswith("## "):
            if current_key is not None:
                sections[current_key] = "\n".join(current_lines).strip()
            current_key = line[3:].strip()
            current_lines = []
        else:
            current_lines.append(line)

    if current_key is not None:
        sections[current_key] = "\n".join(current_lines).strip()

    return sections


# ---------------------------------------------------------------------------
# Section parsers
# ---------------------------------------------------------------------------

def parse_experience(text: str) -> list[dict]:
    entries: list[dict] = []
    current: dict | None = None

    for line in text.splitlines():
        if line.startswith("### "):
            if current:
                entries.append(current)
            parts = [p.strip() for p in line[4:].split("|")]
            current = {
                "title":   parts[0] if len(parts) > 0 else "",
                "company": parts[1] if len(parts) > 1 else "",
                "period":  parts[2] if len(parts) > 2 else "",
                "context": "",
                "bullets": [],
            }
        elif current is not None:
            stripped = line.strip()
            if stripped.startswith("- "):
                current["bullets"].append(stripped[2:].strip())
            elif stripped and not stripped.startswith("#"):
                if not current["bullets"]:
                    current["context"] = stripped

    if current:
        entries.append(current)
    return entries


def parse_skills(text: str) -> list[dict]:
    skills: list[dict] = []
    for line in text.splitlines():
        m = re.match(r"\*\*(.+?):\*\*\s*(.*)", line.strip())
        if m:
            skills.append({"category": m.group(1), "items": m.group(2)})
    return skills


def parse_education(text: str) -> list[dict]:
    entries: list[dict] = []
    current: dict | None = None

    for line in text.splitlines():
        if line.startswith("### "):
            if current:
                entries.append(current)
            parts = [p.strip() for p in line[4:].split("|")]
            current = {
                "degree":      parts[0] if len(parts) > 0 else "",
                "institution": parts[1] if len(parts) > 1 else "",
                "period":      parts[2] if len(parts) > 2 else "",
                "detail":      "",
            }
        elif current is not None:
            stripped = line.strip()
            if stripped and not stripped.startswith("#") and not stripped.startswith("-"):
                current["detail"] = stripped

    if current:
        entries.append(current)
    return entries


def parse_certificates(text: str) -> list[dict]:
    certs: list[dict] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("- "):
            parts = [p.strip() for p in stripped[2:].split("|")]
            certs.append({
                "name":   parts[0] if len(parts) > 0 else "",
                "issuer": parts[1] if len(parts) > 1 else "",
                "year":   parts[2] if len(parts) > 2 else "",
            })
    return certs


def parse_profile(text: str) -> str:
    """Return the profile/summary section as a single paragraph string."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return " ".join(lines)


def parse_rated_items(text: str) -> list[dict]:
    """Parse rated skill/language entries.

    Supported formats (one per line):
      **Name:** Label | Level   (level 1–5)
      **Name:** Level
    """
    entries: list[dict] = []
    for line in text.splitlines():
        stripped = line.strip()
        # Format with label: **Name:** Label | 4
        m = re.match(r"\*\*(.+?):\*\*\s*(.+?)\s*\|\s*(\d)\s*$", stripped)
        if m:
            level = min(5, max(1, int(m.group(3))))
            entries.append({
                "name":  m.group(1).strip(),
                "label": m.group(2).strip(),
                "level": level,
                "pct":   level * 20,
            })
            continue
        # Format without label: **Name:** 4
        m2 = re.match(r"\*\*(.+?):\*\*\s*(\d)\s*$", stripped)
        if m2:
            level = min(5, max(1, int(m2.group(2))))
            entries.append({
                "name":  m2.group(1).strip(),
                "label": "",
                "level": level,
                "pct":   level * 20,
            })
    return entries


# ---------------------------------------------------------------------------
# Section key matching (DE + EN headers)
# ---------------------------------------------------------------------------

def find_section(sections: dict[str, str], *keywords: str) -> str:
    """Return the content of the first section whose key contains any keyword (substring)."""
    for key, value in sections.items():
        key_lower = key.lower()
        if any(kw in key_lower for kw in keywords):
            return value
    return ""


def find_section_exact(sections: dict[str, str], *keys: str) -> str:
    """Return the content of the first section whose key exactly matches any of the given keys."""
    key_set = {k.lower() for k in keys}
    for key, value in sections.items():
        if key.lower() in key_set:
            return value
    return ""


def update_pdf_metadata(pdf_path: Path, meta: dict):
    """Overwrite PDF metadata so exports do not retain Chromium defaults."""
    reader = PdfReader(str(pdf_path))
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    title = meta.get("target_role") or meta.get("title") or meta.get("name") or ""
    subject = meta.get("target_role") or "Application CV"
    metadata = {
        "/Author": meta.get("name", ""),
        "/Creator": meta.get("name", ""),
        "/Producer": meta.get("name", ""),
        "/Title": title,
        "/Subject": subject,
    }

    writer.add_metadata(metadata)
    with pdf_path.open("wb") as target_file:
        writer.write(target_file)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    if len(sys.argv) < 2:
        print("Usage: python cv_to_pdf.py <path-to-cv.md>")
        sys.exit(1)

    input_path = Path(sys.argv[1]).resolve()
    if not input_path.exists():
        print(f"Error: File not found: {input_path}")
        sys.exit(1)

    # Workspace root is two levels above .github/scripts/
    script_dir     = Path(__file__).parent.resolve()
    workspace_root = script_dir.parent.parent
    template_dir   = script_dir.parent / "templates"
    output_path    = input_path.with_suffix(".pdf")
    temp_html      = input_path.with_suffix(".tmp.html")

    # --- Parse CV ---
    text = input_path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(text)
    sections   = split_sections(body)

    experience   = parse_experience(  find_section(sections, "erfahrung", "experience", "work experience"))
    projects     = parse_experience(  find_section(sections, "key project", "projekt", "schlüssel"))
    skills       = parse_skills(      find_section_exact(sections, "skills", "kenntnisse", "fähigkeiten"))
    education    = parse_education(   find_section(sections, "ausbildung","education",  "bildung"))
    certificates = parse_certificates(find_section(sections, "zertifikat","certificate"))
    languages    = parse_rated_items( find_section(sections, "sprachkenntnis", "sprachen", "language"))
    tech_skills  = parse_rated_items( find_section(sections, "technische skill", "tech skill", "technical skill"))
    profile      = parse_profile(     find_section(sections, "profil", "profile", "summary", "about"))

    # --- Resolve photo ---
    photo_src = meta.get("photo", "")
    if photo_src:
        photo_path = (workspace_root / photo_src).resolve()
        meta["photo_uri"] = photo_path.as_uri() if photo_path.exists() else ""
    else:
        meta["photo_uri"] = ""

    # --- Render HTML ---
    env      = Environment(loader=FileSystemLoader(str(template_dir)), autoescape=False)
    template = env.get_template("cv_template.html")
    html     = template.render(
        meta=meta,
        experience=experience,
        projects=projects,
        skills=skills,
        education=education,
        certificates=certificates,
        languages=languages,
        tech_skills=tech_skills,
        profile=profile,
    )
    temp_html.write_text(html, encoding="utf-8")

    # --- Render PDF via Playwright ---
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page    = browser.new_page()
        page.goto(temp_html.as_uri(), wait_until="networkidle")
        page.pdf(
            path=str(output_path),
            format="A4",
            print_background=True,
            margin={"top": "0mm", "bottom": "0mm", "left": "0mm", "right": "0mm"},
        )
        browser.close()

    update_pdf_metadata(output_path, meta)

    temp_html.unlink(missing_ok=True)
    print(f"✓  {output_path}")


if __name__ == "__main__":
    main()

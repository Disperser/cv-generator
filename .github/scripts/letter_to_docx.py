#!/usr/bin/env python3
"""
letter_to_docx.py

Converts a Motivationsschreiben / Cover Letter .md file to a styled .docx.

Usage:
    python .github/scripts/letter_to_docx.py <path-to-letter.md>

Output:
    Same directory as input, same filename with .docx extension.
    The Recruiter Analysis section (if present) is excluded from the DOCX.
"""

import sys
import re
from pathlib import Path
from datetime import date

import yaml
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


# ---------------------------------------------------------------------------
# Parsing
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


def parse_letter(md_text: str) -> dict:
    """Parse letter markdown into structured parts."""
    # Drop Recruiter Analysis — everything after the second horizontal rule
    # that is immediately followed by a heading containing "Recruiter"
    md_text = re.split(r'\n---+\s*\n#+\s*Recruiter', md_text, flags=re.IGNORECASE)[0]

    lines = md_text.strip().splitlines()

    result = {
        "title": "",
        "company": "",
        "location": "",
        "date": "",
        "language": "de",   # "de" or "en"
        "paragraphs": [],
    }

    body_start_idx = 0

    for i, line in enumerate(lines):
        stripped = line.strip()

        # Title line: "# Cover Letter – ..." or "# Motivationsschreiben – ..."
        if stripped.startswith("# "):
            result["title"] = stripped[2:].strip()
            raw_title = result["title"].lower()
            if raw_title.startswith("cover letter"):
                result["language"] = "en"
            else:
                result["language"] = "de"

        # Meta line: "**Company · Location · Applied: Date**"
        elif stripped.startswith("**") and "·" in stripped:
            inner = stripped.strip("*").strip()
            parts = [p.strip() for p in inner.split("·")]
            result["company"]  = parts[0] if len(parts) > 0 else ""
            result["location"] = parts[1] if len(parts) > 1 else ""
            if len(parts) > 2:
                date_raw = parts[2]
                result["date"] = re.sub(r"(?i)applied\s*:", "", date_raw).strip()

        # First horizontal rule marks start of letter body
        elif re.match(r"^---+$", stripped):
            body_start_idx = i + 1
            break

    # Collect body paragraphs
    current: list[str] = []
    for line in lines[body_start_idx:]:
        stripped = line.strip()

        if re.match(r"^---+$", stripped):
            # Second separator — stop (start of recruiter analysis or end)
            if current:
                result["paragraphs"].append(_clean(current))
            break

        if stripped == "":
            if current:
                result["paragraphs"].append(_clean(current))
                current = []
        else:
            current.append(stripped)

    if current:
        result["paragraphs"].append(_clean(current))

    return result


def _clean(lines: list[str]) -> str:
    """Join lines and strip markdown bold markers."""
    text = " ".join(lines)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    return text.strip()


# ---------------------------------------------------------------------------
# DOCX generation
# ---------------------------------------------------------------------------

NAVY = RGBColor(0x1A, 0x3A, 0x5C)
BLUE = RGBColor(0x2D, 0x6A, 0x9F)
GREY = RGBColor(0x55, 0x55, 0x55)

# Relationship type for external hyperlinks in OOXML
_HYPERLINK_REL = (
    "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink"
)


def _build_closing_re(sender_name: str) -> re.Pattern:
    """Patterns to strip from the parsed body (the DOCX adds its own closing)."""
    alternatives = (
        r"best regards|mit freundlichen gr[\u00fc][ßs]en|sincerely|kind regards|"
        r"yours sincerely|hochachtungsvoll|mit besten gr[\u00fc][ßs]en"
    )
    if sender_name:
        alternatives += "|" + re.escape(sender_name)
    return re.compile(rf"^({alternatives})[,\s]*$", re.IGNORECASE)


def _set_run_font(run, size_pt: float, bold=False, color=None, italic=False):
    run.font.size  = Pt(size_pt)
    run.font.bold  = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color


def _add_hyperlink(para, text: str, url: str, size_pt: float = 9.5,
                   color: RGBColor | None = None):
    """Append a clickable hyperlink run to an existing paragraph."""
    r_id = para.part.relate_to(url, _HYPERLINK_REL, is_external=True)

    hl = OxmlElement("w:hyperlink")
    hl.set(qn("r:id"), r_id)

    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")

    # Font size (half-points)
    for tag in ("w:sz", "w:szCs"):
        el = OxmlElement(tag)
        el.set(qn("w:val"), str(int(size_pt * 2)))
        rPr.append(el)

    if color:
        clr = OxmlElement("w:color")
        clr.set(qn("w:val"), f"{color[0]:02X}{color[1]:02X}{color[2]:02X}")
        rPr.append(clr)

    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)

    run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    hl.append(run)
    para._p.append(hl)


def _add_spacer(doc, space_pt: float = 6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(space_pt)


def create_docx(letter: dict, sender: dict, output_path: Path):
    doc = Document()
    core = doc.core_properties
    role = re.sub(
        r"(?i)^(cover letter|motivationsschreiben)\s*[–\-]\s*",
        "",
        letter.get("title", ""),
    ).strip()
    core.author = sender.get("name", "")
    core.last_modified_by = sender.get("name", "")
    core.title = letter.get("title", "")
    core.subject = role
    core.comments = f"Application document for {letter.get('company', '').strip()}".strip()

    # Page margins (DIN 5008 style)
    for section in doc.sections:
        section.top_margin    = Cm(2.5)
        section.bottom_margin = Cm(2.0)
        section.left_margin   = Cm(2.5)
        section.right_margin  = Cm(2.0)

    is_en = letter["language"] == "en"

    # ---- Sender block (top right, one paragraph per line) ----
    def _sender_para(text="", bold=False):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p.paragraph_format.space_after  = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        if text:
            _set_run_font(p.add_run(text), 9.5, bold=bold, color=GREY)
        return p

    _sender_para(sender.get("name", ""), bold=True)
    if sender.get("city"):
        _sender_para(sender["city"])

    # Email (mailto hyperlink) · Phone
    if sender.get("email") or sender.get("phone"):
        email_line = _sender_para()
        if sender.get("email"):
            _add_hyperlink(email_line, sender["email"], f"mailto:{sender['email']}",
                           size_pt=9.5, color=GREY)
        if sender.get("phone"):
            prefix = "  ·  " if sender.get("email") else ""
            _set_run_font(email_line.add_run(f"{prefix}{sender['phone']}"), 9.5, color=GREY)

    # LinkedIn (https hyperlink)
    if sender.get("linkedin"):
        li_line = _sender_para()
        _add_hyperlink(li_line, sender["linkedin"], f"https://{sender['linkedin']}",
                       size_pt=9.5, color=GREY)

    _add_spacer(doc, 8)

    # ---- Date (right-aligned) ----
    date_str = letter.get("date") or date.today().strftime("%d. %B %Y")
    date_para = doc.add_paragraph()
    date_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    date_para.paragraph_format.space_after = Pt(0)
    _set_run_font(date_para.add_run(date_str), 10, color=GREY)

    _add_spacer(doc, 10)

    # ---- Recipient block ----
    company = letter.get("company") or "[Unternehmen]"
    location = letter.get("location") or ""
    recipient_para = doc.add_paragraph()
    recipient_para.paragraph_format.space_after = Pt(2)
    run = recipient_para.add_run(company)
    _set_run_font(run, 11, bold=True, color=NAVY)

    if location:
        loc_para = doc.add_paragraph()
        loc_para.paragraph_format.space_after = Pt(0)
        _set_run_font(loc_para.add_run(location), 10, color=GREY)

    _add_spacer(doc, 10)

    # ---- Subject line ----
    raw_title = letter.get("title", "")
    subject_label = "Re: Application –" if is_en else "Bewerbung als"
    subject_para = doc.add_paragraph()
    subject_para.paragraph_format.space_after = Pt(4)
    run = subject_para.add_run(f"{subject_label} {role}")
    _set_run_font(run, 12, bold=True, color=NAVY)

    _add_spacer(doc, 6)

    # ---- Body paragraphs ----
    # Strip any closing / name paragraphs the markdown already contains
    # (the DOCX generates its own closing block below)
    closing_re = _build_closing_re(sender.get("name", ""))
    paragraphs = letter["paragraphs"][:]
    while paragraphs and closing_re.match(paragraphs[-1].strip()):
        paragraphs.pop()

    for para_text in paragraphs:
        if not para_text.strip():
            continue
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(8)
        run = p.add_run(para_text)
        _set_run_font(run, 11)

    _add_spacer(doc, 10)

    # ---- Closing + Signature ----
    closing = "Best regards," if is_en else "Mit freundlichen Grüßen,"
    closing_para = doc.add_paragraph()
    closing_para.paragraph_format.space_after = Pt(20)
    _set_run_font(closing_para.add_run(closing), 11)

    sig_para = doc.add_paragraph()
    sig_para.paragraph_format.space_after = Pt(0)
    run = sig_para.add_run(sender.get("name", ""))
    _set_run_font(run, 11, bold=True, color=NAVY)

    doc.save(str(output_path))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    if len(sys.argv) < 2:
        print("Usage: python letter_to_docx.py <path-to-letter.md>")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    if not input_path.exists():
        print(f"Error: File not found: {input_path}")
        sys.exit(1)

    output_path = input_path.with_suffix(".docx")

    md_text = input_path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(md_text)
    sender = {
        "name":     meta.get("name", ""),
        "city":     meta.get("location", ""),
        "email":    meta.get("email", ""),
        "phone":    meta.get("phone", ""),
        "linkedin": meta.get("linkedin", ""),
    }
    letter = parse_letter(body)
    create_docx(letter, sender, output_path)

    print(f"✓  {output_path}")


if __name__ == "__main__":
    main()

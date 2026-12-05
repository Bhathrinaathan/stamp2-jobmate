"""Shared CV template definitions for build_cv.py (Word) and build_cv_latex.py (LaTeX).

Every template is ATS-safe: one column, no tables, text boxes, images or icons,
contact details in the body, standard section headings and real bullets. The
templates differ in section order (what the recruiter sees first), heading
wording, header alignment and accent colour, so each one suits a different
kind of student and role.
"""
import re

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

DEFAULT_HEADINGS = {
    "profile": "Profile",
    "skills": "Key Skills",
    "skill_highlights": "Key Skills & Achievements",
    "experience": "Work Experience",
    "education": "Education",
    "certifications": "Certifications",
    "languages": "Languages",
    "projects": "Projects & Activities",
    "volunteering": "Volunteering",
    "interests": "Interests",
    "references": "References",
}

TEMPLATES = {
    "classic": {
        "label": "Classic Chronological",
        "best_for": "Students with some retail, hospitality or customer-service experience (at home or in Ireland). "
                    "Experience comes straight after the skills line. The safe default for most part-time roles.",
        "docx_font": "Calibri",
        "accent": "1F3864",
        "name_align": "center",
        "order": ["profile", "skills", "experience", "education", "certifications", "languages",
                  "volunteering", "interests", "references"],
        "headings": {},
    },
    "skills-first": {
        "label": "Skills-First (Hybrid)",
        "best_for": "Students whose experience is in a different field (office, teaching, IT, engineering) or who have "
                    "little customer-facing work. Leads with 4-6 skills, each proved by a short example, before the "
                    "job history.",
        "docx_font": "Arial",
        "accent": "0F4C5C",
        "name_align": "left",
        "order": ["profile", "skill_highlights", "experience", "education", "certifications", "languages",
                  "volunteering", "references"],
        "headings": {},
    },
    "first-job": {
        "label": "Student / First Job",
        "best_for": "No paid work experience yet. Leads with education, then projects, societies and volunteering, "
                    "which show reliability, teamwork and communication.",
        "docx_font": "Calibri",
        "accent": "3B3B3B",
        "name_align": "center",
        "order": ["profile", "education", "projects", "volunteering", "skills", "experience", "certifications",
                  "languages", "interests", "references"],
        "headings": {"experience": "Work Experience"},
    },
    "hospitality": {
        "label": "Hospitality & Food Service",
        "best_for": "Barista, café, restaurant, deli, bar, hotel and kitchen roles. Food-safety and barista training "
                    "sits near the top, where hospitality managers look first.",
        "docx_font": "Calibri",
        "accent": "7A3E00",
        "name_align": "left",
        "order": ["profile", "certifications", "experience", "skills", "education", "languages", "references"],
        "headings": {"certifications": "Certifications & Training",
                     "experience": "Hospitality & Customer Service Experience"},
    },
    "care": {
        "label": "Healthcare Assistant & Care",
        "best_for": "Healthcare assistant, home care, nursing home and support worker roles. Qualifications and "
                    "compliance (QQI Level 5, Garda vetting, Manual Handling) come first, because employers screen "
                    "on them.",
        "docx_font": "Arial",
        "accent": "1B5E20",
        "name_align": "center",
        "order": ["profile", "certifications", "experience", "skills", "education", "languages", "references"],
        "headings": {"certifications": "Qualifications & Compliance",
                     "experience": "Care & Work Experience"},
    },
}


def get_template(name):
    key = (name or "classic").strip().lower()
    if key not in TEMPLATES:
        raise SystemExit(f"Unknown template '{name}'. Choose one of: {', '.join(TEMPLATES)}")
    return key, TEMPLATES[key]


def heading(template, section):
    return template["headings"].get(section) or DEFAULT_HEADINGS[section]


def fmt_date(value):
    if value is None or value == "":
        return ""
    s = str(value).strip()
    if s.lower() in ("present", "current", "now", "ongoing"):
        return "Present"
    m = re.fullmatch(r"(\d{4})-(\d{1,2})(?:-\d{1,2})?", s)
    if m:
        month = int(m.group(2))
        if 1 <= month <= 12:
            return f"{MONTHS[month - 1]} {m.group(1)}"
    return s


def date_range(start, end):
    a, b = fmt_date(start), fmt_date(end)
    if a and b:
        return f"{a} – {b}"
    return a or b


def entry_subline(item, place_key="location"):
    """'Jun 2023 – Dec 2024 · City, Country · context' for experience-like items."""
    bits = [date_range(item.get("start"), item.get("end")), item.get(place_key), item.get("employer_context")]
    return " · ".join(b for b in bits if b)


def has_content(cv, section):
    value = cv.get(section)
    if section == "references":
        return True
    if isinstance(value, str):
        return bool(value.strip())
    return bool(value)


def list_templates_text():
    lines = []
    for key, t in TEMPLATES.items():
        lines.append(f"{key:13} {t['label']}: {t['best_for']}")
    return "\n".join(lines)

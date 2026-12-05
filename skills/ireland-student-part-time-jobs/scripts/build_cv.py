#!/usr/bin/env python3
"""Build an ATS-safe, A4, single-column CV (.docx, optional .pdf) from CV JSON.

Five templates (see cv_templates.py or --list-templates): classic, skills-first,
first-job, hospitality, care. All of them are plain enough for applicant
tracking systems to read: one column, no tables, text boxes, images or icons,
contact details in the body (not the page header), standard headings, real
bullet points.

Usage:
  python3 build_cv.py cv.json --out Firstname-Lastname-CV-Employer.docx [--template hospitality] [--pdf]
  python3 build_cv.py --list-templates

The JSON format is described in references/cv-ats-guide.md; complete examples
for every template are in assets/templates/.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cv_templates import (date_range, entry_subline, fmt_date, get_template, has_content,  # noqa: E402
                          heading, list_templates_text)

try:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Mm, Pt, RGBColor
except ImportError:
    sys.exit("python-docx is missing. Install it with: pip install python-docx "
             "(add --break-system-packages if pip asks for it)")

DARK = RGBColor(0x22, 0x22, 0x22)
MUTED = RGBColor(0x55, 0x55, 0x55)


def rgb(hex6):
    return RGBColor(int(hex6[0:2], 16), int(hex6[2:4], 16), int(hex6[4:6], 16))


def set_bottom_border(paragraph, color):
    p_pr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    borders.append(bottom)
    p_pr.append(borders)


def set_font(style, font_name):
    style.font.name = font_name
    r_pr = style.element.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        r_fonts.set(qn(attr), font_name)


class DocxCV:
    def __init__(self, template, font_size):
        self.t = template
        self.fs = font_size
        self.accent = rgb(template["accent"])
        self.doc = Document()
        sec = self.doc.sections[0]
        sec.page_width, sec.page_height = Mm(210), Mm(297)
        sec.left_margin = sec.right_margin = Cm(1.9)
        sec.top_margin = sec.bottom_margin = Cm(1.6)
        for style_name in ("Normal", "List Bullet"):
            st = self.doc.styles[style_name]
            set_font(st, template["docx_font"])
            st.font.size = Pt(font_size)
        normal = self.doc.styles["Normal"]
        normal.font.color.rgb = DARK
        normal.paragraph_format.space_after = Pt(2)
        normal.paragraph_format.space_before = Pt(0)
        normal.paragraph_format.line_spacing = 1.05
        self.doc.styles["List Bullet"].paragraph_format.space_after = Pt(1)

    # --- building blocks ---
    def para(self, text="", bold=False, italic=False, size=None, color=None, after=None, align=None):
        p = self.doc.add_paragraph()
        if align == "center":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if text:
            r = p.add_run(text)
            r.bold, r.italic = bold, italic
            if size:
                r.font.size = Pt(size)
            if color is not None:
                r.font.color.rgb = color
        if after is not None:
            p.paragraph_format.space_after = Pt(after)
        return p

    def heading(self, text):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(9)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text.upper())
        r.bold = True
        r.font.size = Pt(self.fs + 1)
        r.font.color.rgb = self.accent
        set_bottom_border(p, self.t["accent"])

    def labelled(self, label, text, align=None):
        p = self.doc.add_paragraph()
        if align == "center":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(f"{label}: ")
        r.bold = True
        p.add_run(text)

    def bullet(self, text, bold_lead=None):
        p = self.doc.add_paragraph(style="List Bullet")
        if bold_lead:
            r = p.add_run(f"{bold_lead}: ")
            r.bold = True
        p.add_run(text.strip())

    def entry(self, title, organisation, subline):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(5)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(title)
        r.bold = True
        if organisation:
            p.add_run(f", {organisation}")
        if subline:
            s = self.doc.add_paragraph()
            s.paragraph_format.keep_with_next = True
            s.paragraph_format.space_after = Pt(2)
            sr = s.add_run(subline)
            sr.font.color.rgb = MUTED

    def save(self, path, name):
        props = self.doc.core_properties
        props.author = name
        props.title = f"{name} CV"
        props.comments = ""
        self.doc.save(path)


def render(cv, template_key, template, out_path, font_size):
    name = (cv.get("name") or "").strip()
    if not name:
        sys.exit("CV JSON needs a 'name'.")
    w = DocxCV(template, font_size)
    align = template["name_align"]

    # Header: in the body, not the page header, so every ATS reads it.
    w.para(name, bold=True, size=font_size + 9, after=0, align=align, color=w.accent)
    if cv.get("target_title"):
        w.para(cv["target_title"], size=font_size + 1, color=MUTED, after=2, align=align)
    c = cv.get("contact") or {}
    bits = [c.get("location"), c.get("phone"), c.get("email"), c.get("linkedin")]
    w.para(" | ".join(b for b in bits if b), after=3, align=align)
    if cv.get("right_to_work"):
        w.labelled("Right to work", cv["right_to_work"], align=align)
    if cv.get("availability"):
        w.labelled("Availability", cv["availability"], align=align)

    for section in template["order"]:
        if not has_content(cv, section):
            continue
        title = heading(template, section)
        if section == "profile":
            w.heading(title)
            w.para(cv["profile"].strip() if "profile" in cv else cv["summary"].strip())
        elif section == "skills":
            w.heading(title)
            w.para(" · ".join(s.strip() for s in cv["skills"] if s and s.strip()))
        elif section == "skill_highlights":
            w.heading(title)
            for item in cv["skill_highlights"]:
                w.bullet(item.get("evidence", ""), bold_lead=item.get("skill"))
        elif section in ("experience", "volunteering", "projects"):
            w.heading(title)
            for job in cv[section]:
                org = job.get("employer") or job.get("organisation") or ""
                w.entry(job.get("title", ""), org, entry_subline(job))
                for b in job.get("bullets") or []:
                    if b and b.strip():
                        w.bullet(b)
        elif section == "education":
            w.heading(title)
            for ed in cv["education"]:
                sub = " · ".join(x for x in [date_range(ed.get("start"), ed.get("end")), ed.get("location")] if x)
                w.entry(ed.get("qualification", ""), ed.get("institution", ""), sub)
                for d in ed.get("details") or []:
                    if d and d.strip():
                        w.bullet(d)
        elif section == "certifications":
            w.heading(title)
            for cert in cv["certifications"]:
                if isinstance(cert, str):
                    w.bullet(cert)
                    continue
                text = cert.get("name", "")
                if cert.get("issuer"):
                    text += f", {cert['issuer']}"
                if cert.get("date"):
                    text += f" ({fmt_date(cert['date'])})"
                w.bullet(text)
        elif section == "languages":
            w.heading(title)
            parts = []
            for lang in cv["languages"]:
                if isinstance(lang, str):
                    parts.append(lang)
                else:
                    lvl = f" ({lang['level']})" if lang.get("level") else ""
                    parts.append(f"{lang.get('language', '')}{lvl}")
            w.para(" · ".join(parts))
        elif section == "interests":
            w.heading(title)
            w.para(cv["interests"].strip())
        elif section == "references":
            w.heading(title)
            w.para((cv.get("references") or "Available on request").strip())
    w.save(out_path, name)


def convert_to_pdf(docx_path, out_dir):
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return None
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", out_dir, docx_path],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180, check=False)
    pdf = os.path.join(out_dir, os.path.splitext(os.path.basename(docx_path))[0] + ".pdf")
    return pdf if os.path.exists(pdf) else None


def pdf_pages(pdf_path):
    try:
        from pypdf import PdfReader
        return len(PdfReader(pdf_path).pages)
    except Exception:
        pass
    if shutil.which("pdfinfo"):
        out = subprocess.run(["pdfinfo", pdf_path], capture_output=True, text=True).stdout
        m = re.search(r"Pages:\s+(\d+)", out)
        if m:
            return int(m.group(1))
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cv_json", nargs="?", help="Path to the CV JSON file")
    ap.add_argument("--out", help="Output .docx path, e.g. Firstname-Lastname-CV-Employer.docx")
    ap.add_argument("--template", help="classic | skills-first | first-job | hospitality | care "
                                       "(default: the JSON's 'template' field, else classic)")
    ap.add_argument("--pdf", action="store_true", help="Also save a PDF next to the .docx")
    ap.add_argument("--font-size", type=float, default=11, help="Body font size in pt (default 11)")
    ap.add_argument("--no-page-check", action="store_true", help="Skip the page-count check")
    ap.add_argument("--list-templates", action="store_true", help="Show the templates and when to use each")
    a = ap.parse_args()

    if a.list_templates:
        print(list_templates_text())
        return
    if not a.cv_json or not a.out:
        ap.error("cv_json and --out are required")

    with open(a.cv_json, encoding="utf-8") as f:
        cv = json.load(f)
    if "summary" in cv and "profile" not in cv:
        cv["profile"] = cv["summary"]
    key, template = get_template(a.template or cv.get("template"))
    out = a.out if a.out.lower().endswith(".docx") else a.out + ".docx"
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    render(cv, key, template, out, a.font_size)
    print(f"Saved {out} (template: {key})")

    if cv.get("profile") and len(cv["profile"].split()) > 70:
        print("Note: the profile is over 70 words. Aim for 2-3 sentences.")

    pages = None
    if a.pdf:
        pdf = convert_to_pdf(os.path.abspath(out), os.path.dirname(os.path.abspath(out)))
        if pdf:
            print(f"Saved {pdf}")
            pages = pdf_pages(pdf)
        else:
            print("PDF not created: LibreOffice (soffice) is not available here. The .docx is the safer upload anyway.")
    elif not a.no_page_check:
        with tempfile.TemporaryDirectory() as tmp:
            pdf = convert_to_pdf(os.path.abspath(out), tmp)
            if pdf:
                pages = pdf_pages(pdf)
    if pages:
        print(f"Length: {pages} page(s).")
        if pages > 2:
            print("Warning: over 2 pages. Cut older or less relevant bullets; Irish CVs should be at most 2 pages.")


if __name__ == "__main__":
    main()

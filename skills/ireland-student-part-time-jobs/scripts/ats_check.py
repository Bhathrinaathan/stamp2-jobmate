#!/usr/bin/env python3
"""Check a CV against a job description the way an applicant tracking system would.

Reports:
  * structure problems that break ATS parsing (tables, text boxes, images,
    columns, contact details in the page header/footer)
  * missing sections, contact details, right-to-work and availability lines
  * personal data that Irish CVs should leave out (DOB, PPSN, photo...)
  * keyword coverage: which of the job ad's key terms appear in the CV

Usage:
  python3 ats_check.py --cv Firstname-Lastname-CV-Employer.docx --jd lidl_ad.txt [--json]

The CV can be .docx, .pdf (needs pdftotext or pypdf), .txt or .md.
Missing keywords are prompts to check, not instructions: only add a term to
the CV if it is true for the student.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile

STOPWORDS = set("""
a about above after again all also am an and any are as at be because been before being below
between both but by can could did do does doing down during each few for from further had has
have having he her here hers him his how i if in into is it its itself just me more most my no
nor not now of off on once only or other our ours out over own same she should so some such than
that the their them then there these they this those through to too under until up very was we
were what when where which while who whom why will with would you your yours yourself role job
team work working company candidate candidates ideal looking join us we're you'll you're please
apply applicant applicants position opportunity opportunities including include includes must
able within across per hour hours week weeks day days year years new great well based ireland
dublin cork galway limerick waterford county city also every role's etc e.g ie offer offering
advantage advantageous essential desirable previous requirement requirements responsibilities
responsibility providing provide maintaining maintain ensure ensuring environment part time
permanent contract pay paid temporary full including excellent good strong skill skills
experience experienced key duties duty seeking help helping store's what's benefit benefits
""".split())

# Terms common in Irish part-time ads. Phrase -> accepted variants in the CV.
CURATED = {
    "customer service": ["customer service", "customer care", "customer-facing", "customer facing", "serving customers", "served customers"],
    "cash handling": ["cash handling", "handling cash", "handled cash", "cash and card", "cash payments"],
    "till": ["till", "pos", "point of sale", "checkout", "cash register"],
    "stock replenishment": ["stock replenishment", "replenish", "restock", "restocked", "restocking", "stock filling", "filled shelves"],
    "stock rotation": ["stock rotation", "rotated stock", "rotate stock"],
    "visual merchandising": ["visual merchandising", "merchandising", "merchandised"],
    "merchandising": ["merchandising", "merchandised"],
    "food safety": ["food safety", "haccp", "food hygiene"],
    "haccp": ["haccp"],
    "allergens": ["allergen", "allergens"],
    "manual handling": ["manual handling"],
    "patient moving and handling": ["patient moving and handling", "patient handling"],
    "garda vetting": ["garda vetting", "garda vetted"],
    "qqi level 5": ["qqi level 5", "qqi 5", "level 5 healthcare"],
    "first aid": ["first aid"],
    "barista": ["barista", "espresso", "coffee machine"],
    "latte art": ["latte art"],
    "food preparation": ["food preparation", "food prep", "prepared food", "preparing food"],
    "cleaning": ["cleaning", "cleaned", "housekeeping"],
    "health and safety": ["health and safety", "health & safety"],
    "teamwork": ["teamwork", "team player", "team work", "worked in a team", "as part of a team"],
    "communication": ["communication", "communicate", "communicating"],
    "time management": ["time management", "punctual", "timekeeping", "time-keeping"],
    "upselling": ["upsell", "upselling", "upsold"],
    "complaints": ["complaint", "complaints", "resolved issues", "resolving issues"],
    "deliveries": ["deliveries", "delivery", "receiving stock", "received deliveries"],
    "picking": ["picking", "picked orders", "order picking"],
    "packing": ["packing", "packed"],
    "inventory": ["inventory", "stock count", "stocktake", "stock take"],
    "data entry": ["data entry"],
    "microsoft office": ["microsoft office", "ms office", "word", "excel", "outlook"],
    "excel": ["excel"],
    "reception": ["reception", "receptionist", "front desk"],
    "bookings": ["booking", "bookings", "reservations"],
    "front of house": ["front of house", "foh", "waiting tables", "table service", "server", "waiter", "waitress"],
    "kitchen porter": ["kitchen porter", "dishwashing", "kp"],
    "bar": ["bar staff", "bartender", "bar work", "bartending"],
    "responsible serving of alcohol": ["responsible serving of alcohol", "rsa"],
    "safe pass": ["safe pass"],
    "personal care": ["personal care", "care assistant", "healthcare assistant", "home care"],
    "dementia": ["dementia"],
    "childcare": ["childcare", "child care", "creche", "crèche"],
    "driving licence": ["driving licence", "driver's licence", "drivers licence"],
    "sales": ["sales", "sold", "selling"],
    "retail": ["retail", "shop", "store"],
    "hospitality": ["hospitality", "restaurant", "cafe", "café", "hotel"],
    "fast-paced": ["fast-paced", "fast paced", "busy"],
    "attention to detail": ["attention to detail", "detail-oriented", "detail oriented"],
    "reliable": ["reliable", "dependable", "punctual"],
    "weekend": ["weekend", "weekends", "saturday", "sunday"],
    "evenings": ["evening", "evenings", "after 4pm", "after 5pm", "after 6pm", "nights"],
    "early mornings": ["early morning", "early mornings", "mornings", "from 6am", "from 7am"],
    "flexible": ["flexible", "flexibility"],
}
LANGUAGES = ["english", "irish", "french", "german", "spanish", "italian", "portuguese", "polish",
             "mandarin", "chinese", "hindi", "arabic", "russian", "ukrainian", "romanian", "dutch",
             "japanese", "korean", "turkish", "urdu", "bengali", "tamil", "malay", "tagalog", "multilingual"]
for lang in LANGUAGES:
    CURATED.setdefault(lang, [lang])

SECTION_PATTERNS = {
    "experience": r"\b(work experience|experience|employment history|employment)\b",
    "education": r"\beducation\b",
    "skills": r"\b(key skills|skills)\b",
}


def norm_tokens(text):
    text = text.lower().replace("&", " and ")
    toks = re.findall(r"[a-z0-9+#']+", text)
    out = []
    for t in toks:
        t = t.strip("'")
        if len(t) > 3 and t.endswith("s") and not t.endswith("ss"):
            t = t[:-1]
        out.append(t)
    return out


def contains_phrase(cv_tokens_str, phrase):
    p = " ".join(norm_tokens(phrase))
    return bool(p) and re.search(rf"(?:^| ){re.escape(p)}(?: |$)", cv_tokens_str) is not None


# ---------- text extraction ----------

def docx_text_and_structure(path):
    from docx import Document  # noqa: WPS433
    doc = Document(path)
    body_lines = []
    body = doc.element.body
    for child in body.iterchildren():
        tag = child.tag.split("}")[-1]
        if tag == "p":
            body_lines.append("".join(t.text or "" for t in child.iter() if t.tag.endswith("}t")))
        elif tag == "tbl":
            for t in child.iter():
                if t.tag.endswith("}t") and t.text:
                    body_lines.append(t.text)
    header_footer = []
    for sec in doc.sections:
        for part in (sec.header, sec.footer, sec.first_page_header, sec.first_page_footer):
            try:
                header_footer.extend(p.text for p in part.paragraphs if p.text.strip())
            except Exception:
                pass
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf8", "ignore")
    structure = {
        "tables": len(doc.tables),
        "text_boxes": xml.count("txbxContent"),
        "images": xml.count("<w:drawing") + xml.count("<w:pict"),
        "multi_column": bool(re.search(r'<w:cols [^>]*w:num="([2-9])"', xml)),
        "header_footer_text": header_footer,
        "author": doc.core_properties.author or "",
    }
    return "\n".join(body_lines), structure


def pdf_text(path):
    if shutil.which("pdftotext"):
        r = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True)
        if r.stdout.strip():
            return r.stdout
    try:
        from pypdf import PdfReader
        return "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    except Exception:
        sys.exit("Can't read the PDF here (no pdftotext or pypdf). Check the .docx version instead.")


def load_cv(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".docx":
        return docx_text_and_structure(path)
    if ext == ".pdf":
        return pdf_text(path), {"pdf": True}
    with open(path, encoding="utf-8", errors="ignore") as f:
        return f.read(), {"plain_text": True}


# ---------- keyword extraction ----------

def jd_keywords(jd_text, limit_freq=12):
    jd_norm = " ".join(norm_tokens(jd_text))
    curated_hits = [k for k, variants in CURATED.items()
                    if any(contains_phrase(jd_norm, v) for v in [k] + variants)]
    toks = [t for t in norm_tokens(jd_text) if t not in STOPWORDS and not t.isdigit() and len(t) > 2]
    # Words that only ever appear capitalised are usually names (employer, place).
    # Skip them as single keywords; they can still count inside a two-word term.
    lower_forms = set(norm_tokens(" ".join(re.findall(r"\b[a-z][\w'-]*", jd_text))))
    counts = {}
    for t in toks:
        if t in lower_forms:
            counts[t] = counts.get(t, 0) + 1
    for a, b in zip(toks, toks[1:]):
        counts[f"{a} {b}"] = counts.get(f"{a} {b}", 0) + 1
    covered = " ".join(norm_tokens(" ".join(curated_hits)))
    freq = []
    for term, n in sorted(counts.items(), key=lambda kv: (-kv[1], -len(kv[0]))):
        if n < 2:
            break
        if contains_phrase(covered, term):
            continue
        if any(term != f and term in f for f in freq):
            continue
        freq.append(term)
        if len(freq) >= limit_freq:
            break
    return curated_hits, freq


def check(cv_path, jd_path):
    cv_text, structure = load_cv(cv_path)
    with open(jd_path, encoding="utf-8", errors="ignore") as f:
        jd_text = f.read()
    cv_norm = " ".join(norm_tokens(cv_text))
    cv_lower = cv_text.lower()

    issues, good = [], []

    # Structure
    if structure.get("tables"):
        issues.append(f"{structure['tables']} table(s): many ATS read tables out of order. Use plain paragraphs.")
    if structure.get("text_boxes"):
        issues.append("Text boxes found: ATS often skip text inside them.")
    if structure.get("images"):
        issues.append("Images/icons/photo found: remove them (and no photo on Irish CVs).")
    if structure.get("multi_column"):
        issues.append("Multi-column layout: use a single column.")
    if structure.get("header_footer_text"):
        issues.append("Text in the page header/footer: move contact details into the body.")
    if structure.get("author") and structure["author"].lower() in ("python-docx", "author", "user"):
        issues.append(f"Document author is '{structure['author']}'. Set it to the student's name.")
    if structure.get("pdf"):
        good.append("PDF has selectable text" if len(cv_text.strip()) > 200 else "")
        if len(cv_text.strip()) < 200:
            issues.append("PDF has almost no extractable text (scanned or image-based?). ATS will see a blank CV.")

    # Contact and essentials
    email = re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", cv_text)
    phone = re.search(r"(\+353|\b0)[\s-]?8\d[\s-]?\d{3}[\s-]?\d{4}|\+\d{1,3}[\s\d-]{7,}", cv_text)
    if re.search(r"x{3,}", cv_text, re.I) or re.search(r"\+353\s*8X", cv_text):
        issues.append("Template placeholders (XXXX / 8X XXX XXXX) are still in the CV: fill them in before sending.")
    (good if email else issues).append("Email found in body" if email else "No email address found in the body.")
    (good if phone else issues).append("Phone found in body" if phone else "No phone number found (use +353 8X XXX XXXX).")
    for name, pat in SECTION_PATTERNS.items():
        if re.search(pat, cv_lower):
            good.append(f"'{name}' section found")
        else:
            issues.append(f"No '{name}' section heading found.")
    if re.search(r"stamp\s*(2|1g|4)|right to work|eligible to work|eu citizen|irish citizen", cv_lower):
        good.append("Right-to-work line found")
    else:
        issues.append("No right-to-work line (e.g. 'Right to work: Stamp 2, up to 20 hrs/week in term...').")

    jd_lower = jd_text.lower()
    wants_schedule = re.search(r"weekend|evening|early morning|night|saturday|sunday|flexib", jd_lower)
    has_avail = re.search(r"availab|weekend|evening|saturday|sunday", cv_lower)
    if wants_schedule and not has_avail:
        issues.append("The ad mentions shifts (weekends/evenings), but the CV has no availability line.")

    # Personal data Irish CVs should leave out
    if re.search(r"date of birth|\bdob\b|\bage\s*:|\bborn\b", cv_lower):
        issues.append("Date of birth/age found: remove it.")
    if re.search(r"marital status|\bmarried\b", cv_lower):
        issues.append("Marital status found: remove it.")
    if re.search(r"\b\d{7}[a-w][a-z]?\b", cv_lower) or "ppsn" in cv_lower or "pps number" in cv_lower:
        issues.append("Looks like a PPS number: never put it on a CV.")
    if re.search(r"passport (no|number)|irp (no|number)|gnib", cv_lower):
        issues.append("Passport/IRP number found: remove it.")
    if re.search(r"nationality\s*:", cv_lower):
        issues.append("Nationality line found: not needed. The right-to-work line covers it.")

    # Length
    words = len(re.findall(r"\w+", cv_text))
    est_pages = round(words / 450, 1)
    if words > 950:
        issues.append(f"About {words} words (around {est_pages} pages): trim to 1-2 pages.")
    else:
        good.append(f"Length OK (~{words} words)")

    # Keywords
    curated_hits, freq_terms = jd_keywords(jd_text)
    matched, missing = [], []
    for k in curated_hits:
        variants = [k] + CURATED.get(k, [])
        (matched if any(contains_phrase(cv_norm, v) for v in variants) else missing).append(k)
    freq_matched, freq_missing = [], []
    for t in freq_terms:
        (freq_matched if contains_phrase(cv_norm, t) else freq_missing).append(t)
    total = len(curated_hits) + len(freq_terms)
    hit = len(matched) + len(freq_matched)
    score = round(100 * hit / total) if total else None

    # File name
    base = os.path.basename(cv_path)
    if not re.search(r"cv|resume", base, re.I):
        issues.append(f"File name '{base}': use Firstname-Lastname-CV-Employer.docx")

    return {
        "cv": cv_path,
        "keyword_coverage_percent": score,
        "key_terms_in_ad": curated_hits,
        "matched_key_terms": matched,
        "missing_key_terms": missing,
        "frequent_ad_terms_matched": freq_matched,
        "frequent_ad_terms_missing": freq_missing,
        "issues": [i for i in issues if i],
        "good": [g for g in good if g],
        "word_count": words,
        "note": "Only add a missing term if it is true for the student. Otherwise treat it as a gap to discuss.",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cv", required=True, help="CV file (.docx, .pdf, .txt, .md)")
    ap.add_argument("--jd", required=True, help="Job description as a text file")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    r = check(a.cv, a.jd)
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return
    score = r["keyword_coverage_percent"]
    print(f"ATS check: {os.path.basename(a.cv)}")
    print(f"Keyword coverage: {score}%" if score is not None else "Keyword coverage: n/a (no key terms found in the ad)")
    if r["matched_key_terms"] or r["frequent_ad_terms_matched"]:
        print("  Matched: " + ", ".join(r["matched_key_terms"] + r["frequent_ad_terms_matched"]))
    if r["missing_key_terms"]:
        print("  Missing key terms: " + ", ".join(r["missing_key_terms"]))
    if r["frequent_ad_terms_missing"]:
        print("  Repeated in the ad but not in the CV: " + ", ".join(r["frequent_ad_terms_missing"]))
    print("Issues:" if r["issues"] else "Issues: none")
    for i in r["issues"]:
        print(f"  - {i}")
    print("OK: " + "; ".join(r["good"]))
    print(r["note"])


if __name__ == "__main__":
    main()

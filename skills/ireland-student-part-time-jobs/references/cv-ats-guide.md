# Irish-standard, ATS-safe CVs for part-time roles

An ATS (applicant tracking system) is the software that reads and filters CVs before a person sees them. Indeed Apply, Workday, SuccessFactors, Workable, Rezoomo and Recruitee are all common in Ireland. A CV that the ATS reads cleanly and that uses the ad's own words gets seen. A two-column CV with icons often arrives as scrambled text. The layouts in `cv-templates.md` are built to be ATS-safe, so the work here is **choosing the template and writing the content**.

## Contents
1. The Irish CV standard (what careers services say)
2. The five templates and how to choose
3. ATS rules and the ATS self-check
4. Tailoring method, step by step
5. Writing strong bullets, including from overseas or little experience
6. CV JSON format
7. Outputs: Word, PDF and LaTeX
8. Cover note
9. Before/after example

---

## 1. The Irish CV standard

This summarises guidance from Irish university careers services (TCD, DCU, UCC, UL, SETU, gradireland), checked December 2026:
- It's called a **CV**, on **A4**. Ireland and the UK follow the same conventions. TCD says a standard CV should not exceed two A4 pages, and DCU and the Irish Times careers coverage say two pages is the norm. Many online templates are US one-page resumes, which isn't the Irish format. **For part-time roles, one page is ideal and two is the maximum.**
- **Personal details are minimal:** name, mobile with +353, professional email, town or area, and LinkedIn optionally. No heading saying "Curriculum Vitae" or "Personal Details". The name is bold and larger than the rest (DCU suggests 16–22pt).
- **Leave out:** photo, date of birth or age, marital status, gender, nationality, religion, PPS number, passport or IRP numbers, full street address. TCD and DCU both advise against photos and personal data; photos are not the convention in Ireland or the UK.
- **Personal profile:** a short paragraph under the contact details, tailored to the job. Not mandatory, but increasingly expected. Write it in specifics; generic lines like "dynamic team player" are weak.
- **Reverse chronological order** within sections. Start sentences with action verbs, not "I".
- **References:** "References available on request" is the market norm (UL). Ask permission before naming anyone. Care roles often want two named referees.
- **International students:** add a one-line **right-to-work and availability** statement, so employers don't have to guess whether you can work their hours. Explain overseas employers in a few words and give the Irish equivalent of overseas qualifications where you know it (DCU).
- **Spelling and dates:** Irish/UK English (organised, centre). Dates like `Jun 2025 – Present`.

## 2. The five templates and how to choose

All five are single-column and ATS-safe, with the same header (name, target title, contact line, right to work, availability). They differ in **section order** (what the recruiter reads first), heading wording and accent colour. Examples with `XXXX` placeholders are in `assets/templates/«name».json`. The exact layout of each template (colours, fonts, heading names, Word and LaTeX specifications) is in `cv-templates.md`.

| Template | Section order after the header | Choose it when |
|---|---|---|
| `classic`: Classic Chronological | Profile → Key Skills → Work Experience → Education → Certifications → Languages → Volunteering → Interests → References | The student has retail, hospitality or customer-facing experience (at home or in Ireland). **The default.** |
| `skills-first`: Skills-First (Hybrid) | Profile → Key Skills & Achievements (skill: proof) → Work Experience → Education → … | Experience is in another field (office, IT, teaching, engineering), so lead with transferable skills, each backed by evidence. |
| `first-job`: Student / First Job | Profile → Education → Projects & Activities → Volunteering → Key Skills → (Work Experience) → … | No paid experience. Societies, volunteering and projects carry the CV. |
| `hospitality`: Hospitality & Food Service | Profile → Certifications & Training → Hospitality & Customer Service Experience → Key Skills → … | Barista, café, restaurant, bar, hotel, deli and kitchen roles. HACCP and barista training go near the top. |
| `care`: Healthcare Assistant & Care | Profile → Qualifications & Compliance → Care & Work Experience → Key Skills → … | HCA, home care, nursing home and support worker roles. QQI Level 5, Garda vetting and Manual Handling are screened first. |

If two fit, pick by the ad: the template that puts the ad's must-haves highest wins. Tell the student which template you used and why, in one line, and offer another if they prefer.

## 3. ATS rules and the ATS self-check

The layout in `cv-templates.md` takes care of structure:
- a single column with no tables, text boxes, columns, images, icons or skill bars
- contact details in the body, not the page header or footer
- standard section headings, real bullets, standard fonts (Calibri/Arial in Word, Helvetica-style in LaTeX)
- PDF text that stays selectable. LaTeX output loads `glyphtounicode` and turns off hyphenation, so words aren't split.
- document author set to the student's name

You handle the content:
- **Use the ad's exact words** for skills the student genuinely has ("cash handling", not "managed money"). Give both an acronym and its meaning: "HACCP (food safety)".
- **Put the most relevant material first**: reorder skills and choose bullets for this ad.
- **Set `target_title` to the employer's own job title** ("Customer Assistant", not "Retail Sales Assistant"). Many ATS match on it.
- **File format for applications:** .docx is the safest. Send a PDF if the ad asks for one or the student prefers it.
- **File name:** `Firstname-Lastname-CV-Employer.docx`.
- Never send a CV that still has `XXXX` placeholders.

### ATS self-check (run it on every finished CV before delivering)

Read the CV's text the way an ATS would, for example by extracting the text from the .docx or PDF, and check:
1. **Structure:** no tables, text boxes, columns or images. Nothing in the page header or footer. The text comes out in reading order.
2. **Contact:** the name, an email and a phone number are in the body text.
3. **Placeholders:** no `XXXX` (including `8X XXX XXXX` and `XXXX (email address)`) remains.
4. **Personal data:** no date of birth or age, marital status, nationality line, PPS, passport or IRP number, or photo.
5. **Essentials:** a right-to-work line, and an availability line if the ad mentions shifts (weekends, evenings, early mornings).
6. **Length:** 1–2 A4 pages (roughly 450 words a page).
7. **Keyword coverage:** list the ad's key terms (skills, certificates, tools, shift words and the job title) and mark each one *in the CV* or *missing*. Coverage is the number found divided by the number listed. Treat acronyms and plain terms as matching ("HACCP" and "food safety").

Report the coverage and the missing terms to the student in one or two lines. Add a missing term **only if it's true for the student**. Otherwise it's a gap to mention, with a quick way to close it.

## 4. Tailoring method

1. **Read the ad.** List its must-haves (certificates, experience, availability, language) and nice-to-haves. Repeated words show what the screener checks.
2. **Map each requirement to evidence** in the profile (a job, course, project, volunteering or certificate). Mark each one *strong*, *transferable* or *gap*.
3. **Choose the template** (§2).
4. **Profile (2–3 lines):** the role type, the strongest matching evidence and the availability.
   - Weak: "Hardworking and motivated student seeking opportunities."
   - Strong: "Customer-focused MSc student with 18 months' retail experience at a busy fashion chain, including till work and visual merchandising. Available weekday evenings and weekends for part-time sales work."
5. **Key skills (6–10)** in the ad's language where true, most important first. For `skills-first`, write 4–6 `skill_highlights`, each with one line of proof.
6. **Experience:** keep the 2–4 bullets per role most relevant to this ad. Re-order and re-word; never add duties that didn't happen.
7. **Gaps:** say what's missing and how to close it quickly: online HACCP Level 1, Manual Handling (half a day), barista basics, First Aid, starting Garda vetting, QQI Level 5 modules. A gap can go in the cover note ("currently completing HACCP Level 1").
8. **Build the files** following `cv-templates.md`, **then run the ATS self-check** in §3. A lower score with honest content beats a perfect score with invented content.

## 5. Writing strong bullets

Formula: **action verb + what + scale or tool + result**, under two lines.

| Weak | Strong |
|---|---|
| Responsible for customers | Served 80–120 customers a day at the till and on the shop floor, handling cash and card payments |
| Worked in kitchen | Prepared food to HACCP standards in a 60-cover restaurant; kept temperature and cleaning logs |
| Helped in family shop | Ran the till and restocked shelves in a family-owned grocery (6 staff), including weekend opening and close |
| Did volunteering | Coordinated 15 volunteers at a food bank, sorting and distributing 200+ parcels a month |

Verbs: served, handled, prepared, restocked, organised, trained, resolved, opened/closed, balanced, merchandised, supported, coordinated, cleaned, recorded, assisted.

**Overseas experience:** keep the real employer name and add context in `employer_context` ("leading electronics retailer, 40 stores"). Show scale in plain terms, not foreign-currency amounts. Give the city and country.

**Little or no paid experience:** use the `first-job` template and lead with transferable evidence: family business work, volunteering, society roles (a treasurer handles cash; an event organiser works under pressure), group projects, sports teams and languages.

## 6. CV JSON format (the content you write before building the files)

```json
{
  "template": "classic",
  "name": "XXXX XXXX",
  "target_title": "Customer Assistant",
  "contact": {"location": "XXXX, Dublin X", "phone": "+353 8X XXX XXXX", "email": "XXXX (email address)", "linkedin": null},
  "right_to_work": "Stamp 2. Up to 20 hrs/week in term; up to 40 hrs/week 1 Jun–30 Sep and 15 Dec–15 Jan",
  "availability": "Weekday evenings (Mon, Wed, Fri from 4pm) and weekends",
  "profile": "2–3 sentences, tailored to this job",
  "skills": ["Customer service", "Cash handling", "..."],
  "skill_highlights": [{"skill": "Customer service", "evidence": "one line of proof"}],
  "experience": [{"title": "", "employer": "", "employer_context": "", "location": "", "start": "2023-06", "end": "2024-12", "bullets": [""]}],
  "projects": [{"title": "", "organisation": "", "location": "", "start": "", "end": "", "bullets": [""]}],
  "volunteering": [{"title": "", "organisation": "", "location": "", "start": "", "end": "", "bullets": [""]}],
  "education": [{"qualification": "", "institution": "", "location": "", "start": "", "end": "Expected Aug 2027", "details": [""]}],
  "certifications": [{"name": "", "issuer": "", "date": "2026-10"}, "or a plain string like 'Garda vetting: completed (Oct 2026)'"],
  "languages": [{"language": "", "level": ""}],
  "interests": "optional, one line",
  "references": "Available on request"
}
```

- Fill only the sections the chosen template uses, and skip empty sections when building.
- Dates: `YYYY-MM`, `YYYY` or `"present"`; any other text passes through unchanged (`"Expected Aug 2027"`).
- `summary` is accepted as an old name for `profile`.

## 7. Outputs: Word, PDF and LaTeX

For every tailored CV, produce all three, following the specifications and LaTeX template in `cv-templates.md`:
- **.docx**: the file most application forms and ATS accept best.
- **.pdf** (from the Word file): for forms that ask for a PDF, and for printing walk-in copies. If you also compile the LaTeX, name that PDF `...-latex.pdf` so it doesn't overwrite the Word-built one.
- **.tex (LaTeX source)**: for students who keep their CV in LaTeX or Overleaf. It uses only standard LaTeX packages and builds unchanged in Overleaf with its default settings. Deliver the .tex file **and** paste its source in a code block in the reply, so the student can copy it straight into Overleaf. Skip the paste only if the student says they don't want it.

## 8. Cover note (when the application asks for one)

120–180 words, plain text, to paste into an application box or an email:
1. Which role, and one specific reason for this employer or location.
2. Two pieces of matching evidence.
3. Availability and right to work in one sentence.
4. A friendly close.

No clichés ("I am writing to express my interest…"), and don't repeat the CV.

## 9. Before/after example

Ad: *"Part-time Retail Assistant, 16 hrs/week, weekends essential. Cash handling, stock replenishment, excellent customer service. HACCP an advantage for the deli counter."*

Before (generic): `Teamwork, Communication, MS Office, Leadership, Data analysis`

After (tailored, all true for this student):
```
Key Skills: Customer service · Cash handling and till reconciliation · Stock replenishment
and rotation · Visual merchandising · HACCP Level 1 (food safety) · Weekend availability
```
Data analysis and leadership weren't dropped because they're bad. They just don't help with *this* screener, and they stay in the profile for other applications.

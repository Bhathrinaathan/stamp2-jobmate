# CV templates and how to produce the files

This file defines the five Irish-standard CV templates and exactly how to produce each CV as **Word (.docx)**, **PDF** and **LaTeX (.tex)**. The plugin ships no executable code. You create the files yourself in the code-execution environment, following these specifications so every CV looks the same and stays ATS-safe. Use the environment's built-in Word/document skill if one is available. Otherwise create it with whatever Word-document library is installed.

## Contents
1. The five templates
2. Word (.docx) layout specification
3. PDF
4. LaTeX template
5. Final checks before delivering

---

## 1. The five templates

All five share the same header and differ only in section order, a few heading names, header alignment and accent colour. Skip any section with no content.

| Key | Name | Accent colour | Word font | Header alignment | Section order after the header |
|---|---|---|---|---|---|
| `classic` | Classic Chronological | `1F3864` (navy) | Calibri | centred | Profile, Key Skills, Work Experience, Education, Certifications, Languages, Volunteering, Interests, References |
| `skills-first` | Skills-First (Hybrid) | `0F4C5C` (teal) | Arial | left | Profile, Key Skills & Achievements, Work Experience, Education, Certifications, Languages, Volunteering, References |
| `first-job` | Student / First Job | `3B3B3B` (charcoal) | Calibri | centred | Profile, Education, Projects & Activities, Volunteering, Key Skills, Work Experience, Certifications, Languages, Interests, References |
| `hospitality` | Hospitality & Food Service | `7A3E00` (warm brown) | Calibri | left | Profile, **Certifications & Training**, **Hospitality & Customer Service Experience**, Key Skills, Education, Languages, References |
| `care` | Healthcare Assistant & Care | `1B5E20` (dark green) | Arial | centred | Profile, **Qualifications & Compliance**, **Care & Work Experience**, Key Skills, Education, Languages, References |

How each JSON section renders (field names as in `cv-ats-guide.md` §6):
- **Profile**: one paragraph.
- **Key Skills**: one paragraph with skills separated by " · ".
- **Key Skills & Achievements** (`skill_highlights`): bullets of the form **Skill:** evidence.
- **Work Experience, Projects & Activities, Volunteering**: for each item, a title line (**Title**, Organisation), a muted sub-line (*Dates · Location · Context*), then bullets.
- **Education**: a title line (**Qualification**, Institution), a sub-line (Dates · Location), then bullets for any details.
- **Certifications**: bullets of the form "Name, Issuer (Mon YYYY)", or the plain string as written.
- **Languages**: one paragraph, e.g. "English (Fluent) · Hindi (Native)".
- **Interests, References**: one paragraph each. References defaults to "Available on request".

Dates: `YYYY-MM` becomes "Jun 2023", and a range is "Jun 2023 – Dec 2024" (en dash). `"present"` becomes "Present". Any other text, such as "Expected Aug 2027", is kept as written.

## 2. Word (.docx) layout specification

Page and text:
- **Page:** A4 (210 × 297 mm). Margins 1.9 cm left and right, 1.6 cm top and bottom.
- **Body text:** the template's font, 11 pt, dark grey `222222`, line spacing about 1.05, 2 pt after each paragraph.
- **Header section and footer:** leave them **empty**. Everything goes in the document body (some ATS skip the header area).

Top of the CV (aligned as the template says):
1. The **name**, 20 pt, bold, in the accent colour.
2. The **target title**, 12 pt, muted grey `555555`.
3. The **contact line**: "Area | Phone | Email | LinkedIn" (leave out empty items).
4. "**Right to work:** …" on its own line, with only the label in bold.
5. "**Availability:** …" on its own line, with only the label in bold.

Section headings:
- Uppercase text, 12 pt, bold, in the accent colour.
- A thin bottom border in the accent colour.
- About 9 pt of space before and 3 pt after.
- Keep with the next paragraph.

Entries:
- The title line has the title in bold, then ", Organisation" in regular text. Keep it with the next paragraph.
- The sub-line is 11 pt, muted grey `555555`, with no italics needed.

Bullets and lists:
- Use the real bulleted-list style ("List Bullet"), not typed "•" characters or tables.
- Separate inline lists (skills, languages) with " · ".

Never use:
- tables
- text boxes or columns
- images, icons or a photo
- shapes or skill bars

File details:
- Set the document **author** (core properties) to the student's name and the **title** to "<Name> CV". Don't leave a tool or library name there.
- Name the file `Firstname-Lastname-CV-Employer.docx`.

A finished CV is normally one page. Two is the maximum. If it runs over, cut older or less relevant bullets rather than shrinking the font.

## 3. PDF

Make the PDF from the finished .docx (for example with LibreOffice in headless mode, if available) so the two match. Check the PDF:
- it has the expected number of pages
- its text can be extracted (copy or text extraction works)
- words come out in reading order

If no converter is available, deliver the .docx and say the student can "Save as PDF" from Word or Google Docs.

## 4. LaTeX template

For the LaTeX version, fill this template. Replace each `«…»` placeholder and repeat the blocks as needed. Set `accent` to the template's colour from §1. For left-aligned templates (`skills-first`, `hospitality`), remove the `{\centering` line and its closing `}` so the header is left-aligned. Use the section order and headings from §1.

Escape these characters in all student text: `& % $ # _ { } ~ ^ \` (write `\&`, `\%`, `\$`, `\#`, `\_`, `\{`, `\}`, `\textasciitilde{}`, `\textasciicircum{}`, `\textbackslash{}`). Write " · " separators as `\textperiodcentered{}` with spaces around it, and the " | " in the contact line as `\textbar{}`. UTF-8 characters such as é, – and € are fine.

```latex
% Template: «Template name». Compile with pdfLaTeX (Overleaf default); XeLaTeX also works.
% ATS-safe: one column, no tables, no images, selectable text, no hyphenation.
\documentclass[11pt,a4paper]{article}
\usepackage[a4paper,left=1.9cm,right=1.9cm,top=1.6cm,bottom=1.6cm]{geometry}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T1]{fontenc}
  \usepackage[utf8]{inputenc}
  \usepackage[scaled=0.95]{helvet}
  \renewcommand{\familydefault}{\sfdefault}
  \input{glyphtounicode}
  \pdfgentounicode=1
\else
  \usepackage{fontspec}
  \setmainfont{TeX Gyre Heros}
\fi
\usepackage{xcolor}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage[hidelinks]{hyperref}

\definecolor{accent}{HTML}{«ACCENT HEX, e.g. 1F3864»}
\definecolor{muted}{HTML}{555555}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\raggedright
\hyphenpenalty=10000
\exhyphenpenalty=10000
\setlength{\parskip}{1.5pt}
\titleformat{\section}{\color{accent}\bfseries\large}{}{0em}{\MakeUppercase}[{\color{accent}\titlerule}]
\titlespacing*{\section}{0pt}{8pt}{3pt}
\setlist[itemize]{leftmargin=1.3em,itemsep=1pt,topsep=2pt,parsep=0pt,label=\textbullet}
\newcommand{\cventry}[3]{%
  \par\vspace{4pt}\noindent\textbf{#1}\ifx&#2&\else, #2\fi\par
  \ifx&#3&\else{\color{muted}#3}\par\fi}
\hypersetup{pdftitle={«Name» CV}, pdfauthor={«Name»}}

\begin{document}

{\centering
{\color{accent}\LARGE\bfseries «Name»}\par
\vspace{2pt}{\large\color{muted}«Target title»}\par
\vspace{2pt}«Area» \textbar{} «Phone» \textbar{} \href{mailto:«email»}{«email»}\par
\textbf{Right to work:} «Right-to-work line»\par
\textbf{Availability:} «Availability line»\par
}

\section{Profile}
«Profile paragraph»

\section{Key Skills}
«Skill 1» \textperiodcentered{} «Skill 2» \textperiodcentered{} «Skill 3»

\section{Work Experience}
\cventry{«Job title»}{«Employer»}{«Mon YYYY» – «Mon YYYY» \textperiodcentered{} «City, Country» \textperiodcentered{} «Employer context»}
\begin{itemize}
  \item «Bullet»
  \item «Bullet»
\end{itemize}

\section{Education}
\cventry{«Qualification»}{«Institution»}{«Dates» \textperiodcentered{} «Location»}

\section{Certifications}
\begin{itemize}
  \item «Certificate, Issuer (Mon YYYY)»
\end{itemize}

\section{Languages}
«English (Fluent)» \textperiodcentered{} «Language (Level)»

\section{References}
Available on request

\end{document}
```

For a **Key Skills & Achievements** section (`skills-first`), use a list in which each item reads `\item \textbf{«Skill»:} «evidence»`. Projects, Volunteering and Interests follow the same patterns as Work Experience and Profile.

If a LaTeX engine is available, compile the file once to confirm it builds and stays on one or two pages. Name the compiled PDF `...-latex.pdf` so it doesn't overwrite the Word-built PDF.

## 5. Final checks before delivering

Run the ATS self-check in `cv-ats-guide.md` §3 on the finished CV (structure, contact details, placeholders, personal data, length and keyword coverage against the ad). Fix any problems before delivering:
- the .docx
- the PDF
- the .tex file, with its source also pasted in a code block in the reply

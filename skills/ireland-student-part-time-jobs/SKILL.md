---
name: ireland-student-part-time-jobs
description: Find part-time jobs in Ireland for international students and write Irish-standard, ATS-friendly CVs tailored to each job (five templates, delivered as Word, PDF and LaTeX). Builds a saved student profile (area, travel distance, job types, experience, visa stamp, languages, CV), searches live Irish job listings and employer careers pages by city and sector, screens them against Stamp 2 work-hour rules, ranks the matches and tracks applications. Use whenever someone mentions a part-time or student job in Ireland (Dublin, Cork, Galway, Limerick or anywhere else), Stamp 2 or IRP work rights, or wants a CV, resume or cover note for an Irish job, even if they never say "international student".
---

# Ireland part-time jobs for international students

This skill helps an international student in Ireland go from "I need a part-time job" to applications they can send today. It produces three things:

1. **A saved profile file**: the student's preferences and CV facts, kept as a file they reattach next time so they never repeat themselves. It also tracks their applications.
2. **A ranked shortlist of live jobs** they can legally take. Every job is checked against their immigration stamp's weekly hour limit and their travel limit.
3. **A tailored, ATS-safe CV** for each job they choose, in the best of five Irish-standard templates, delivered as Word, PDF and LaTeX source. It's built from their real experience and uses the job ad's keywords.

Most students hold **Stamp 2**: up to 20 hours a week during term and up to 40 hours a week from 1 June to 30 September and from 15 December to 15 January. The limit is per week, for all jobs combined, and self-employment is not allowed. Everything else in this skill builds on that rule, so get it right. Full details and other stamps are in `references/stamp-rules.md`.

## Files in this skill

| File | Read it when |
|---|---|
| `references/profile-schema.md` | Starting intake, or reading or updating a profile file |
| `references/stamp-rules.md` | Checking eligibility, or the student asks about work rights, PPSN or tax |
| `references/job-sources.md` | Before searching for jobs: search order, what each site allows, query recipes |
| `references/sources-by-location.md` | Searching a specific city or area: national boards, how to surface Indeed's location pages, college job portals, shopping-centre jobs pages and local sources for Dublin (by area), Cork, Galway, Limerick, the South-East and other towns |
| `references/employers-by-sector.md` | Searching a job type: the main part-time employers in 17 sectors, with the search phrase and hiring platform for each careers page, plus what's not allowed on Stamp 2 |
| `references/cv-ats-guide.md` | Before writing or tailoring a CV or cover note: the Irish CV standard, choosing a template, the ATS self-check, the JSON format, outputs |
| `references/red-flags-and-rights.md` | Screening jobs, or the student asks about pay or a suspicious ad |
| `references/cv-templates.md` | Building the CV files: the five templates' layouts, the Word specification, PDF conversion and the LaTeX template |
| `assets/profile_template.json` | Starting point for a new profile |
| `assets/templates/*.json` | Complete example CVs for each template (classic, skills-first, first-job, hospitality, care), with `XXXX` placeholders |

This skill ships only instructions and examples, with no executable code. When a step needs a file (the profile, the Word CV, the PDF or the LaTeX source), create it yourself in the code-execution environment, following the specifications in the references. Save every file meant for the student in the place this environment uses for files it gives to the user, then present or attach it.

## The workflow

### Step 1: Find or start the profile

Look for an attached profile file (any `*job-profile*.json`) or one already in this conversation. If there is one, copy it into the folder where you deliver files and work on the copy, not the original the student attached. Check it as described in `references/profile-schema.md` §5, then write the short summary described there. Show the student a two- or three-line summary and ask what has changed: new area, new hours, new experience, a new stamp. Then skip to Step 3.

With no profile, do the intake. Ask for their current CV first (as an attached file or pasted text). It usually answers half the questions, and you only ask about the gaps. Then ask the rest in two or three short rounds, not one long form. Use multiple-choice questions where the interface supports them (stamp, job types, travel time, availability). The full question list and the reasons for each question are in `references/profile-schema.md`. The essentials:

- **Where**: home area or Eircode routing key (for example "Rathmines" or "D06"), and other areas they'd accept
- **Travel**: maximum commute in minutes, and how they travel (walk, bike, bus, Luas, DART, car)
- **Work**: kinds of job wanted and not wanted, hours wanted per week, days and times available, earliest start
- **Background**: experience at home and in Ireland, education and current course, skills, certificates (HACCP, Manual Handling, First Aid, Garda vetting, QQI)
- **Permission**: immigration stamp, IRP expiry month, whether they have a PPSN yet, and how many hours they already work in any current job
- **Languages**: with levels. Other languages are a real advantage in tourist-facing retail and hospitality, so ask.

Never ask for or record a PPSN, a passport or IRP number, a date of birth, a full street address or a photo. None of them are needed to find jobs or write a CV, and a profile file gets shared and reattached. If the student volunteers one, leave it out of the file and say why in one line.

### Step 2: Save the profile file

Build the profile from `assets/profile_template.json`. Fill it from the intake and the CV, with experience, education and skills written out in full. The profile is the master copy every tailored CV is built from. Name it `Firstname-job-profile.json` (the student's first name). Check it (`references/profile-schema.md` §5), then deliver it with this note: *"Keep this file. Next time, attach it and say 'any new jobs?' or 'tailor my CV for this ad', and I'll pick up where we left off."*

Re-save and re-deliver the profile at the end of any session where it changed, such as new preferences or tracker updates. An out-of-date profile is the main thing that makes the next session worse.

### Step 3: Work out the student's weekly limit

Work out the cap with the method and worked examples in `references/stamp-rules.md` §1a, using the student's stamp, today's date and their existing job hours. Use a date range when the search is for a specific period, like Christmas or summer. Find:

- the weekly cap that applies now, and when it next changes
- the hours left after their current job
- for a date range, the cap week by week, flagging weeks that straddle a holiday boundary (use the lower cap for those)

Tell the student the result in one sentence, for example: *"Until 14 December you can take up to 20 hrs/week (8 left after your café job). From 15 December to 15 January, it's 40."* If the stamp isn't one the rules file covers, don't guess. Point them to their college's international office or Immigration Service Delivery (`references/stamp-rules.md`).

### Step 4: Search

Read `references/job-sources.md` first. It explains which sources work, which block page fetching, and the search patterns that find listings anyway. Then open `references/sources-by-location.md` for the student's areas and `references/employers-by-sector.md` for their job types. These give the local boards, shopping-centre jobs pages, college portals and employer careers pages to check, by name and search phrase. They contain no web addresses: find each page with a web search, and take every address you give the student from a search result or page you saw in this session. In short:

1. **Use a job-search connector first if one is connected** (Claude's connector directory has an Indeed connector, for example). If none is connected, mention once that connecting one can surface more listings, then carry on.
2. **Run web searches built from the profile**: each job type × home and accepted areas, with the boards in the reference file and with phrases Irish ads use, such as "Stamp 2", "students welcome" and "part-time". Run several distinct queries, not one broad one.
3. **Check the employer careers pages for the student's sectors** (from `references/employers-by-sector.md`) and the **local sources for their areas** (from `references/sources-by-location.md`). Fetch the pages that allow it to confirm details and that the job is still open.
4. **For walk-in-friendly work** (cafés, shops, restaurants near home), a places or maps tool can list businesses to drop a CV into. Present these separately from advertised jobs.

Record every job as a job record (fields in `references/profile-schema.md`), with the ad's address and the date you found it. A job you didn't see in a search result or page in this session doesn't exist: never fill a shortlist from memory or invent an employer, pay rate or address. If you can't confirm a posting date or that the job is still open, say so on that row.

### Step 5: Screen, then rank

**Screen out** (and keep count of) any job that:
- needs more weekly hours than the student's remaining cap for the relevant weeks
- is self-employed or contractor work (delivery-app riding, taxi or ride-share driving, commission-only "brand ambassador" work, private tutoring or childminding paid cash in hand)
- pays below the national minimum wage or hides the pay structure
- shows red flags from `references/red-flags-and-rights.md`
- is clearly outside the travel limit, or needs a language level the student doesn't have

Hours given as a range are compared with what the student has left. If even the minimum is over the cap, screen it out. If the range starts at or below the cap ("20–30 hrs" with 20 left), keep it, flagged: "only if they agree to cap you at 20 in term". A job with hours that are flexible or not stated also stays in, flagged: "confirm you can cap hours at 20". A pay range that starts below the adult minimum (e.g. "€10–€14.25") usually reflects youth rates. Keep it, but flag that a student aged 20+ must get at least the adult rate.

**Rank the rest** by how well they fit:
- the student's wanted job types and experience
- commute time
- their availability against the shifts mentioned
- pay
- how fresh the posting is
- how close the source is to the employer (career page, then major board, then aggregator, then social media)

Label each **Strong**, **Good** or **Stretch**, with a one-line reason. Labels with reasons are more honest than numeric scores built from incomplete ads.

### Step 6: Present the shortlist

Use this format, with 8 to 12 jobs at most:

```
Your weekly limit right now: 20 hrs (Stamp 2, term time), 8 hrs left after your current job.

| # | Role · employer | Area · commute | Hours · pay | Posted | Fit | Notes |
|---|---|---|---|---|---|---|
| 1 | Barista · Insomnia | Rathmines · 10 min walk | 12–16 hrs · €14.50/hr | 2 days ago | Strong | Weekend shifts match your availability. Apply via the ad |

Screened out: 7 (3 needed 30+ hrs in term time, 2 were self-employed delivery, 1 commission-only, 1 too far).
Walk-in options near you: [3–6 businesses with addresses, if found]
```

Then ask which numbers to tailor a CV for. Add the chosen jobs to the tracker with status `shortlisted` (`references/profile-schema.md` §4).

### Step 7: Tailor the CV

Read `references/cv-ats-guide.md`. For each chosen job:

1. Get the full job description: fetch the ad, or ask the student to paste it if the site blocks fetching. Save it as a text file.
2. Pull out the must-haves: skills, certificates, availability and experience. Match each one to real evidence in the profile.
3. Choose the template that fits the student and the role (`references/cv-ats-guide.md` §2):
   - `classic`: has customer-facing experience; the default
   - `skills-first`: experience in another field
   - `first-job`: no paid experience
   - `hospitality`: café, restaurant, bar or hotel roles
   - `care`: healthcare assistant or home care roles
4. Write the CV content as JSON, starting from the matching file in `assets/templates/` (for example `assets/templates/classic.json`). Write a profile aimed at this role, skills in the ad's own words wherever the student truly has them, and experience bullets chosen and reworded for this job. Include the right-to-work and availability lines, and replace every `XXXX` placeholder with the student's real details from the profile.
5. Build all three outputs, following `references/cv-templates.md` exactly:
   - `Firstname-Lastname-CV-Employer.docx`, using the Word layout specification for the chosen template
   - a PDF converted from that .docx
   - `Firstname-Lastname-CV-Employer.tex`, filled from the LaTeX template. If a LaTeX engine is available, test-compile it and save the result as `...-latex.pdf`.
6. Run the ATS self-check (`references/cv-ats-guide.md` §3) on the finished CV against the job ad. Fix structure problems and any leftover placeholders. For missing keywords, add each one only if the student really has that skill or experience. Otherwise, list it as a gap and suggest how to close it (for example, a short HACCP or Manual Handling course).
7. Deliver the files:
   - the .docx (the best file for most application forms and ATS)
   - the PDF built from the Word file
   - the .tex file, with its **LaTeX source pasted in a code block** in the reply so the student can copy it into Overleaf
   Add two or three lines on what was tailored, which template you used and why, and the ATS match result. Offer a 120–180 word cover note if the application asks for one.

**Never invent experience, employers, dates, certificates or skills.** Rephrasing real experience in the employer's language is the job. Fabrication can cost the student the job at interview, or worse. Overseas work, family-business work, volunteering, college societies and projects all count. Present them in terms an Irish employer recognises.

Update the tracker (`status: cv_ready`, plus the CV file name) and re-deliver the profile.

### Step 8: Follow up

Close with one practical next step, not a recap. For example: apply to #1 and #3 today, drop CVs at the walk-in places on Saturday morning, and attach the profile next week for a fresh search. If the student comes back saying they applied, got an interview, got an offer or heard nothing, update the tracker statuses and re-deliver the profile. If this environment can schedule recurring tasks, offer a weekly "new jobs" check.

## Principles

- **Legal first, then fit.** A great job that breaks their stamp conditions puts their permission to stay at risk, so the hour check comes before ranking. State the rule and its official source, with an address you found on that source's own site. Don't give immigration advice beyond the published rules.
- **Real listings only.** A shortlist with one invented job is worse than a shorter honest one.
- **Truthful CVs.** Tailoring means choosing and phrasing, never inventing.
- **Privacy by default.** Record an area, not an address. Never record ID numbers. Search queries and job-site connector calls contain only job types, areas and dates, never the student's name, contact details or CV text.
- **Language.** Reply in the language the student writes in. Write CVs and cover notes in English with Irish/UK spelling ("organised", "CV"), since that's what Irish employers expect.
- **Keep it moving.** Students juggle classes and rent. Ask only what changes the result, and get to a shortlist in the first session whenever possible.

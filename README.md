# Stamp2 JobMate: part-time jobs and CVs for international students in Ireland

Stamp2 JobMate is a Claude plugin for international students in Ireland who want part-time work. It finds real, current part-time jobs that fit the student's area, travel time, availability and immigration stamp, then writes an Irish-standard, ATS-friendly CV tailored to each job. CVs come as Word, PDF and LaTeX source.


## What it does

- **Saves a student profile.** Claude asks for the student's CV, home area, travel limit, job types, availability, experience, languages and immigration stamp. It saves them as a profile file the student keeps and reattaches next time. The file also tracks applications (shortlisted, applied, interview, offer).
- **Checks the work-hour rules.** For Stamp 2, that's 20 hours a week in term and 40 hours a week from 1 June to 30 September and from 15 December to 15 January, across all jobs combined. It also covers Stamp 1G, 2A and 4 and EU/EEA students. It works out the weekly cap week by week for any date range.
- **Searches for real jobs.** It uses Irish job boards, employer careers pages (about 90 employers across 17 sectors) and local sources by city and area: college job portals and shopping-centre job pages in Dublin, Cork, Galway, Limerick, the South-East and other towns.
- **Screens and ranks the results.** It removes jobs that break the hour limits, self-employed work (for example, delivery-app riding) and ads with scam red flags, then ranks the rest by fit and commute.
- **Writes tailored CVs.** There are five Irish-standard templates: Classic, Skills-First, First Job, Hospitality and Care. It includes a keyword checker that compares the CV with the job ad and never adds skills the student doesn't have.

## How to use

Start a chat with something like:

- "I'm on Stamp 2 in Dublin 8 and need a part-time job in a café or shop. Here's my CV."
- "Any new part-time jobs near Cork city for me?" (attach your saved profile file)
- "Tailor my CV for this Lidl customer assistant ad."

It works in Claude on the web, desktop and mobile, and in Claude Code. Code execution and file creation must be turned on in Claude's settings, so Claude can create the profile file and the Word, PDF and LaTeX CVs.

## What's inside

One skill, `skills/ireland-student-part-time-jobs`, contains:
- the skill's instructions: the step-by-step workflow
- `references/`: work-permission rules, job sources by city, employers by sector (with the search phrase for each careers page), the CV and ATS guide, CV template specifications (Word layout and LaTeX template), red flags and rights, and the profile format
- `assets/`: a profile template and five example CVs (JSON) with `XXXX` placeholders

The plugin contains only Markdown, JSON and an icon, with no executable code. Claude creates the documents itself in its own file workspace.

## Data and privacy

- The plugin has **no server of its own** and sends data nowhere except through the tools Claude already has.
- It uses Claude's **web search and web fetch** to read public job listings and employer careers pages. If the user has connected a job-search connector themselves (such as Indeed), it may send search terms to that service too. Searches contain only job types, areas and dates, **never** the student's name, contact details or CV.
- The student's CV and profile are processed in the Claude conversation. Generated files (the profile, CVs) are created in Claude's file workspace and given to the student. The plugin does not store them anywhere else.
- The skill never asks for or records PPS numbers, passport or IRP numbers, date of birth, full address or photos.
- The plugin bundles no scripts or programs and makes no network requests of its own.

## Important

This plugin gives general information based on published Irish rules (Immigration Service Delivery, Revenue, the Workplace Relations Commission), checked December 2026. It is not legal or immigration advice. Students should confirm their own situation with their college's international office or the official sources named in the skill. Job listings come from third-party sites; always check the employer before sharing personal details.

## Support

Report issues or suggest improvements at https://github.com/Bhathrinaathan/stamp2-jobmate/issues

## License

MIT. See `LICENSE`.

# Where to find part-time jobs in Ireland, and how to search them

Tested 5 December 2026. Sites change how they handle automated access, so if a method below stops working, fall back to the next one rather than retrying the same thing.

## Contents
1. Search order
2. What each source allows
3. Query recipes
4. Reading search results without mixing up jobs
5. Employers by sector (separate file)
6. Sources by city and area (separate file)
7. Walk-in and CV-drop lists
8. Seasonal timing
9. Freshness and verification rules

---

## 1. Search order

1. **Job-search connector, if one is connected** (for example, the Indeed connector in Claude's connector directory has `search_jobs` and `get_job_details`). Query it with the Irish location (e.g. "Rathmines, County Dublin") and the role. Structured results beat scraped snippets.
2. **Web search** using the recipes in §3. Indeed Ireland's search-result pages are indexed by search engines and show many listings with pay and hours, even though the site itself blocks page fetching.
3. **Fetch** the pages that allow it (§2) to confirm details: the employer's own careers page, or an applicant-tracking page like Workable or Recruitee.
4. **Browser**, if this environment has one, for boards that block fetching. Read-only: never apply or sign in on the student's behalf.
5. **Places/maps tool** for walk-in lists (§7).

Run several short, distinct queries (each job type × each area), rather than one long query. Typically 6–12 searches for a first session.

## 2. What each source allows

| Source | Good for | Direct fetch | Best way in |
|---|---|---|---|
| **Indeed Ireland** (ie.indeed.com) | Biggest volume: retail, hospitality, care, cleaning, warehouse | Blocked (robots) | Web search: pages like `ie.indeed.com/Part-Time-Cafe-jobs-in-Dublin,-County-Dublin` show listings in the snippet. Link the student to the page. |
| **IrishJobs.ie / Jobs.ie** (same owner) | Retail chains, admin, customer service, agencies | Failed in testing | Web search with the site name; give the student the search page link |
| **LinkedIn Jobs** | Office, admin, multilingual customer support, some retail chains | Blocked | Web search for `linkedin.com/jobs` pages. Mostly useful for Stamp 1G and office roles. |
| **gradireland.com** | Some part-time roles with clear closing dates; graduate roles for 1G holders | Usually works | Web search `gradireland part time <area>` |
| **JobAlert.ie** | Smaller Irish employers | Works | `https://www.jobalert.ie/jobs?search=<term>&jobType=Part-time&sort=date`. Thin for part-time, so check it but don't rely on it. |
| **RecruitIreland.com** (Irish Times) | Mixed. Has a part-time filter. | Works | `https://www.recruitireland.com/search/jobs?query=<term>`; county pages like `/jobs-in-ireland/county-dublin` |
| **StudentJob IE** (studentjob.ie) | Student-specific part-time and temp jobs | Usually works | https://www.studentjob.ie/part-time-job |
| **JobsIreland.ie** (government) | Free public employment service; retail, care, hospitality | Usually works | Search by county |
| **Rezoomo** (rezoomo.com) | Irish hiring platform used by Applegreen, Costa and many hospitality and retail employers | Usually works | https://www.rezoomo.com/jobs/ with the part-time filter |
| **Shopping-centre "jobs" pages** | Tenant vacancies in one centre | Usually works | Links in `sources-by-location.md` |
| **Applicant-tracking pages** (jobs.workable.com, *.recruitee.com, Greenhouse, Lever, Personio, SuccessFactors) | The employer's own live posting, usually with full details | Usually works | Follow links from search results. The best source to confirm a job is still open. |
| **Employer careers pages** | Supermarkets, fashion, coffee chains, cinemas, hotels | Usually works | Search `<employer> careers Ireland part time` |
| **Aggregators** (Jooble, SimplyHired, ZipRecruiter IE, Careerjet) | Extra coverage | Varies | Use for discovery only. Postings are often weeks old, so confirm on the employer's page. |
| **Facebook groups, Adverts.ie, WhatsApp, Gumtree** | Occasional genuine local jobs | n/a | Low trust. Include only with a red-flag check, and say where it came from. |

A connector or fetch that fails once may work on a retry. If it fails twice, move on.

## 3. Query recipes

Build queries from the profile: `job_types` × `home_area` / `areas_preferred`, plus the county. Indeed's own page titles follow the pattern "<Role> jobs in <Area>, County <County>", so queries in that shape match well.

```
part time barista jobs Rathmines County Dublin
part time retail assistant Cork city
"students welcome" part time jobs Galway
"Stamp 2" part time jobs Limerick
weekend part time jobs Dublin 15
part time healthcare assistant Galway students QQI
christmas temporary part time retail Dublin 2026
gradireland part time sales assistant Cork
<employer name> careers Ireland part time
part time jobs near <college name> campus
```

Ads in Ireland often say "ideal for students", "Stamp 2 holders welcome", "flexible hours" or "weekend availability". Those phrases make useful extra queries.

## 4. Reading search results without mixing up jobs

Indeed search-result snippets **interleave lines from several different listings**. A pay rate next to an employer name in a snippet may belong to a different job. Only connect pay, hours or requirements to an employer when they sit together in one job block, usually under "Job Post Details", or when an employer or ATS page confirms them. Otherwise write "pay not stated" or "see ad". A shortlist that attributes the wrong pay to an employer damages trust and wastes the student's time.

Other things to read carefully:
- **"No visa sponsorship"** is about employment permits. Stamp 2 students don't need a permit for part-time work, so this doesn't exclude them. Do mention it if the job is full-time only.
- **"Must be fully flexible / available full-time"** usually rules out a term-time Stamp 2 student. Screen it out, or keep it only for the holiday windows.
- **"Candidates must be legally eligible to work in Ireland"**: a Stamp 2 student is eligible within their hour cap.
- **Deliveroo, Uber Eats, Just Eat Courier, Bolt** ads appear in Indeed results. These are self-employed arrangements, so screen them out for Stamp 2/2A/1G.
- **"Specified purpose" or "fixed-term" contracts** are fine. They're employment.

## 5. Employers by sector → `employers-by-sector.md`

That file lists the main part-time employers in 17 sectors (supermarkets, fashion, sports, pharmacy, home/electronics, cafés, quick service, hotels, contract catering, cinemas/events, care, childcare, warehouse, cleaning, airports, agencies, call centres) with their careers-page links, plus what's not allowed on Stamp 2. Use it to (a) search employer career pages directly for the student's area and (b) build walk-in lists. Never present an employer as hiring unless a current posting is found.

## 6. Sources by city and area → `sources-by-location.md`

That file has the national boards (Indeed, JobsIreland, StudentJob IE, Rezoomo, IrishJobs/Jobs.ie, LinkedIn, gradireland, JobAlert, RecruitIreland), Indeed location-link patterns, and for each city or area: college job portals, shopping-centre "jobs" pages, local classifieds and radio job pages, airports and seasonal notes. Covers Dublin by area, Kildare/Maynooth, Cork, Galway, Limerick/Clare, the South-East and other towns.

## 7. Walk-in and CV-drop lists

Irish retail and hospitality still hire from CVs handed in at the counter, especially before Christmas and summer. If the student wants this:
1. Use a places/maps tool (if available) to find cafés, restaurants, shops and supermarkets within their travel range, preferring places with recent activity.
2. List 5–10 with name, address and a suggested time to call in (mid-afternoon on a weekday is usually quieter than lunch or the weekend).
3. Suggest they bring printed one-page CVs, ask for the manager, and say their availability in one sentence.
Present this list separately from advertised jobs, and never imply a walk-in place is hiring.

## 8. Seasonal timing

- **Christmas temp hiring:** September to early December. Shifts from 15 December can go to 40 hours.
- **Summer and tourism hiring:** March to May for June starts. 40 hours allowed 1 June to 30 September.
- **Start of the academic year (September/October):** campus jobs and retail backfill.
- **January:** post-Christmas lull, but turnover creates openings in late January and February.

## 9. Freshness and verification rules

- Prefer postings from the last 14 days. Over 30 days old, or "closing date passed", means drop it or mark it "may be closed".
- For each shortlisted job, record the link, where you found it and the date you found it. If the only evidence is an aggregator snippet, say so on that row.
- Never build a link by guessing a URL pattern for a specific job. Use the link from the search result or page.
- When the same job appears on several sites, keep the employer's own link and drop the duplicates.

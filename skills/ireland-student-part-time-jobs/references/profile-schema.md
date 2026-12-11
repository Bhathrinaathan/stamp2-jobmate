# Student profile: intake questions and file format

The profile file is the student's single saved record: preferences, permission details, a master copy of their CV facts, and their application tracker. Every session starts by reading it and ends by re-saving it when anything changed. The format below is also the data contract a future MCP server will use, so keep field names exactly as written.

## Contents
1. Intake questions (what to ask and why)
2. Profile file format
3. Job record format
4. Application statuses
5. Checking a profile file

---

## 1. Intake questions

Ask for the CV first, then only what the CV didn't answer. Group the questions into two or three short rounds:

**Round A: the job search basics**
| Ask | Why it matters | Stored in |
|---|---|---|
| Home area or Eircode routing key (e.g. "Rathmines" / "D06", "Cork city centre" / "T12") | Commute ranking. A full address isn't needed and shouldn't be stored. | `student.home_area`, `student.eircode_routing_key` |
| Other areas they'd work in (e.g. near college) | Many students would rather work near college than near home | `preferences.areas_preferred` |
| Max commute in minutes, and how they travel | Filters jobs. A 40-minute bus ride for a 4-hour shift is often not worth it. | `preferences.max_travel` |
| Job types wanted and not wanted | Search terms and ranking | `preferences.job_types`, `preferences.avoid` |
| Hours wanted per week, days/times available, earliest start date | Matches shifts. Must stay within the stamp cap. | `preferences.hours_wanted_per_week`, `preferences.availability`, `preferences.start` |

**Round B: permission and background**
| Ask | Why | Stored in |
|---|---|---|
| Immigration stamp (2, 2A, 1G, 4, EU/EEA/UK/Swiss/Irish citizen, other) | Sets the legal weekly cap | `permission.stamp` |
| IRP card expiry (month/year) | Stamp 2 work rights end when the permission lapses. Warn if it expires within ~2 months. | `permission.irp_expiry` |
| PPSN status: have one / applied / not yet | Needed to be paid properly. If "not yet", point to the steps in stamp-rules.md. | `permission.ppsn_status` |
| Hours already worked per week in any current job | The cap covers all jobs combined | `permission.existing_job_hours_per_week` |
| College, course, NFQ level, course end date | CV education section. Course end affects later options (1G). | `college`, `course`, `course_level` and `course_end` (all in `student`) |
| Experience not on the CV (family business, volunteering, societies) | Students undersell themselves. These often become the strongest bullets. | `experience`, `volunteering` |
| Certificates: HACCP / food safety, Manual Handling, First Aid, Garda vetting (done or in progress), QQI Level 5 Healthcare, Safe Pass, barista course | Many Irish part-time ads require one of these | `certifications` |
| Languages and levels (with IELTS/PTE score if they have one) | English level matters. Other languages are a selling point. | `languages` |

**Round C: optional**
- Minimum acceptable hourly pay (most students say minimum wage; only store it if higher)
- Things to avoid: late nights, alcohol service, heavy lifting, specific employers
- Contact details for the CV: name, email, Irish mobile, LinkedIn (optional)

If the student is in a hurry, Round A plus their stamp and CV is enough to run a first search. Fill in the rest later.

---

## 2. Profile file format

File name: `Firstname-job-profile.json`, using the student's first name. Dates are `YYYY-MM-DD`, or `YYYY-MM` where only a month is known. Unknown values are `null`, never invented.

```json
{
  "schema_version": 1,
  "created_at": "2026-12-05",
  "updated_at": "2026-12-05",
  "student": {
    "name": "XXXX XXXX",
    "email": "XXXX (email address)",
    "phone": "+353 8X XXX XXXX",
    "linkedin": null,
    "home_area": "XXXX, Dublin X",
    "eircode_routing_key": "DXX",
    "college": "XXXX University",
    "course": "MSc XXXX",
    "course_level": "NFQ Level 9",
    "course_end": "2027-08"
  },
  "permission": {
    "stamp": "2",
    "irp_expiry": "2027-09",
    "ppsn_status": "have",
    "existing_job_hours_per_week": 0
  },
  "preferences": {
    "job_types": ["cafe / barista", "retail"],
    "avoid": ["night shifts after midnight"],
    "areas_preferred": ["XXXX", "XXXX", "Dublin X"],
    "max_travel": {"minutes": 35, "modes": ["walk", "bus", "Luas"]},
    "hours_wanted_per_week": 16,
    "availability": {
      "weekdays": "after 4pm Mon, Wed, Fri",
      "weekends": "Saturday and Sunday all day",
      "notes": "Exams 5-16 May"
    },
    "start": "asap",
    "min_pay_per_hour": null,
    "contract_types": ["part-time", "temporary", "fixed-term", "casual"]
  },
  "languages": [
    {"language": "English", "level": "Fluent (IELTS 7.5)"},
    {"language": "Hindi", "level": "Native"}
  ],
  "skills": ["Customer service", "Cash handling", "Microsoft Excel"],
  "certifications": [
    {"name": "HACCP Level 1 (food safety)", "issuer": "Online course", "date": "2026-10"}
  ],
  "experience": [
    {
      "title": "Sales Assistant",
      "employer": "XXXX Fashion Retail",
      "location": "XXXX, XXXX",
      "start": "2023-06",
      "end": "2024-12",
      "employer_context": "Large fashion retail chain",
      "bullets": [
        "Served 80-120 customers a day on the shop floor and at the till",
        "Handled cash and card payments and balanced the till at close"
      ]
    }
  ],
  "volunteering": [],
  "education": [
    {
      "qualification": "MSc Business Analytics",
      "institution": "University College Dublin",
      "location": "Dublin",
      "start": "2026-09",
      "end": "2027-08",
      "details": []
    }
  ],
  "cv": {"original_file": "XXXX-CV.pdf", "last_built": null},
  "applications": [],
  "notes": ""
}
```

Field notes:
- `permission.stamp`: one of `"2"`, `"2A"`, `"1G"`, `"4"`, `"EU"`, `"EEA"`, `"UK"`, `"Swiss"`, `"Irish"`, or free text for anything else (the hours script will then refuse to guess).
- `permission.ppsn_status`: `"have"`, `"applied"` or `"not_yet"`. Never store the number itself.
- `experience[].employer_context`: a short explanation of an overseas employer that an Irish recruiter won't know ("family-run grocery shop, 6 staff"). It makes overseas experience easy to understand on the CV.
- Do not add fields for PPSN, passport or IRP numbers, date of birth, street address, nationality or photo. The checks in §5 catch any that slip in.

---

## 3. Job record format

Use this shape for every job found in a search, whether it's shown in the shortlist or saved in `applications`. Put the ad's web address in `ad_page`, copied exactly from the search result or page where you found it.

```json
{
  "id": "2026-12-05-insomnia-rathmines-barista",
  "title": "Barista (Part-time)",
  "employer": "Insomnia Coffee Company",
  "area": "Rathmines, Dublin 6",
  "ad_page": "",
  "source": "Indeed Ireland via web search",
  "found_on": "2026-12-05",
  "posted": "2 days ago",
  "hours": "12-16 hrs/week, weekends",
  "pay": "€14.50/hr",
  "contract": "part-time, permanent",
  "requirements": ["barista experience preferred", "weekend availability"],
  "fit": "Strong",
  "fit_reason": "Walking distance; weekend shifts match availability; has cafe experience",
  "flags": [],
  "status": "shortlisted",
  "cv_file": null,
  "status_history": [{"date": "2026-12-05", "status": "shortlisted"}],
  "notes": ""
}
```

`id` = found date + employer + area + role, lowercased and joined with hyphens. Keep it stable so the same job is recognised when it turns up again in a later search. Don't list a job as "new" if its id is already in `applications`.

---

## 4. Application statuses

`shortlisted` → `cv_ready` → `applied` → `interview` → `offer` / `rejected` / `no_reply` / `withdrawn`

To add a job, append its job record to `applications` with `status: shortlisted` and a `status_history` entry `{date, status}`. To change a status, update `status` and append to `status_history`. Every time the file changes, set `updated_at` to today. If a job has been `applied` for 14+ days with no change, suggest a short polite follow-up, or marking it `no_reply` and moving on.

---

## 5. Checking a profile file

Each time you open or save a profile, check it by reading the JSON:
- **Shape:** it parses as JSON and has `student`, `permission`, `preferences`, `experience`, `education` and `applications`.
- **Needed for the CV:** the student's `name` (in `student`), and an email or phone. If one is missing, ask.
- **Needed for the search:** `student.home_area`, `permission.stamp`, `preferences.job_types` and `preferences.max_travel.minutes`. If one is missing, ask.
- **IRP expiry:** if `permission.irp_expiry` is in the past or within about 2 months, remind the student once.
- **Sensitive data:** look for any field or text holding a PPS number (7 digits and 1–2 letters), a passport or IRP number, a date of birth, a street address, nationality or a photo. Remove it, and tell the student in one line why.
- **Tracker:** statuses use only the values in §4, `id`s are unique, and stale `applied` items get flagged.

For the student's summary, write 4–6 short lines: who they are and what they study, where they live and how far they'll travel, their stamp and current hours, what they want and when they're free, and a count of tracker items by status.

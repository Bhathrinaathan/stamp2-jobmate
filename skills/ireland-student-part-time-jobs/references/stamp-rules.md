# Work rules for international students in Ireland

Last checked: 5 December 2026. These rules change from time to time. When a student's question depends on an exact rule, check the official page linked here before stating it, and always give them the link. Rules come from Immigration Service Delivery (ISD, irishimmigration.ie); colleges' international offices restate them.

## Contents
1. Stamp 2: the common case
2. Other stamps and citizens
3. Edge cases
4. Getting set up to be paid: PPSN and Revenue
5. Official sources

---

## 1. Stamp 2 (full-time non-EU/EEA students on an ILEP-listed course)

| Period | Weekly limit |
|---|---|
| Term time (all other dates) | **20 hours** |
| 1 June – 30 September (inclusive) | **40 hours** |
| 15 December – 15 January (inclusive) | **40 hours** |

What students most often get wrong:
- **The limit is per week, not an average.** Working 30 hours one week and 10 the next is not allowed in term time.
- **It covers all jobs combined.** In term time, two jobs at 12 hours each (24) breaks the rule.
- **The holiday windows are fixed nationally.** A college's own reading week, Easter break or early end to exams does **not** unlock 40 hours.
- **No self-employment.** Stamp 2 holders can't be self-employed, freelancers or contractors. That rules out delivery-app riding (Deliveroo, Uber Eats, Just Eat couriers are usually contractors), taxi and ride-share driving, and private tutoring or childminding paid directly by families. The same kind of work as an *employee* (for example, at a grinds school or a crèche) is fine.
- **Before work starts**, the student needs a valid IRP card showing Stamp 2, and a PPSN to be paid properly. Some employers let a new starter begin while the PPSN application is in progress. The student then registers the job with Revenue once the number arrives.
- **Course work placements** that are an assessed part of the course (Level 7+, counting toward ECTS credits, up to 50% of the course length) can go over 20 hours. This is separate from part-time jobs. Point the student to their course office.
- Students must be able to support themselves without relying on part-time income. That's a condition of the permission, but it doesn't change the job search.

### 1a. Working out the weekly cap (do this before every search)

1. **Find the period for the date in question.** Holiday window = 1 June to 30 September, or 15 December to 15 January (both inclusive), giving a 40-hour cap. Any other date is term time, giving a 20-hour cap.
2. **Subtract the hours the student already works** in other jobs (`permission.existing_job_hours_per_week`). That's what they have left for a new job.
3. **Say when the cap next changes.** It goes to 40 on 1 June and 15 December, and back to 20 on 1 October and 16 January.
4. **For a job with a date range** (e.g. Christmas temp work), list the Monday–Sunday weeks it covers and give each week its cap. A week that's partly in a window gets the **lower** cap, to be safe. Flag every week where the job's hours are over what's left.

Worked examples:
- **On 5 December, already working 12 hrs:** term time, cap 20, so 8 left. From 15 December the cap is 40 (28 left), until 15 January.
- **A Christmas job at 30 hrs/week, 1 December to 20 January:**
  - weeks starting 1, 8 and 15 December are capped at 20. The week starting 15 December is mixed, so use the lower cap.
  - weeks starting 22 and 29 December, and 5 January, are capped at 40.
  - the week starting 12 January is mixed, so it's capped at 20.
  - the week starting 19 January is capped at 20.
  - The job only works if the employer caps the student at 20 in those weeks.
- **Stamp 1G:** 40 hrs/week all year. **Stamp 2A:** no work. **Stamp 4 or EU/EEA/UK/Swiss/Irish citizens:** no student cap; normal working-time law applies (on average up to 48 hrs/week).

## 2. Other stamps and citizens

| Status | Work rights (summary) | What the skill does |
|---|---|---|
| **Stamp 2A** | Not allowed to work | Don't search. Explain kindly and point them to their international office. |
| **Stamp 1G** (Third Level Graduate Programme) | Can work full-time (up to 40 hrs/week). No self-employment. | Search full-time and part-time |
| **Stamp 4** | Can work without an employment permit; no student hour cap | Search normally |
| **EU/EEA, Swiss, UK, Irish citizens** | Free to work; no student hour cap | Search normally. Still useful for the CV and search features. |
| **Waiting for 1G after the course ends** | Treated as Stamp 2 until the 1G is issued: 20 hrs/week outside the holiday windows | Apply the Stamp 2 rules |
| **Any other stamp, or unsure** | Depends on the specific permission | Don't guess. Ask them to check their IRP card's stamp and confirm with ISD or the college international office before you search. |

## 3. Edge cases

- **Renewing an IRP card.** ISD's notice to employers says someone who applied to renew **before** their card expired may keep working on their existing conditions for up to 12 weeks after expiry, while the renewal is processed, using the application receipt as evidence. If the permission expired before they applied, they're not permitted to work. The notice doesn't mention students specifically, so a student in this situation should confirm with ISD or their international office.
- **IRP expiring soon.** If `permission.irp_expiry` is within about 2 months, mention it once. Employers often ask to see a valid card.
- **A shift pattern that crosses a holiday boundary** (e.g. a Christmas temp job from 1 December): weeks before 15 December are capped at 20 hours. Work it out week by week (§1a). For a week that's partly in a window, use the lower limit to be safe.
- **Two employers.** The student is responsible for keeping the combined total under the cap. Each employer only sees their own hours.

## 4. Getting set up to be paid

1. **PPSN (Personal Public Service Number)**: apply online at MyWelfare.ie with a basic MyGovID account. Students usually need their immigration registration (IRP) done first, plus proof of identity (passport), proof of address and a reason for needing the number (a job offer or employment works). An in-person appointment may be needed. Gov.ie service page: https://www.gov.ie/en/department-of-social-protection/services/get-a-personal-public-service-pps-number/
2. **Revenue myAccount → register the first job.** For a first job in Ireland, the *employee* registers it (PAYE Services → "Add Job or Pension Details"). They need the employer's tax registration number, their start date and how often they're paid. Until this is done, the employer must deduct **Emergency Tax**, which is much higher. Later jobs are registered by the employer. https://www.revenue.ie/en/jobs-and-pensions/starting-your-first-job/index.aspx
3. **Bank account.** Most employers pay by bank transfer. Students typically open one with an Irish bank or a digital bank that issues an IBAN.

## 5. Official sources (give these links to students)

- ISD, studying in Ireland and work conditions: https://www.irishimmigration.ie/coming-to-study-in-ireland/what-are-my-study-options/planning-to-study-in-ireland/
- ISD, immigration permission stamps explained: https://www.irishimmigration.ie/registering-your-immigration-permission/information-on-registering/immigration-permission-stamps/
- ISD, notice to employers on IRP renewals: https://www.irishimmigration.ie/notice-to-employers-regarding-employees-awaiting-renewal-of-their-irp-card/
- Third Level Graduate Programme (Stamp 1G): https://www.irishimmigration.ie/my-situation-has-changed-since-i-arrived-in-ireland/third-level-graduate-programme/
- Workplace Relations Commission notice on Stamp 2 hours: https://workplacerelations.ie/en/news-media/workplace_relations_notices/changes_to_employment_entitlements_of_non-eea_students_holding_immigration_stamp_2.html
- Revenue, starting your first job: https://www.revenue.ie/en/jobs-and-pensions/starting-your-first-job/index.aspx

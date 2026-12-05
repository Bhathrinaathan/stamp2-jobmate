#!/usr/bin/env python3
"""Work out the legal weekly work-hour cap for a student in Ireland.

Stamp 2 rule (Immigration Service Delivery): up to 20 hours a week in term time,
up to 40 hours a week from 1 June to 30 September and from 15 December to
15 January (inclusive). The cap is per week (not an average) and covers all
jobs combined.

Examples:
  python3 check_hours.py --stamp 2
  python3 check_hours.py --stamp 2 --date 2026-12-10 --existing-hours 12
  python3 check_hours.py --stamp 2 --start 2026-12-01 --end 2027-01-31 --job-hours 30
  python3 check_hours.py --stamp 1G --json
"""
import argparse
import datetime as dt
import json
import sys

TERM_CAP = 20
HOLIDAY_CAP = 40

# Stamps whose weekly cap this script knows. None = no student-specific cap.
STAMP_CAPS = {
    "2": "stamp2",
    "2A": 0,
    "1G": 40,
    "4": None,
    "IRISH": None,
    "EU": None,
    "EEA": None,
    "UK": None,
    "SWISS": None,
}

OFFICIAL_LINK = (
    "https://www.irishimmigration.ie/coming-to-study-in-ireland/"
    "what-are-my-study-options/planning-to-study-in-ireland/"
)


def normalise_stamp(raw):
    s = raw.strip().upper().replace("STAMP", "").replace(" ", "").replace("-", "")
    aliases = {"EU/EEA": "EU", "EUEEA": "EU", "IRELAND": "IRISH", "SWITZERLAND": "SWISS",
               "BRITISH": "UK", "GB": "UK"}
    return aliases.get(s, s)


def in_holiday_window(day):
    """True if the date falls in a Stamp 2 40-hour window."""
    if 6 <= day.month <= 9:
        return True
    if day.month == 12 and day.day >= 15:
        return True
    if day.month == 1 and day.day <= 15:
        return True
    return False


def stamp2_cap_for_day(day):
    return HOLIDAY_CAP if in_holiday_window(day) else TERM_CAP


def next_change(day):
    """Next date the Stamp 2 cap changes, and the new cap."""
    current = stamp2_cap_for_day(day)
    probe = day
    for _ in range(400):
        probe += dt.timedelta(days=1)
        if stamp2_cap_for_day(probe) != current:
            return probe, stamp2_cap_for_day(probe)
    return None, current


def window_end(day):
    """Last day of the current cap period."""
    change, _ = next_change(day)
    return change - dt.timedelta(days=1) if change else None


def week_breakdown(start, end, job_hours, existing):
    """Monday-Sunday weeks overlapping [start, end]. A week that is only partly
    inside a 40-hour window uses the lower cap, to stay safe."""
    rows = []
    monday = start - dt.timedelta(days=start.weekday())
    while monday <= end:
        sunday = monday + dt.timedelta(days=6)
        days = [monday + dt.timedelta(days=i) for i in range(7)]
        caps = {stamp2_cap_for_day(d) for d in days}
        cap = min(caps)
        mixed = len(caps) > 1
        remaining = max(cap - existing, 0)
        row = {
            "week_start": monday.isoformat(),
            "week_end": sunday.isoformat(),
            "cap": cap,
            "mixed_week": mixed,
            "remaining_after_existing": remaining,
        }
        if job_hours is not None:
            row["job_fits"] = job_hours <= remaining
        rows.append(row)
        monday += dt.timedelta(days=7)
    return rows


def fmt(day):
    return day.strftime("%-d %b %Y") if sys.platform != "win32" else day.strftime("%d %b %Y")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--stamp", required=True, help="2, 2A, 1G, 4, EU, EEA, UK, Swiss, Irish")
    p.add_argument("--date", help="Date to check, YYYY-MM-DD (default: today)")
    p.add_argument("--existing-hours", type=float, default=0, help="Hours/week already worked in other jobs")
    p.add_argument("--job-hours", type=float, help="Weekly hours the job being considered needs")
    p.add_argument("--start", help="Job start date YYYY-MM-DD (for a week-by-week breakdown)")
    p.add_argument("--end", help="Job end date YYYY-MM-DD")
    p.add_argument("--json", action="store_true", help="Print JSON instead of text")
    a = p.parse_args()

    day = dt.date.fromisoformat(a.date) if a.date else dt.date.today()
    stamp = normalise_stamp(a.stamp)
    rule = STAMP_CAPS.get(stamp, "unknown")
    out = {"stamp": stamp, "date": day.isoformat(), "official_source": OFFICIAL_LINK}

    if rule == "unknown":
        out.update(status="unknown_stamp",
                   message=(f"No built-in rule for stamp '{a.stamp}'. Don't guess: ask the student to check "
                            "the stamp on their IRP card and confirm their work rights with Immigration Service "
                            "Delivery or their college international office."))
    elif rule == 0:
        out.update(status="not_permitted", cap=0,
                   message="Stamp 2A holders are not permitted to work in Ireland.")
    elif rule is None:
        out.update(status="no_student_cap", cap=None,
                   message=("No student-specific weekly cap. Normal working-time law applies "
                            "(average maximum 48 hours a week)."))
    elif rule == 40:
        remaining = max(40 - a.existing_hours, 0)
        out.update(status="ok", cap=40, remaining_after_existing=remaining,
                   message=(f"Stamp 1G: up to 40 hrs/week (full-time), {remaining:g} left after existing jobs. "
                            "No self-employment."))
        if a.job_hours is not None:
            out["job_fits"] = a.job_hours <= remaining
    else:  # Stamp 2
        cap = stamp2_cap_for_day(day)
        period = "holiday window" if cap == HOLIDAY_CAP else "term time"
        remaining = max(cap - a.existing_hours, 0)
        change, new_cap = next_change(day)
        end_of_period = window_end(day)
        out.update(status="ok", cap=cap, period=period,
                   period_ends=end_of_period.isoformat() if end_of_period else None,
                   next_change=change.isoformat() if change else None, next_cap=new_cap,
                   remaining_after_existing=remaining)
        msg = (f"Stamp 2 on {fmt(day)}: {period}, so up to {cap} hrs/week across all jobs "
               f"({remaining:g} left after existing jobs). ")
        if change:
            msg += f"From {fmt(change)} the cap becomes {new_cap} hrs/week."
        out["message"] = msg
        if a.job_hours is not None:
            out["job_fits_now"] = a.job_hours <= remaining
        if a.start or a.end:
            start = dt.date.fromisoformat(a.start) if a.start else day
            end = dt.date.fromisoformat(a.end) if a.end else start + dt.timedelta(weeks=8)
            weeks = week_breakdown(start, end, a.job_hours, a.existing_hours)
            out["weeks"] = weeks
            if a.job_hours is not None:
                bad = [w for w in weeks if not w["job_fits"]]
                out["weeks_over_cap"] = len(bad)
                if bad:
                    out["range_message"] = (
                        f"{len(bad)} of {len(weeks)} weeks would exceed the cap at {a.job_hours:g} hrs/week. "
                        "The job only works if the employer agrees to keep the student within the "
                        "'available' hours shown for those weeks.")
                else:
                    out["range_message"] = f"All {len(weeks)} weeks fit at {a.job_hours:g} hrs/week."
        out["reminders"] = [
            "The cap is per week, not an average.",
            "It covers all jobs combined.",
            "No self-employment (delivery-app riding, taxi, freelance).",
            "College reading weeks and Easter breaks are NOT holiday windows.",
        ]

    if a.json:
        print(json.dumps(out, indent=2))
        return
    print(out.get("message", ""))
    if "range_message" in out:
        print(out["range_message"])
    for w in out.get("weeks", []):
        flag = " (mixed week: lower cap used)" if w["mixed_week"] else ""
        fits = ""
        if "job_fits" in w:
            fits = "  fits" if w["job_fits"] else "  OVER CAP"
        print(f"  {w['week_start']} to {w['week_end']}: cap {w['cap']}, "
              f"{w['remaining_after_existing']:g} available{fits}{flag}")
    for r in out.get("reminders", []):
        print(f"- {r}")
    print(f"Official source: {OFFICIAL_LINK}")


if __name__ == "__main__":
    main()

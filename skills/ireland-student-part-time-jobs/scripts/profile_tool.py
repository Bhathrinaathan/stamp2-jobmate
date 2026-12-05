#!/usr/bin/env python3
"""Validate, summarise and update a student's job profile file.

Commands:
  validate <profile.json>                  check structure and flag sensitive data
  summary  <profile.json>                  short, human-readable summary
  track    <profile.json> --job '<json>'   add a job record to the tracker (or update it if the id exists)
  track    <profile.json> --id <id> --status applied [--cv-file X.docx] [--note "..."]
  strip    <profile.json>                  remove sensitive fields (PPSN, passport...) in place

The format is described in references/profile-schema.md.
"""
import argparse
import datetime as dt
import json
import re
import sys

REQUIRED = {
    "student": dict, "permission": dict, "preferences": dict,
    "experience": list, "education": list, "applications": list,
}
STATUSES = ["shortlisted", "cv_ready", "applied", "interview", "offer", "rejected", "no_reply", "withdrawn"]
SENSITIVE_KEYS = re.compile(r"pps|passport|irp_?(no|num)|gnib|date_?of_?birth|\bdob\b|birth|street|address_line|"
                            r"nationality|photo|bank|iban|ssn", re.I)
PPSN_VALUE = re.compile(r"\b\d{7}[A-Wa-w][A-Za-z]?\b")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, data):
    data["updated_at"] = dt.date.today().isoformat()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield f"{path}.{k}" if path else k, k, v
            yield from walk(v, f"{path}.{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}[{i}]")


def sensitive_findings(data):
    found = []
    for p, key, value in walk(data):
        if key in ("ppsn_status", "home_area", "eircode_routing_key", "areas_preferred", "employer_context"):
            continue
        if SENSITIVE_KEYS.search(key):
            found.append(p)
        elif isinstance(value, str) and PPSN_VALUE.search(value):
            found.append(f"{p} (looks like a PPS number)")
    return found


def validate(data):
    errors, warnings = [], []
    for key, typ in REQUIRED.items():
        if key not in data:
            errors.append(f"missing '{key}'")
        elif not isinstance(data[key], typ):
            errors.append(f"'{key}' should be a {typ.__name__}")
    st = data.get("student", {})
    if not st.get("name"):
        warnings.append("student.name is empty (needed for the CV)")
    if not (st.get("email") or st.get("phone")):
        warnings.append("no email or phone (needed for the CV)")
    if not st.get("home_area"):
        warnings.append("student.home_area is empty (needed to rank by commute)")
    perm = data.get("permission", {})
    if not perm.get("stamp"):
        warnings.append("permission.stamp is empty: hours can't be checked")
    exp_irp = perm.get("irp_expiry")
    if exp_irp:
        try:
            y, m = map(int, str(exp_irp)[:7].split("-"))
            months_left = (y - dt.date.today().year) * 12 + (m - dt.date.today().month)
            if months_left < 0:
                warnings.append(f"IRP expiry {exp_irp} is in the past: check the student's permission is renewed")
            elif months_left <= 2:
                warnings.append(f"IRP expires {exp_irp}: remind the student to renew in time")
        except ValueError:
            warnings.append("permission.irp_expiry should be YYYY-MM")
    if perm.get("ppsn_status") not in (None, "have", "applied", "not_yet"):
        warnings.append("permission.ppsn_status should be have / applied / not_yet")
    prefs = data.get("preferences", {})
    if not prefs.get("job_types"):
        warnings.append("preferences.job_types is empty")
    if not (prefs.get("max_travel") or {}).get("minutes"):
        warnings.append("preferences.max_travel.minutes is empty")
    ids = set()
    for i, app in enumerate(data.get("applications", [])):
        if app.get("status") not in STATUSES:
            warnings.append(f"applications[{i}].status '{app.get('status')}' is not one of {STATUSES}")
        if app.get("id") in ids:
            warnings.append(f"duplicate application id {app.get('id')}")
        ids.add(app.get("id"))
    for f in sensitive_findings(data):
        errors.append(f"sensitive data should not be stored: {f}")
    return errors, warnings


def summary(data):
    st, perm, prefs = data.get("student", {}), data.get("permission", {}), data.get("preferences", {})
    travel = prefs.get("max_travel") or {}
    avail = prefs.get("availability") or {}
    lines = [
        f"{st.get('name') or 'Student'}: {st.get('course') or 'course not set'}"
        f"{', ' + st['college'] if st.get('college') else ''}",
        f"Lives: {st.get('home_area') or '?'} · travels up to {travel.get('minutes', '?')} min by "
        f"{', '.join(travel.get('modes') or []) or '?'}",
        f"Stamp {perm.get('stamp') or '?'} · PPSN: {perm.get('ppsn_status') or '?'} · already works "
        f"{perm.get('existing_job_hours_per_week') or 0} hrs/week",
        f"Wants: {', '.join(prefs.get('job_types') or []) or '?'} · ~{prefs.get('hours_wanted_per_week') or '?'} hrs/week",
        f"Available: {avail.get('weekdays') or '?'}; {avail.get('weekends') or '?'}",
        f"Experience: {len(data.get('experience') or [])} roles · Languages: "
        + ", ".join(l.get("language", "") if isinstance(l, dict) else str(l) for l in data.get("languages") or []),
    ]
    apps = data.get("applications") or []
    if apps:
        counts = {}
        for a in apps:
            counts[a.get("status")] = counts.get(a.get("status"), 0) + 1
        lines.append("Tracker: " + ", ".join(f"{n} {s}" for s, n in counts.items()))
        stale = []
        for a in apps:
            if a.get("status") == "applied":
                last = (a.get("status_history") or [{}])[-1].get("date")
                if last and (dt.date.today() - dt.date.fromisoformat(last)).days >= 14:
                    stale.append(f"{a.get('title')} at {a.get('employer')}")
        if stale:
            lines.append("Applied 14+ days ago with no update: " + "; ".join(stale))
    return "\n".join(lines)


def track(data, job_json=None, job_id=None, status=None, cv_file=None, note=None):
    apps = data.setdefault("applications", [])
    today = dt.date.today().isoformat()
    if job_json:
        job = json.loads(job_json)
        if not job.get("id"):
            sys.exit("job JSON needs an 'id' (see profile-schema.md)")
        existing = next((a for a in apps if a.get("id") == job["id"]), None)
        if existing:
            existing.update({k: v for k, v in job.items() if v is not None and k != "status_history"})
            job = existing
        else:
            job.setdefault("status", "shortlisted")
            job.setdefault("found_on", today)
            job.setdefault("status_history", [{"date": today, "status": job["status"]}])
            apps.append(job)
        return f"Tracked {job['id']} ({job['status']})"
    job = next((a for a in apps if a.get("id") == job_id), None)
    if not job:
        sys.exit(f"No application with id {job_id}")
    if status:
        if status not in STATUSES:
            sys.exit(f"status must be one of {STATUSES}")
        job["status"] = status
        job.setdefault("status_history", []).append({"date": today, "status": status})
    if cv_file:
        job["cv_file"] = cv_file
    if note:
        job["notes"] = (job.get("notes") + " | " if job.get("notes") else "") + note
    return f"Updated {job_id} ({job['status']})"


def strip_sensitive(data):
    removed = []

    def rec(obj, path=""):
        if isinstance(obj, dict):
            for k in list(obj.keys()):
                p = f"{path}.{k}" if path else k
                if k not in ("ppsn_status",) and SENSITIVE_KEYS.search(k) and k not in (
                        "home_area", "eircode_routing_key", "areas_preferred", "employer_context"):
                    removed.append(p)
                    del obj[k]
                elif isinstance(obj[k], str) and PPSN_VALUE.search(obj[k]):
                    obj[k] = PPSN_VALUE.sub("[removed]", obj[k])
                    removed.append(f"{p} (PPS-like number redacted)")
                else:
                    rec(obj[k], p)
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                if isinstance(v, str) and PPSN_VALUE.search(v):
                    obj[i] = PPSN_VALUE.sub("[removed]", v)
                    removed.append(f"{path}[{i}] (PPS-like number redacted)")
                else:
                    rec(v, f"{path}[{i}]")
    rec(data)
    return removed


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["validate", "summary", "track", "strip"])
    ap.add_argument("profile")
    ap.add_argument("--job", help="Job record JSON (for track)")
    ap.add_argument("--id", help="Existing job id (for track)")
    ap.add_argument("--status", help="New status (for track)")
    ap.add_argument("--cv-file", help="CV file name to record (for track)")
    ap.add_argument("--note", help="Note to append (for track)")
    a = ap.parse_args()
    data = load(a.profile)

    if a.command == "validate":
        errors, warnings = validate(data)
        for e in errors:
            print(f"ERROR: {e}")
        for w in warnings:
            print(f"warning: {w}")
        if not errors and not warnings:
            print("Profile OK")
        sys.exit(1 if errors else 0)
    if a.command == "summary":
        print(summary(data))
        return
    if a.command == "track":
        if not a.job and not a.id:
            sys.exit("track needs --job '<json>' or --id <id>")
        msg = track(data, a.job, a.id, a.status, a.cv_file, a.note)
        save(a.profile, data)
        print(msg)
        return
    if a.command == "strip":
        removed = strip_sensitive(data)
        save(a.profile, data)
        print("Removed: " + (", ".join(removed) if removed else "nothing"))


if __name__ == "__main__":
    main()

"""Validation and business rules between the HTTP layer and the DAO."""
from datetime import date
import dao

STATUSES = ["Applied", "Online Test", "Interview", "Offer", "Rejected"]


def _required(form, key):
    value = form.get(key, "").strip()
    if not value:
        raise ValueError(f"Enter a {key}.")
    return value


def _check_status(status):
    if status not in STATUSES:
        raise ValueError("Pick a valid status.")


def all_jobs():
    return dao.find_all()


def add(form):
    company, role = _required(form, "company"), _required(form, "role")
    status = form.get("status", "Applied")
    _check_status(status)
    raw_date = form.get("appliedOn", "").strip()
    try:
        applied_on = date.fromisoformat(raw_date) if raw_date else date.today()
    except ValueError:
        raise ValueError("Date must look like 2026-12-31.")
    dao.insert(company, role, status, form.get("location", "").strip(),
               applied_on, form.get("notes", "").strip())


def move(job_id, status):
    _check_status(status)
    return dao.update_status(job_id, status)


def remove(job_id):
    return dao.delete(job_id)


def stats():
    counts = dao.count_by_status()
    return {s: counts.get(s, 0) for s in STATUSES}

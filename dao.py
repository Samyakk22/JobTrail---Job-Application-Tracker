"""All SQL lives here. Every query is parameterized (%s) to prevent SQL injection."""
from db import cursor


def find_all():
    sql = """SELECT a.id, c.name AS company, a.role, a.status,
                    IFNULL(a.location, '') AS location,
                    DATE_FORMAT(a.applied_on, '%Y-%m-%d') AS appliedOn,
                    IFNULL(a.notes, '') AS notes
             FROM applications a JOIN companies c ON c.id = a.company_id
             ORDER BY a.applied_on DESC, a.id DESC"""
    with cursor(dictionary=True) as cur:
        cur.execute(sql)
        return cur.fetchall()


def insert(company, role, status, location, applied_on, notes):
    """Upsert the company and insert the application in one transaction."""
    with cursor(commit=True) as cur:
        cur.execute(
            "INSERT INTO companies(name) VALUES(%s) ON DUPLICATE KEY UPDATE id = LAST_INSERT_ID(id)",
            (company,))
        company_id = cur.lastrowid
        cur.execute(
            "INSERT INTO applications(company_id, role, status, location, applied_on, notes) "
            "VALUES(%s, %s, %s, %s, %s, %s)",
            (company_id, role, status, location, applied_on, notes))


def update_status(job_id, status):
    with cursor(commit=True) as cur:
        cur.execute("UPDATE applications SET status = %s WHERE id = %s", (status, job_id))
        if cur.rowcount > 0:
            return True
        # MySQL reports 0 changed rows when the status is unchanged, so check the row exists.
        cur.execute("SELECT 1 FROM applications WHERE id = %s", (job_id,))
        return cur.fetchone() is not None


def delete(job_id):
    with cursor(commit=True) as cur:
        cur.execute("DELETE FROM applications WHERE id = %s", (job_id,))
        return cur.rowcount > 0


def count_by_status():
    with cursor() as cur:
        cur.execute("SELECT status, COUNT(*) FROM applications GROUP BY status")
        return dict(cur.fetchall())

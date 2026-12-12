"""MySQL connection helper. Override defaults with DB_HOST, DB_USER, DB_PASS, DB_NAME."""
import os
from contextlib import contextmanager
import mysql.connector


def _connect():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASS", ""),
        database=os.getenv("DB_NAME", "job_tracker"),
    )


@contextmanager
def cursor(dictionary=False, commit=False):
    """Yield a cursor. With commit=True everything inside runs as ONE transaction:
    it commits on success and rolls back if anything raises."""
    conn = _connect()
    try:
        cur = conn.cursor(dictionary=dictionary)
        yield cur
        if commit:
            conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

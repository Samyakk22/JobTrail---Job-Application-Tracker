# Job Tracker (Python)

Track job applications on a drag-and-drop board. Flask + mysql-connector-python + MySQL, with a vanilla JavaScript frontend.

**Flow:** `web/index.html` → `app.py` (routes) → `service.py` (validation) → `dao.py` (SQL) → MySQL

| Method | Route | Purpose |
|---|---|---|
| GET | `/api/jobs` | List applications (JOIN on companies) |
| POST | `/api/jobs` | Add one (company upsert + insert in one transaction) |
| PUT | `/api/jobs/<id>` | Change status |
| DELETE | `/api/jobs/<id>` | Remove |
| GET | `/api/stats` | Counts per status (GROUP BY) |

## Run (Windows PowerShell)
1. Run `schema.sql` in MySQL Workbench (Ctrl + Shift + Enter).
2. In this folder:
```
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:DB_PASS = "your_mysql_password"
python app.py
```
3. Open http://localhost:5000

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process Bypass` first.
`DB_USER`, `DB_HOST` and `DB_NAME` can be overridden the same way.

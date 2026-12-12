# Job Tracker: Job Application Manager

Job Tracker is a web app for managing job applications on a Kanban board. Every application is a card, and you drag it across columns as it moves from Applied to Online Test, Interview, Offer or Rejected.

Built with **Python, Flask and MySQL**, with a vanilla **JavaScript** frontend that talks to a REST API. All SQL is written by hand (no ORM).

## Features

- **Kanban board** with five stages: Applied, Online Test, Interview, Offer, Rejected
- **Drag and drop** to move an application between stages, plus a dropdown on each card for keyboard and touch use
- **Add and delete** applications with company, role, location, date and notes
- **Live summary** showing total applications, how many are at interview stage, and the percentage that have heard back
- **Validation and error messages** for missing fields, bad dates and invalid statuses

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask (REST API) |
| Database | MySQL 8, `mysql-connector-python` |
| Frontend | HTML, CSS, vanilla JavaScript (`fetch` API, HTML5 drag and drop) |
| Architecture | Routes (`app.py`), validation (`service.py`), SQL (`dao.py`), connections (`db.py`) |

## Project Structure

```
job-tracker-py/
├── app.py            # Flask routes and error handlers
├── service.py        # Validation and business rules
├── dao.py            # All SQL queries (parameterized)
├── db.py             # MySQL connection and transaction helper
├── schema.sql        # Database and table definitions
├── requirements.txt
└── web/
    └── index.html    # Kanban UI (HTML, CSS and JavaScript)
```

## Database Design

```mermaid
erDiagram
    companies ||--o{ applications : has
    companies {
        int id PK
        varchar name UK
    }
    applications {
        int id PK
        int company_id FK
        varchar role
        enum status
        varchar location
        date applied_on
        text notes
    }
```

- `applications.company_id` is a foreign key to `companies` with `ON DELETE CASCADE`.
- Company names are unique, so applying to the same company twice reuses one row.
- An index on `status` supports the board and statistics queries.
- The board query uses a `JOIN`, and the summary uses `GROUP BY`.

## How It Works

- **Transactions:** adding an application upserts the company and inserts the application in one transaction. If either statement fails, both roll back.
- **SQL injection protection:** every query uses parameterized statements (`%s` placeholders).
- **Layering:** routes handle HTTP, the service layer validates input, and the DAO layer is the only code that touches SQL.

## API

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Serves the Kanban UI |
| GET | `/api/jobs` | List all applications (JOIN on companies) |
| POST | `/api/jobs` | Add an application (form fields: `company`, `role`, `status`, `location`, `appliedOn`, `notes`) |
| PUT | `/api/jobs/<id>` | Change an application's status |
| DELETE | `/api/jobs/<id>` | Delete an application |
| GET | `/api/stats` | Count of applications per status (GROUP BY) |

Errors return JSON like `{"error": "Enter a company."}` with a 400 status (invalid input) or 404 (not found).

## Getting Started

### Prerequisites

- Python 3.10 or newer
- MySQL 8 running locally

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Samyakk22/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Create the database.** Run `schema.sql` in MySQL Workbench, or from a terminal:
   ```bash
   mysql -u root -p < schema.sql
   ```

3. **Create a virtual environment and install dependencies**

   Windows (PowerShell):
   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
   macOS / Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Set your MySQL password and run**

   Windows (PowerShell):
   ```powershell
   $env:DB_PASS = "your_mysql_password"
   python app.py
   ```
   macOS / Linux:
   ```bash
   export DB_PASS="your_mysql_password"
   python app.py
   ```

5. Open **http://localhost:5000**

### Configuration

| Variable | Default | Purpose |
|---|---|---|
| `DB_HOST` | `localhost` | MySQL host |
| `DB_USER` | `root` | MySQL user |
| `DB_PASS` | *(empty)* | MySQL password |
| `DB_NAME` | `job_tracker` | Database name |


## Author

**Samyak Kamble**: [GitHub](https://github.com/Samyakk22) · [LinkedIn](https://www.linkedin.com/in/samyakkamble22)

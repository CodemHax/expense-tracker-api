# Smart Expense Tracker API

A REST API to manage personal expenses, built with **Python**, **FastAPI**, and full **async** I/O.

## Features

- **Add** an expense (auto-incrementing integer ID, title, amount, category, optional date defaulting to today)
- **View** all expenses
- **Filter** expenses by category
- **Calculate** total expenses (overall and by category)
- **Delete** an expense
- **Category enum validation** — `food`, `transport`, `utilities`, `entertainment`, `housing`, `other`
- **Interactive API docs** at `/docs` (Swagger UI with dropdown select for categories) and `/redoc` (ReDoc) — bonus feature

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.10+ |
| Framework | FastAPI (fully async) |
| Validation | Pydantic v2 + `str, Enum` for categories |
| Config | `pydantic-settings` + `.env` |
| Storage | Local JSON file (`aiofiles` + `asyncio.Lock`) |
| Testing | pytest + httpx |

## Setup & Installation

### Prerequisites

- Python 3.10 or higher
- pip

### Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Storage file path is configurable via `.env` (defaults to `expenses.json`). An example template is provided in `.env.example`:

```bash
cp .env.example .env
```

Contents of `.env`:
```env
STORAGE_FILE=expenses.json
```

## Running the Server

```bash
python -m uvicorn src.main:app --reload
```

The server starts at `http://localhost:8000`.

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Running Tests

```bash
python -m pytest tests/ -v
```

## API Endpoints

### Add an Expense

```
POST /expenses/add   (or POST /expenses)
```

**Request body:**

```json
{
  "title": "Lunch at cafe",
  "amount": 12.50,
  "category": "food",
  "date": "2026-08-01"
}
```

*Note: `date` is optional. If omitted, it automatically defaults to today's date.*

**Response (201):**

```json
{
  "id": 1,
  "title": "Lunch at cafe",
  "amount": 12.50,
  "category": "food",
  "date": "2026-08-01"
}
```

---

### List All Expenses

```
GET /expenses/view   (or GET /expenses)
GET /expenses/view?category=food
```

Optional `category` query parameter filters results. Returns an empty list if no expenses match.

**Response (200):**

```json
[
  {
    "id": 1,
    "title": "Lunch at cafe",
    "amount": 12.50,
    "category": "food",
    "date": "2026-08-01"
  }
]
```

---

### Get a Single Expense

```
GET /expenses/{id}
```

**Response (200):** Returns the expense object.  
**Response (404):** Expense not found.

---

### Get Total Expenses

```
GET /expenses/total
GET /expenses/total?category=food
```

**Response (200 - Overall Total):**

```json
{
  "total": 57.50,
  "count": 2,
  "category": "all"
}
```

`category` returns `"all"` when no filter is specified.

---

### Delete an Expense

```
DELETE /expenses/{id}
```

**Response (204):** Successfully deleted.  
**Response (404):** Expense not found.

---

## Validation Rules

| Field | Rule |
|-------|------|
| `title` | Required, non-empty string |
| `amount` | Required, float greater than `0` |
| `category` | Required, one of: `food`, `transport`, `utilities`, `entertainment`, `housing`, `other` |
| `date` | Optional, ISO format `YYYY-MM-DD` (defaults to today's date) |

All validation errors return `422 Unprocessable Entity` with field-level details.

## Project Structure

```
your-repo/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── .env.example             # Template configuration file
├── .env                     # STORAGE_FILE config (default: expenses.json)
├── .gitignore               # Excludes pycache, env, test caches, local JSON
├── src/
│   ├── __init__.py
│   ├── main.py              # App init, app.state wiring, router mount
│   ├── config.py            # pydantic-settings Settings class
│   ├── database/
│   │   └── storage.py       # Async JSON storage with asyncio.Lock
│   ├── dependencies/
│   │   └── __init__.py      # get_service() — reads ExpenseService from app.state
│   ├── models/
│   │   └── expense.py       # Pydantic schemas + Category enum
│   ├── routes/
│   │   └── expenses.py      # APIRouter with all /expenses endpoints
│   └── services/
│       └── expense_service.py  # Business logic layer
└── tests/
    ├── __init__.py
    └── test_expenses.py     # Full test suite — isolated per test via tmp_path
```

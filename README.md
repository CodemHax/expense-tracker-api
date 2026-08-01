# Smart Expense Tracker API

A REST API to manage personal expenses, built with **Python**, **FastAPI**, and full **async** I/O.

## Features

- **Add** an expense (auto-incrementing integer ID, title, amount, category, optional date defaulting to today)
- **View** all expenses
- **Filter** expenses by category (`food`, `transport`, `utilities`, `entertainment`, `housing`, `other`)
- **Calculate** total expenses (overall and by category)
- **Delete** an expense
- **Category enum validation** — strictly enforced via Pydantic
- **Global Exception Handling** — catches unhandled server errors gracefully, returning structured JSON 500 responses without leaking stack traces
- **Interactive API docs** at `/docs` (Swagger UI with dropdown selection) and `/redoc` (ReDoc)
- **Root redirect** (`GET /`) to Swagger documentation

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.10+ |
| Framework | FastAPI (fully async) |
| Validation | Pydantic v2 + Python Enum |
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

- **Root Redirect**: [http://localhost:8000/](http://localhost:8000/) (redirects to `/docs`)
- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Running Tests

```bash
python -m pytest tests/ -v
```

## API Endpoints

### 1. Add an Expense

```http
POST /expenses/add
```

**Request Body:**

```json
{
  "title": "Lunch at cafe",
  "amount": 12.50,
  "category": "food",
  "date": "2026-08-01"
}
```

*Note: `date` is optional. If omitted, it automatically defaults to today's ISO date (e.g. `"2026-08-01"`).*

**Response (`201 Created`):**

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

### 2. List All Expenses (View & Filter)

```http
GET /expenses/view
GET /expenses/view?category=food
```

Optional `category` query parameter filters expenses by category. Returns an empty list `[]` if no expenses match.

**Response (`200 OK`):**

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

### 3. Get Total Expenses

```http
GET /expenses/total
GET /expenses/total?category=food
```

Calculates the sum and count of expenses. If no category filter is provided, `"category"` defaults to `"all"`.

**Response (`200 OK` - Overall Total):**

```json
{
  "amount": 57.50,
  "count": 2,
  "category": "all"
}
```

**Response (`200 OK` - Filtered by Category):**

```json
{
  "amount": 12.50,
  "count": 1,
  "category": "food"
}
```

---

### 4. Get Single Expense by ID

```http
GET /expenses/get/{id}
```

**Response (`200 OK`):** Returns the expense object.  
**Response (`404 Not Found`):** `{"detail": "Expense with id 999 not found"}`

---

### 5. Delete an Expense

```http
DELETE /expenses/delete/{id}
```

**Response (`204 No Content`):** Successfully deleted (no response body).  
**Response (`404 Not Found`):** `{"detail": "Expense with id 999 not found"}`

---

## Validation & Error Handling

| Field | Type | Validation Rule | Default |
|-------|------|-----------------|---------|
| `title` | string | Required, non-empty string | — |
| `amount` | float | Required, must be greater than `0` | — |
| `category` | string | Required, must be one of: `food`, `transport`, `utilities`, `entertainment`, `housing`, `other` | — |
| `date` | string | Optional, ISO format `YYYY-MM-DD` | Today's date |

- **Validation Errors (`422 Unprocessable Entity`)**: Returned when request body parameters fail validation constraints.
- **Unhandled Server Errors (`500 Internal Server Error`)**: Caught globally by FastAPI exception middleware, returning structured JSON (`{"detail": "An internal server error occurred. Please try again later."}`) without exposing internal stack traces.

## Project Structure

```
your-repo/
├── README.md                # Documentation & API reference
├── AI_NOTES.md              # AI usage & contribution documentation
├── requirements.txt         # Python dependencies
├── .env.example             # Template environment configuration file
├── .env                     # Local environment settings (STORAGE_FILE)
├── .gitignore               # Excludes pycache, env, test caches, local JSON
├── src/
│   ├── __init__.py
│   ├── main.py              # FastAPI app init, state wiring, global 500 error handler, root redirect
│   ├── config.py            # pydantic-settings Settings class
│   ├── database/
│   │   └── storage.py       # Async JSON storage driver with asyncio.Lock
│   ├── dependencies/
│   │   └── __init__.py      # get_service() dependency injection helper
│   ├── models/
│   │   └── expense.py       # Pydantic schemas & Category enum
│   ├── routes/
│   │   └── expenses.py      # APIRouter with all /expenses endpoints
│   └── services/
│       └── expense_service.py  # Business logic & calculation layer
└── tests/
    ├── __init__.py
    └── test_expenses.py     # 26 automated tests with test isolation via tmp_path
```

# AI Notes

## AI Tools Used

- **Claude & Gemini (AI Assistants)** — used for initial code generation, architectural scaffolding, refactoring, and test coverage review.

## What Was AI-Generated vs. Written by Me

### Written by Me

1. **Layered Architecture** — Designed the split across `models/`, `database/`, `services/`, `dependencies/`, and `routes/` for clean separation of concerns.
2. **Lock-Safe Storage (`src/database/storage.py`)** — Built the async JSON storage layer with `asyncio.Lock` for concurrency safety and `aiofiles` for non-blocking I/O.
3. **Global Exception Handling (`src/main.py`)** — Implemented global exception handling to catch unhandled server errors gracefully, log details securely, and return structured JSON 500 error responses without leaking stack traces.
4. **Category Enum & Validation (`src/models/expense.py`)** — Implemented `Category(str, Enum)` for strict input validation and automatic Swagger UI dropdown rendering.
5. **Total Response Schema Refinement (`src/models/expense.py`)** — Customized `TotalResponse` schema to return `amount` for total sum and default `category: "all"` when no filter is specified.
6. **Route Controllers & DI (`src/routes/expenses.py`)** — Implemented endpoint handlers, `fastapi.status` constants, route paths (`/add`, `/view`, `/total`, `/get/{id}`, `/delete/{id}`), and `app.state` dependency injection.
7. **Edge Case Test Suite (`tests/test_expenses.py`)** — Authored 26 unit/integration tests covering edge cases and 500 error handling, with file isolation via `tmp_path` and `app.dependency_overrides`.

### AI-Generated (with my review)

1. **Project Directory Scaffolding** — AI suggested the initial standard directory layout (`src/`, `tests/`, `requirements.txt`); I reviewed and structured the module imports.
2. **Pydantic Schema Boilerplate** — AI generated base Pydantic models; I added validation constraints (`gt=0`, `min_length=1`, `default_factory=datetime.date.today`).
3. **Service Layer Templates** — AI provided method signatures for `ExpenseService`; I added category string formatting (`str.split(".")[-1].lower()`) and total float rounding (`round(total, 2)`).
4. **Pytest Client Boilerplate** — AI generated basic request assertion blocks; I expanded them into 26 comprehensive edge-case tests with fixture isolation.
5. **Configuration & Documentation Templates** — AI generated initial `.env` config templates and README layout; I updated project trees, setup steps, and configuration details.

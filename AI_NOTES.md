# AI Notes

## AI Tools Used

- **Claude & Gemini (AI Assistants)** — used for initial code generation, refactoring, and test coverage review.

## What Was AI-Generated vs. Written by Me

### Written by Me

1. **Layered Architecture** — Designed the split across `models/`, `database/`, `services/`, `dependencies/`, and `routes/` for clean separation of concerns.
2. **Lock-Safe Storage (`src/database/storage.py`)** — Built the async JSON storage layer with `asyncio.Lock` for concurrency safety and `aiofiles` for non-blocking I/O.
3. **Global Exception Handling (`src/main.py`)** — Implemented global exception handling to catch unhandled server errors gracefully, log details securely, and return structured JSON 500 error responses without leaking stack traces.
4. **Category Enum & Validation (`src/models/expense.py`)** — Implemented `Category(str, Enum)` for strict input validation and automatic Swagger UI dropdown rendering.
5. **Route Controllers & DI (`src/routes/expenses.py`)** — Implemented endpoint handlers, `fastapi.status` constants, route aliases (`/add`, `/view`), and `app.state` dependency injection.
6. **Edge Case Test Suite (`tests/test_expenses.py`)** — Authored 26 unit/integration tests covering edge cases and 500 error handling, with file isolation via `tmp_path` and `app.dependency_overrides`.

### AI-Generated (with my review)

1. **Schema Scaffolding** — AI generated base Pydantic models; I added validation constraints (`gt=0`, `min_length=1`, `default_factory=datetime.date.today`).
2. **Service Method Signatures** — AI provided method templates; I added category string formatting (`str.split(".")[-1].lower()`) and total float rounding (`round(total, 2)`).
3. **Documentation Template** — AI drafted initial README structure; I updated project trees, setup steps, and configuration details.

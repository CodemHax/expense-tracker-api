from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from src.routes.expenses import router as expenses_router
from src.database.storage import ExpenseStorage
from src.services.expense_service import ExpenseService

app = FastAPI(
    title="Smart Expense Tracker API",
    description="A REST API to manage personal expenses. Supports adding, viewing, filtering, totaling, and deleting expenses.",
    version="1.0.0",
)

app.state.storage = ExpenseStorage()
app.state.service = ExpenseService(app.state.storage)

app.include_router(expenses_router)


@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")

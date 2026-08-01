import logging
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse, RedirectResponse

from src.routes.expenses import router as expenses_router
from src.database.storage import ExpenseStorage
from src.services.expense_service import ExpenseService

logger = logging.getLogger("uvicorn.error")

app = FastAPI()

app.state.storage = ExpenseStorage()
app.state.service = ExpenseService(app.state.storage)

app.include_router(expenses_router)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception on {request.method} {request.url}: {exc}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "An internal server error occurred. Please try again later."},
    )


@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")

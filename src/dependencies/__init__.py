from fastapi import Request

from src.services.expense_service import ExpenseService


def get_service(request: Request) -> ExpenseService:
    return request.app.state.service

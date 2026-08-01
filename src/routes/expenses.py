from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from fastapi.responses import JSONResponse

from src.models.expense import Category, Expense, ExpenseCreate, TotalResponse
from src.services.expense_service import ExpenseService
from src.dependencies import get_service

router = APIRouter(prefix="/expenses")


@router.post("/add", response_model=Expense)
async def add_expense(expense: ExpenseCreate, service: ExpenseService = Depends(get_service)):
    expense_dict = expense.model_dump(mode="json")
    saved = await service.create_expense(expense_dict)
    return JSONResponse(status_code=status.HTTP_201_CREATED, content=saved)


@router.get("/view", response_model=list[Expense])
async def list_expenses(
    category: Category | None = Query(None),
    service: ExpenseService = Depends(get_service),
):
    expenses = await service.get_all_expenses(category)
    return JSONResponse(status_code=status.HTTP_200_OK, content=expenses)


@router.get("/total", response_model=TotalResponse)
async def get_total(
    category: Category | None = Query(None),
    service: ExpenseService = Depends(get_service),
):
    total_response = await service.calculate_total(category)
    return JSONResponse(status_code=status.HTTP_200_OK, content=total_response.model_dump(mode="json"))


@router.get("/get/{expense_id}", response_model=Expense)
async def get_expense(expense_id: int, service: ExpenseService = Depends(get_service)):
    expense = await service.get_expense_by_id(expense_id)
    if expense is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Expense with id {expense_id} not found")
    return JSONResponse(status_code=status.HTTP_200_OK, content=expense)


@router.delete("/delete/{expense_id}")
async def delete_expense(expense_id: int, service: ExpenseService = Depends(get_service)):
    deleted = await service.delete_expense(expense_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Expense with id {expense_id} not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

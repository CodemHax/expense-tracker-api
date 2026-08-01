import datetime
from enum import Enum
from pydantic import BaseModel, Field


class Category(str, Enum):
    FOOD = "food"
    TRANSPORT = "transport"
    UTILITIES = "utilities"
    ENTERTAINMENT = "entertainment"
    HOUSING = "housing"
    OTHER = "other"


class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)
    category: Category
    date: datetime.date = Field(default_factory=datetime.date.today)


class Expense(BaseModel):
    id: int
    title: str
    amount: float
    category: Category
    date: datetime.date


class TotalResponse(BaseModel):
    amount: float
    count: int
    category: str = "all"

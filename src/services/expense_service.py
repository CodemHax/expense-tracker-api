from src.database.storage import ExpenseStorage
from src.models.expense import Category, TotalResponse


class ExpenseService:
    def __init__(self, storage: ExpenseStorage):
        self.storage = storage

    async def create_expense(self, expense_data: dict) -> dict:
        if hasattr(expense_data.get("date"), "isoformat"):
            expense_data["date"] = expense_data["date"].isoformat()
        expense_data["category"] = str(expense_data.get("category", "")).split(".")[-1].lower()
        return await self.storage.save(expense_data)

    async def get_all_expenses(self, category: Category | None = None) -> list[dict]:
        if category:
            cat_str = str(category).split(".")[-1].lower()
            return await self.storage.filter_by_category(cat_str)
        return await self.storage.load_all()

    async def get_expense_by_id(self, expense_id: int) -> dict | None:
        return await self.storage.get_by_id(expense_id)

    async def delete_expense(self, expense_id: int) -> bool:
        return await self.storage.delete(expense_id)

    async def calculate_total(self, category: Category | None = None) -> TotalResponse:
        expenses = await self.get_all_expenses(category)
        total = round(sum(e["amount"] for e in expenses), 2)
        cat_str = str(category).split(".")[-1].lower() if category else "all"
        return TotalResponse(amount=total, count=len(expenses), category=cat_str)

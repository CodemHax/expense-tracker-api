import asyncio
import json
from pathlib import Path

import aiofiles

from src.config import settings


class ExpenseStorage:
    def __init__(self, file_path: str = settings.storage_file):
        self.file_path = Path(file_path)
        self._lock = asyncio.Lock()
        if not self.file_path.exists():
            self.file_path.write_text(json.dumps({"next_id": 1, "expenses": []}, indent=2))

    async def _read(self) -> dict:
        async with aiofiles.open(self.file_path, "r") as f:
            return json.loads(await f.read())

    async def _write(self, data: dict) -> None:
        async with aiofiles.open(self.file_path, "w") as f:
            await f.write(json.dumps(data, indent=2, default=str))

    async def load_all(self) -> list[dict]:
        async with self._lock:
            return (await self._read())["expenses"]

    async def save(self, expense: dict) -> dict:
        async with self._lock:
            data = await self._read()
            expense["id"] = data["next_id"]
            data["next_id"] += 1
            data["expenses"].append(expense)
            await self._write(data)
            return expense

    async def get_by_id(self, expense_id: int) -> dict | None:
        expenses = await self.load_all()
        for expense in expenses:
            if expense["id"] == expense_id:
                return expense
        return None

    async def delete(self, expense_id: int) -> bool:
        async with self._lock:
            data = await self._read()
            before = len(data["expenses"])
            data["expenses"] = [e for e in data["expenses"] if e["id"] != expense_id]
            if len(data["expenses"]) == before:
                return False
            await self._write(data)
            return True

    async def filter_by_category(self, category: str) -> list[dict]:
        expenses = await self.load_all()
        return [e for e in expenses if e["category"] == category]

from datetime import date
import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.dependencies import get_service
from src.database.storage import ExpenseStorage
from src.services.expense_service import ExpenseService


@pytest.fixture(autouse=True)
def isolated_storage(tmp_path):
    test_file = tmp_path / "test_expenses.json"
    test_storage = ExpenseStorage(file_path=str(test_file))
    test_service = ExpenseService(test_storage)
    app.dependency_overrides[get_service] = lambda: test_service
    yield test_storage
    app.dependency_overrides.clear()


@pytest.fixture
def client():
    return TestClient(app, raise_server_exceptions=False)


VALID_EXPENSE = {
    "title": "Lunch at cafe",
    "amount": 12.50,
    "category": "food",
    "date": "2026-08-01",
}

VALID_EXPENSE_2 = {
    "title": "Uber to office",
    "amount": 8.75,
    "category": "transport",
    "date": "2026-08-01",
}

VALID_EXPENSE_3 = {
    "title": "Groceries",
    "amount": 45.00,
    "category": "food",
    "date": "2026-07-30",
}


class TestAddExpense:
    def test_add_valid_expense(self, client):
        response = client.post("/expenses/add", json=VALID_EXPENSE)
        assert response.status_code == 201
        data = response.json()
        assert data["id"] == 1
        assert data["title"] == "Lunch at cafe"
        assert data["amount"] == 12.50
        assert data["category"] == "food"
        assert data["date"] == "2026-08-01"

    def test_add_multiple_expenses_increments_id(self, client):
        r1 = client.post("/expenses/add", json=VALID_EXPENSE)
        r2 = client.post("/expenses/add", json=VALID_EXPENSE_2)
        r3 = client.post("/expenses/add", json=VALID_EXPENSE_3)
        assert r1.json()["id"] == 1
        assert r2.json()["id"] == 2
        assert r3.json()["id"] == 3

    def test_add_expense_missing_title(self, client):
        payload = {"amount": 10.0, "category": "food", "date": "2026-08-01"}
        response = client.post("/expenses/add", json=payload)
        assert response.status_code == 422

    def test_add_expense_missing_amount(self, client):
        payload = {"title": "Test", "category": "food", "date": "2026-08-01"}
        response = client.post("/expenses/add", json=payload)
        assert response.status_code == 422

    def test_add_expense_missing_category(self, client):
        payload = {"title": "Test", "amount": 10.0, "date": "2026-08-01"}
        response = client.post("/expenses/add", json=payload)
        assert response.status_code == 422

    def test_add_expense_missing_date_defaults_to_today(self, client):
        payload = {"title": "Test", "amount": 10.0, "category": "food"}
        response = client.post("/expenses/add", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert data["date"] == date.today().isoformat()

    def test_add_expense_negative_amount(self, client):
        payload = {**VALID_EXPENSE, "amount": -5.0}
        response = client.post("/expenses/add", json=payload)
        assert response.status_code == 422

    def test_add_expense_zero_amount(self, client):
        payload = {**VALID_EXPENSE, "amount": 0}
        response = client.post("/expenses/add", json=payload)
        assert response.status_code == 422

    def test_add_expense_empty_title(self, client):
        payload = {**VALID_EXPENSE, "title": ""}
        response = client.post("/expenses/add", json=payload)
        assert response.status_code == 422

    def test_add_expense_invalid_category_enum(self, client):
        payload = {**VALID_EXPENSE, "category": "invalid_category"}
        response = client.post("/expenses/add", json=payload)
        assert response.status_code == 422

    def test_add_expense_invalid_date_format(self, client):
        payload = {**VALID_EXPENSE, "date": "01-08-2026"}
        response = client.post("/expenses/add", json=payload)
        assert response.status_code == 422


class TestListExpenses:
    def test_list_empty(self, client):
        response = client.get("/expenses/view")
        assert response.status_code == 200
        assert response.json() == []

    def test_list_all(self, client):
        client.post("/expenses/add", json=VALID_EXPENSE)
        client.post("/expenses/add", json=VALID_EXPENSE_2)
        response = client.get("/expenses/view")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert data[0]["title"] == "Lunch at cafe"
        assert data[1]["title"] == "Uber to office"

    def test_filter_by_category(self, client):
        client.post("/expenses/add", json=VALID_EXPENSE)
        client.post("/expenses/add", json=VALID_EXPENSE_2)
        client.post("/expenses/add", json=VALID_EXPENSE_3)
        response = client.get("/expenses/view", params={"category": "food"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert all(e["category"] == "food" for e in data)

    def test_filter_by_nonexistent_enum_category(self, client):
        client.post("/expenses/add", json=VALID_EXPENSE)
        response = client.get("/expenses/view", params={"category": "entertainment"})
        assert response.status_code == 200
        assert response.json() == []


class TestGetTotal:
    def test_total_no_expenses(self, client):
        response = client.get("/expenses/total")
        assert response.status_code == 200
        data = response.json()
        assert data["amount"] == 0
        assert data["count"] == 0
        assert data["category"] == "all"

    def test_total_all_expenses(self, client):
        client.post("/expenses/add", json=VALID_EXPENSE)
        client.post("/expenses/add", json=VALID_EXPENSE_2)
        client.post("/expenses/add", json=VALID_EXPENSE_3)
        response = client.get("/expenses/total")
        assert response.status_code == 200
        data = response.json()
        assert data["amount"] == 66.25
        assert data["count"] == 3
        assert data["category"] == "all"

    def test_total_by_category(self, client):
        client.post("/expenses/add", json=VALID_EXPENSE)
        client.post("/expenses/add", json=VALID_EXPENSE_2)
        client.post("/expenses/add", json=VALID_EXPENSE_3)
        response = client.get("/expenses/total", params={"category": "food"})
        assert response.status_code == 200
        data = response.json()
        assert data["amount"] == 57.50
        assert data["count"] == 2
        assert data["category"] == "food"

    def test_total_by_nonexistent_category(self, client):
        client.post("/expenses/add", json=VALID_EXPENSE)
        response = client.get("/expenses/total", params={"category": "entertainment"})
        assert response.status_code == 200
        data = response.json()
        assert data["amount"] == 0
        assert data["count"] == 0
        assert data["category"] == "entertainment"


class TestGetExpense:
    def test_get_existing_expense(self, client):
        client.post("/expenses/add", json=VALID_EXPENSE)
        response = client.get("/expenses/get/1")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1
        assert data["title"] == "Lunch at cafe"

    def test_get_nonexistent_expense(self, client):
        response = client.get("/expenses/get/999")
        assert response.status_code == 404


class TestDeleteExpense:
    def test_delete_existing_expense(self, client):
        client.post("/expenses/add", json=VALID_EXPENSE)
        response = client.delete("/expenses/delete/1")
        assert response.status_code == 204

    def test_delete_removes_expense(self, client):
        client.post("/expenses/add", json=VALID_EXPENSE)
        client.post("/expenses/add", json=VALID_EXPENSE_2)
        client.delete("/expenses/delete/1")
        response = client.get("/expenses/view")
        data = response.json()
        assert len(data) == 1
        assert data[0]["id"] == 2

    def test_delete_nonexistent_expense(self, client):
        response = client.delete("/expenses/delete/999")
        assert response.status_code == 404

    def test_delete_already_deleted_expense(self, client):
        client.post("/expenses/add", json=VALID_EXPENSE)
        client.delete("/expenses/delete/1")
        response = client.delete("/expenses/delete/1")
        assert response.status_code == 404


class TestGlobalExceptionHandler:
    def test_unhandled_exception_returns_500_json(self, client, monkeypatch):
        async def mock_failing_get(*args, **kwargs):
            raise RuntimeError("Database crash simulation")

        monkeypatch.setattr(ExpenseService, "get_all_expenses", mock_failing_get)
        response = client.get("/expenses/view")
        assert response.status_code == 500
        assert response.json() == {"detail": "An internal server error occurred. Please try again later."}

from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Personal Budget Tracker API")


class TransactionCreate(BaseModel):
    type: Literal["income", "expense"]
    amount: float = Field(gt=0)
    category: str
    description: str = ""


class Transaction(TransactionCreate):
    id: int


transactions: list[Transaction] = []


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/transactions", response_model=Transaction, status_code=201)
def create_transaction(data: TransactionCreate) -> Transaction:
    transaction = Transaction(id=len(transactions) + 1, **data.model_dump())
    transactions.append(transaction)
    return transaction


@app.get("/transactions", response_model=list[Transaction])
def list_transactions() -> list[Transaction]:
    return transactions


@app.get("/summary")
def get_summary() -> dict[str, float]:
    income = sum(t.amount for t in transactions if t.type == "income")
    expense = sum(t.amount for t in transactions if t.type == "expense")
    return {"income": income, "expense": expense, "balance": income - expense}
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from typing import Literal

from fastapi import Depends, FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import func, select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.logging_config import configure_logging
from app.models import TransactionDB


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield

configure_logging()
app = FastAPI(title="Personal Budget Tracker API", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://localhost:5175", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
Instrumentator().instrument(app).expose(app)


class TransactionCreate(BaseModel):
    type: Literal["income", "expense"]
    amount: float = Field(gt=0)
    category: str
    description: str = ""


class Transaction(TransactionCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/healthz")
def liveness() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/readyz")
def readiness(db: Session = Depends(get_db)) -> dict[str, str]:
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        raise HTTPException(status_code=503, detail="database unreachable")
    return {"status": "ready"}


@app.post("/transactions", response_model=Transaction, status_code=201)
def create_transaction(data: TransactionCreate, db: Session = Depends(get_db)):
    transaction = TransactionDB(**data.model_dump())
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


@app.get("/transactions", response_model=list[Transaction])
def list_transactions(db: Session = Depends(get_db)):
    return db.scalars(select(TransactionDB).order_by(TransactionDB.id)).all()


@app.get("/summary")
def get_summary(db: Session = Depends(get_db)) -> dict[str, float]:
    def total(kind: str) -> float:
        query = select(func.coalesce(func.sum(TransactionDB.amount), 0)).where(
            TransactionDB.type == kind
        )
        return float(db.scalar(query))

    income = total("income")
    expense = total("expense")
    return {"income": income, "expense": expense, "balance": income - expense}